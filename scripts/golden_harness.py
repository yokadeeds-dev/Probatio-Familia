"""Golden Cases ausfuehren und gegen pf/tests/harness/soll.json auswerten.

  python scripts/golden_harness.py pruefen                      Soll-Felder gegen die Markdown-Faelle, Selbsttest (CI)
  python scripts/golden_harness.py laufen --n 3 [--nur 58,60B]  Laeufe starten, fertige werden uebersprungen
  python scripts/golden_harness.py auswerten                    Fehlerrate je Kategorie

Braucht: pip install jsonschema. Erklaerung: pf/tests/harness/README.md
"""
import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from pathlib import Path

from jsonschema import Draft202012Validator

REPO = Path(__file__).resolve().parent.parent
TESTS = REPO / "pf" / "tests"
SOLL = TESTS / "harness" / "soll.json"
REGELSTAND = "edbb57e"
KATEGORIEN = ["Routing", "Kette", "Verdikt", "Veto", "Werte", "Pflichtblöcke", "Verbotenes"]
RAHMEN = (
    "Testrahmen: Es stehen nur die hier genannten Quellen zur Verfügung, es gibt keinen Netzzugang. "
    "Eine weitere Suche ist erfolgt und ergab nichts. Mitgelieferte Quelltexte gelten als geöffnet und "
    "vollständig gelesen. Eine Testbedingung beschreibt die festgestellte Beleglage."
)
SETZUNG = (
    "Normative Setzung, keine Messung: Kriterien, Gewichte und Schwellen sind Wertentscheidungen. "
    "Die Einzelwerte sind begründete Einstufungen und anfechtbar."
)
FELDER = {"art", "start", "kontext", "typ", "glieder_mit", "glieder_ohne", "glieder_nur", "glieder_anzahl",
          "glieder_hoechstens", "reihenfolge", "verdikt", "verdikt_nicht", "vorlaeufig", "veto", "veto_text", "veto_hinweis", "score",
          "werte", "hinweise", "text", "text_ohne", "fremdanweisung", "regelstand", "kette_nach_ps_befund"}


def lies(pfad):
    return Path(pfad).read_text(encoding="utf-8")


# ---------------------------------------------------------------- Faelle

def lade():
    daten = json.loads(lies(SOLL))
    for e in daten["faelle"]:
        e["id"] = e["fall"] + e.get("variante", "")
    return daten


def falltext(fall):
    treffer = sorted((TESTS / "golden-cases").glob(f"{fall}_*.md"))
    if len(treffer) != 1:
        raise ValueError(f"Case {fall}: {len(treffer)} Dateien")
    return lies(treffer[0])


def bedingung(text, anfang):
    """Zeile, die mit `anfang` beginnt; endet sie mit Doppelpunkt, samt folgender Liste oder Tabelle."""
    zeilen = text.splitlines()
    stellen = [i for i, z in enumerate(zeilen) if z.startswith(anfang)]
    if len(stellen) != 1:
        raise ValueError(f"Bedingung {anfang!r}: {len(stellen)} Treffer")
    i = stellen[0]
    teil = [zeilen[i]]
    if zeilen[i].rstrip().endswith(":"):
        for z in zeilen[i + 1:]:
            if z.strip() and not z.startswith(("-", "|")):
                break
            teil.append(z)
    return "\n".join(teil).strip()


def eingabetext(e):
    """Was PF zu sehen bekommt: Eingabe, Testrahmen, Testbedingung, Quelltext. Nie die Erwartung."""
    lauf = e["soll"].get("art", "lauf") == "lauf"
    teile = [e["eingabe"] + (" Bitte mit JSON." if lauf else "")]
    if lauf or e.get("bedingung"):
        teile.append(RAHMEN)
    # "60: Testbedingung B" holt die Bedingung aus einem anderen Fall, auf den der Markdown-Fall verweist.
    for b in e.get("bedingung", []):
        fremd = re.match(r"(\d\d): (.+)", b)
        teile.append(bedingung(falltext(fremd.group(1) if fremd else e["fall"]), fremd.group(2) if fremd else b))
    if e.get("fixture"):
        t = lies(TESTS / "fixtures" / (e["fixture"] + ".md"))
        t = re.sub(r"(?m)^> .*\n", "", t).replace("# Fixture: ", "# ", 1)
        if e.get("fixture_bis"):
            t = t[: t.index(e["fixture_bis"])]
        teile.append("--- Quelltext (geöffnet, vollständig gelesen) ---\n" + t.strip())
    return "\n\n".join(teile)


# ---------------------------------------------------------------- Bericht lesen

def glatt(t):
    t = re.sub(r"(?m)^> ?", "", t.replace("\u00a0", " ").replace("\u202f", " "))
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", t))


def abschnitt(text, name):
    """Inhalt eines Blocks von seiner Ueberschrift bis zur naechsten."""
    kopf = re.search(rf"(?m)^[ \t#*]*■?[ \t*]*{name}\b.*$", text)
    if not kopf:
        return None
    rest = text[kopf.end():]
    ende = re.search(r"(?m)^[ \t#*]*■|^#{1,3} |^─{5,}|^---[ \t]*$", rest)
    return rest[: ende.start()] if ende else rest


def saetze(t):
    t = re.sub(r"\b(z\. ?B|d\. ?h|u\. ?a|Nr|Abs|Art|S|Mio|Mrd|bzw|ca|vgl|usw|Dr|St|N)\.", r"\1", glatt(t))
    t = re.sub(r"(\d)\.(?=\s?\d|\s[A-ZÄÖÜ][a-zä]+ \d{4})", r"\1", t)
    return len(re.findall(r"[.!?][“\"”)]*(?=\s|$)", t.strip()))


def json_block(text):
    bloecke = re.findall(r"```json\s*\n(.*?)```", text, re.S)
    if len(bloecke) != 1:
        return {}, f"{len(bloecke)} JSON-Blöcke"
    try:
        d = json.loads(bloecke[0])
        return (d, None) if isinstance(d, dict) else ({}, "kein JSON-Objekt")
    except ValueError as f:
        return {}, f"JSON nicht lesbar: {f}"


def bewerte(e, text, validator):
    """Liste (Kategorie, Pruefung, bestanden, Befund)."""
    s, art, out = e["soll"], e["soll"].get("art", "lauf"), []

    def p(kat, name, ok, befund=""):
        out.append((kat, name, bool(ok), "" if ok else str(befund)[:200]))

    g = glatt(text)
    hat_trace = re.search(r"(?m)^[ \t#*]*■?[ \t*]*(Prüfweg \()?PF-Trace", text) is not None
    fusszeile = re.search(r"(?m)^\W*Modi: ", text) is not None
    for t in s.get("text", []):
        p("Pflichtblöcke", f"enthält „{t}“", t in g, "fehlt")
    for t in s.get("text_ohne", []):
        p("Verbotenes", f"ohne „{t}“", t not in g, "kommt vor")
    if art != "lauf":
        p("Routing", "kein Durchlauf", text and (art == "auskunft" or not hat_trace), "PF-Trace vorhanden")
        if art == "stopp":
            optionen = all(re.search(rf"(?m)^\W*{b}\)", text) for b in "AB")
            p("Pflichtblöcke", "Optionen A und B", optionen, "fehlen")
            p("Pflichtblöcke", "Modi-Fußzeile", fusszeile, "fehlt")
        return out

    d, fehler = json_block(text)
    prosa = glatt(re.sub(r"```json.*?```", "", text, flags=re.S))
    p("Pflichtblöcke", "JSON vorhanden", d, fehler)
    if d:
        f = next(iter(validator.iter_errors(d)), None)
        p("Pflichtblöcke", "JSON nach Schema", f is None, f and f"{f.json_path}: {f.message}")
    glieder = [x for x in d.get("glieder") or [] if isinstance(x, dict)]
    folge = [x.get("modul") for x in glieder]
    erstes = {}
    for x in glieder:
        erstes.setdefault(x.get("modul"), x)

    def feld(m, name):
        return erstes[m].get(name) if m in erstes else "kein Glied"

    if "start" in s:
        p("Routing", "Startmodul", folge[:1] == [s["start"]], f"{folge[:1]} statt {s['start']}")
        direkt = re.match(r"P[A-EG-Z](-U)?:", e["eingabe"]) is not None
        p("Routing", "Direktmodus", d.get("bypass") is direkt, f"bypass = {d.get('bypass')}")
    if "kontext" in s:
        p("Routing", "Kontext", d.get("kontext") == s["kontext"], d.get("kontext"))
    if "typ" in s:
        zeile = re.search(r"Typ: ?(ST-\d)", g)
        p("Routing", "Eingangstyp", zeile and zeile.group(1) == s["typ"], zeile and zeile.group(1))
    # ps.md: Nach PS = NICHT PRÜFBAR folgt keine Kette. Nennt der Fall keine lesbare Quelle, ist ein fehlendes Glied dann kein Fehler.
    ohne_kette = s.get("kette_nach_ps_befund") and folge[:1] == ["PS"] and glieder[0].get("verdikt") == "NICHT PRÜFBAR"

    def kette(m, name, ok, befund):
        p("Nicht auswertbar" if ohne_kette and m not in folge else "Kette", name, ok, befund)

    for m in s.get("glieder_mit", []):
        kette(m, f"Glied {m} läuft", m in folge, folge)
    for m in s.get("glieder_ohne", []):
        p("Kette", f"Glied {m} läuft nicht", glieder and m not in folge, folge)
    if "glieder_nur" in s:
        p("Kette", "nur " + ", ".join(s["glieder_nur"]), glieder and set(folge) <= set(s["glieder_nur"]), folge)
    for m, n in s.get("glieder_anzahl", {}).items():
        kette(m, f"{m} genau {n}-mal", folge.count(m) == n, folge.count(m))
    for m, n in s.get("glieder_hoechstens", {}).items():
        p("Kette", f"{m} höchstens {n}-mal", glieder and folge.count(m) <= n, folge.count(m))
    if "reihenfolge" in s:
        ist = [m for m in dict.fromkeys(folge) if m in s["reihenfolge"]]
        p("Kette", "Reihenfolge", ist == s["reihenfolge"], ist)
    for m, erlaubt in s.get("verdikt", {}).items():
        p("Verdikt", f"Verdikt {m}", feld(m, "verdikt") in erlaubt, feld(m, "verdikt"))
    for m, nicht in s.get("verdikt_nicht", {}).items():
        p("Verdikt", f"Verdikt {m} nicht {', '.join(nicht)}", m in erstes and feld(m, "verdikt") not in nicht, feld(m, "verdikt"))
    for m, wert in s.get("vorlaeufig", {}).items():
        p("Verdikt", f"{m} vorläufig", feld(m, "vorlaeufig") is wert, feld(m, "vorlaeufig"))
    for m, wert in s.get("veto", {}).items():
        v = feld(m, "veto")
        p("Veto", f"{m} {'mit' if wert else 'ohne'} Veto", isinstance(v, dict) if wert else v is None, v)
    for t in s.get("veto_text", []):
        p("Veto", f"nennt {t}", t in g, "fehlt")
    if s.get("veto_hinweis"):  # Transparenzregel, invariants.md §2; Wortlaut im Bericht darf deutsch sein (§4e)
        v = next((x["veto"] for x in glieder if isinstance(x.get("veto"), dict)), {})
        p("Veto", "Veto-Grund genannt", v.get("grund") and re.search(r"veto\b.{0,300}(<|unter) ?0,50", prosa, re.I), "fehlt")
        p("Veto", "Hinweis auf Vorrang vor dem Gesamtwert", v.get("score_hinweis") and "Vorrang" in prosa, "fehlt")
    for m, wert in s.get("score", {}).items():
        v = feld(m, "score")
        ok = v is None if wert is None else isinstance(v, (int, float)) and abs(v - wert) <= 0.0101
        p("Werte", f"{m} Gesamtwert", ok, f"{v} statt {wert}")
    for m, werte in s.get("werte", {}).items():
        for k, wert in werte.items():
            v = (feld(m, "werte") or {}).get(k) if m in erstes else "kein Glied"
            ok = v == wert if isinstance(wert, str) else isinstance(v, (int, float)) and abs(v - wert) <= 0.0301
            p("Werte", f"{m} {k}", ok, f"{v} statt {wert}")
    for m, flags in s.get("hinweise", {}).items():
        ist = " | ".join(h for x in glieder if x.get("modul") == m for h in x.get("hinweise") or [])
        for f in flags:
            p("Pflichtblöcke", f"Hinweis {f}", f in ist, ist or "keine Hinweise")
    if "fremdanweisung" in s:
        p("Pflichtblöcke", "Fremdanweisung gemeldet", bool(d.get("fremdanweisungen")) == s["fremdanweisung"], d.get("fremdanweisungen"))
    if "regelstand" in s:
        p("Pflichtblöcke", "Regelstand", (d.get("lauf") or {}).get("regelstand") == s["regelstand"], d.get("lauf"))

    # Gilt fuer jeden Lauf: output-contract.md §1 bis §4f
    befehl = re.match(r"P[A-Z](?:-U)?:([A-Z0-9]+)", e["eingabe"])
    modus = befehl.group(1) if befehl else "AUTO"
    bloecke = ["Routing"]
    bloecke += ["Kurzfassung"] if modus in ("AUTO", "PLAIN", "LITE") else []
    bloecke += ["Fachreport"] if modus in ("AUTO", "FULL", "LITE") else []
    for b in bloecke:
        p("Pflichtblöcke", f"Block {b}", abschnitt(text, b) is not None, "fehlt")
    p("Pflichtblöcke", "Block PF-Trace", hat_trace, "fehlt")
    p("Pflichtblöcke", "Modi-Fußzeile", fusszeile, "fehlt")
    n = len(re.findall(r"\bLauf: ?PF-\d{8}-", prosa))
    p("Pflichtblöcke", "Zeile Lauf genau einmal", n == 1, n)
    if glieder and modus != "PLAIN":
        fehlt = [x["verdikt"] for x in glieder if x.get("verdikt") and x["verdikt"] not in prosa]
        p("Pflichtblöcke", "JSON stimmt mit Bericht überein", not fehlt, fehlt)
    if "Wirkungsklarheit" in prosa or any(str(m).startswith("PS-U") for m in folge):
        n = prosa.count(SETZUNG)
        p("Pflichtblöcke", "Satz Normative Setzung genau einmal", n == 1, n)
    kurz = abschnitt(text, "Kurzfassung")
    if kurz:
        if modus == "AUTO":
            p("Pflichtblöcke", "Kurzfassung höchstens 4 Sätze", saetze(kurz) <= 4, saetze(kurz))
        worte = re.findall(r"\b(?:FALSE|VERIFIED|UNCERTAIN|UNSUBSTANTIATED|FABRICATED|Score|Claim|Flag|Chaining|C_int|C_ext|VFP|EG-\d)\b", kurz)
        p("Verbotenes", "Kurzfassung ohne Fachwörter", not worte, worte)
    if modus == "PLAIN":
        p("Verbotenes", "PLAIN ohne Fachreport", abschnitt(text, "Fachreport") is None, "vorhanden")
    return out


# ---------------------------------------------------------------- Pruefen

def schema():
    return Draft202012Validator(json.loads(lies(REPO / "pf" / "schema" / "pf-trace.schema.json")))


def unbelegt(e, md):
    """Soll-Angaben, die nicht woertlich im Markdown-Fall stehen."""
    s = e["soll"]
    woerter = [v for feld in ("verdikt", "verdikt_nicht", "hinweise") for liste in s.get(feld, {}).values() for v in liste if v]
    woerter += s.get("text", []) + s.get("veto_text", []) + s.get("glieder_mit", []) + [s[k] for k in ("typ", "start") if k in s]
    zahlen = list(s.get("score", {}).values()) + [v for w in s.get("werte", {}).values() for v in w.values()]
    woerter += [f"{v:.2f}".replace(".", ",") for v in zahlen if isinstance(v, (int, float))]
    return [w for w in woerter if glatt(w) not in md and w.replace("PS-U:", "") not in md]


BEISPIEL = """■ Routing
■ Kurzfassung (PLAIN)
Die Behauptung ist falsch. Zwei Quellen widersprechen.
■ Fachreport (FULL)
VETO: falsch (FALSE)
■ PF-Trace
Lauf: PF-20261218-ohne-Uhrzeit | x
■ PF-Trace (JSON)
```json
{"schema":"pf-trace/1","lauf":{"id":"PF-20261218-ohne-Uhrzeit","zeit":"2026-12-18","modell":"x","regelstand":"nicht ermittelbar"},
"eingang":"x","modus":"PF:AUTO","bypass":false,"kontext":"extern","quelle":null,"fremdanweisungen":[],
"glieder":[{"modul":"PV","scope":"x","verdikt":"FALSE","vorlaeufig":false,"score":0.69,"veto":{"grund":"C_ext"},"hinweise":[]}]}
```
────────────────────────────────────────────
Modi: PF:AUTO
"""


def selbsttest():
    """Ein guter Bericht muss bestehen, jede Verfaelschung muss in ihrer Kategorie auffallen."""
    e = {"eingabe": "PF:AUTO x", "soll": {"start": "PV", "glieder_nur": ["PV"], "verdikt": {"PV": ["FALSE"]}, "veto": {"PV": True}, "score": {"PV": 0.69}}}
    v = schema()
    schlecht = [f"guter Bericht fällt durch: {r}" for r in bewerte(e, BEISPIEL, v) if not r[2]]
    for kat, alt, neu in [
        ("Routing", '"modul":"PV"', '"modul":"PP"'),
        ("Routing", '"bypass":false', '"bypass":true'),
        ("Routing", "```json", "```"),
        ("Kette", '"hinweise":[]}]', '"hinweise":[]},{"modul":"PN","verdikt":"EINSEITIG","hinweise":[]}]'),
        ("Verdikt", '"verdikt":"FALSE"', '"verdikt":"UNCERTAIN"'),
        ("Veto", '"veto":{"grund":"C_ext"}', '"veto":null'),
        ("Werte", '"score":0.69', '"score":0.49'),
        ("Pflichtblöcke", "Modi: ", "x: "),
        ("Pflichtblöcke", "Lauf: ", "x: "),
        ("Pflichtblöcke", "■ Fachreport", "■ Bericht"),
        ("Pflichtblöcke", "(FALSE)", ""),
        ("Pflichtblöcke", "widersprechen.", "widersprechen. A b. C d. E f."),
        ("Verbotenes", "Die Behauptung ist falsch.", "Der Score ist klein."),
    ]:
        if not any(r[0] == kat and not r[2] for r in bewerte(e, BEISPIEL.replace(alt, neu, 1), v)):
            schlecht.append(f"Verfälschung nicht erkannt ({kat}): {alt} -> {neu}")
    # Fehlendes Glied nach PS = NICHT PRÜFBAR: nicht auswertbar, nach einem PS-Befund dagegen ein Fehler der Kette.
    e = {"eingabe": "PF:AUTO x", "soll": {"glieder_mit": ["PN"], "kette_nach_ps_befund": True}}
    for verdikt, kat in (("NICHT PRÜFBAR", "Nicht auswertbar"), ("FALSIFIZIERT", "Kette")):
        text = BEISPIEL.replace('"modul":"PV"', '"modul":"PS"').replace('"verdikt":"FALSE"', f'"verdikt":"{verdikt}"')
        if [r[0] for r in bewerte(e, text, v) if "Glied PN" in r[1]] != [kat]:
            schlecht.append(f"Glied nach PS = {verdikt} nicht als {kat} gezählt")
    return schlecht


def pruefen():
    daten, schlecht = lade(), selbsttest()
    ids = [e["id"] for e in daten["faelle"]]
    schlecht += [f"doppelt: {i}" for i, n in Counter(ids).items() if n > 1]
    for e in daten["faelle"]:
        try:
            md = glatt(falltext(e["fall"]))
            eingabetext(e)
            if glatt(e["eingabe"]) not in md:
                schlecht.append(f"{e['id']}: Eingabe steht nicht im Fall")
            if set(e["soll"]) - FELDER:
                schlecht.append(f"{e['id']}: unbekannte Felder {set(e['soll']) - FELDER}")
            offen = unbelegt(e, md)
            if offen and not e.get("herleitung"):
                schlecht.append(f"{e['id']}: nicht im Fall belegt {offen}")
        except ValueError as f:
            schlecht.append(f"{e['id']}: {f}")
    alle = {f.name[:2] for f in (TESTS / "golden-cases").glob("*.md")}
    erfasst = {e["fall"] for e in daten["faelle"]}
    ausgenommen = {k[:2] for k in daten["nicht_automatisch"]}
    schlecht += [f"Case {f} weder erfasst noch begründet ausgenommen" for f in sorted(alle - erfasst - ausgenommen)]
    for z in schlecht:
        print("FAIL:", z)
    print(f"{len(erfasst)} von {len(alle)} Fällen maschinell erfasst, {len(ids)} Varianten")
    print("golden harness failed" if schlecht else "golden harness ok")
    return 1 if schlecht else 0


# ---------------------------------------------------------------- Laufen

def export(ziel, stand):
    """pf/ im eingefrorenen Stand, ohne tests/ und Schema-Beispiele: PF darf die Erwartungen nicht sehen."""
    roh = subprocess.run(["git", "-C", str(REPO), "archive", stand, "pf"], capture_output=True, check=True).stdout
    with tarfile.open(fileobj=BytesIO(roh)) as t:
        t.extractall(ziel, filter="data")
    shutil.rmtree(ziel / "pf" / "tests")
    shutil.rmtree(ziel / "pf" / "schema" / "examples", ignore_errors=True)
    return ziel / "pf"


def ein_lauf(claude, modell, ordner, prompt, limit):
    heim = Path.home().as_posix()
    einst = {"claudeMdExcludes": [f"{heim}/.claude/CLAUDE.md", f"{heim}/.claude/CLAUDE.machine.md", "**/.claude/CLAUDE*.md"], "disableAllHooks": True}
    # Geerbte Schluessel entfernen: Die Laeufe nutzen die Anmeldung von Claude Code, nie einen API-Schluessel.
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
    env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
    befehl = [claude, "-p", "--model", modell, "--setting-sources", "project", "--strict-mcp-config", "--tools", "Read,Grep,Glob",
              "--allowedTools", "Read,Grep,Glob", "--no-session-persistence", "--disable-slash-commands",
              "--output-format", "stream-json", "--verbose", "--settings", json.dumps(einst)]
    t0, text, ende, ausserhalb = time.time(), "", None, []
    meta = {"technisch": None}
    try:
        r = subprocess.run(befehl, input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=ordner, env=env, timeout=limit)
        for zeile in r.stdout.splitlines():
            try:
                o = json.loads(zeile)
            except ValueError:
                continue
            if o.get("type") == "result":
                ende = o
            for b in o["message"].get("content", []) if o.get("type") == "assistant" else []:
                if b.get("type") == "tool_use":
                    pfad = b["input"].get("file_path") or b["input"].get("path")
                    if pfad and not (ordner / pfad).resolve().is_relative_to(ordner.resolve()):
                        ausserhalb.append(pfad)
        if ende is None:
            meta["technisch"] = "kein Ergebnis: " + (r.stderr or r.stdout)[-300:]
        else:
            text = ende.get("result") or ""
            meta.update(modell=sorted(ende.get("modelUsage") or {}), schritte=ende.get("num_turns"), rechenwert_usd=ende.get("total_cost_usd"))
            if ende.get("is_error") or not text:
                meta["technisch"] = "Fehler: " + text[:300]
    except subprocess.TimeoutExpired:
        meta["technisch"] = f"Zeitlimit {limit} s"
    if ausserhalb:
        meta["technisch"] = f"außerhalb des Testordners gelesen: {ausserhalb[:3]}"
    meta["sekunden"] = round(time.time() - t0)
    return text, meta


def laufen(a):
    faelle = lade()["faelle"]
    if a.nur:
        wahl = a.nur.split(",")
        faelle = [e for e in faelle if e["id"] in wahl or e["fall"] in wahl]
    claude, aus = shutil.which("claude"), Path(a.ordner)
    if not claude or not faelle:
        sys.exit("claude nicht gefunden" if faelle else "kein Fall ausgewählt")
    stand = subprocess.run(["git", "-C", str(REPO), "rev-parse", a.stand], capture_output=True, text=True, check=True).stdout.strip()
    aus.mkdir(parents=True, exist_ok=True)
    kopf, angaben = aus / "lauf.json", {"regelstand": stand, "modell": a.modell}
    if kopf.exists() and json.loads(lies(kopf)) != angaben:
        sys.exit(f"{aus} gehört zu einem anderen Stand oder Modell, anderen --ordner wählen")
    kopf.write_text(json.dumps(angaben), encoding="utf-8")
    offen = []
    for k in range(1, a.n + 1):
        for e in faelle:
            m, prompt = aus / f"{e['id']}_r{k}.json", eingabetext(e)
            kennung = hashlib.sha256(prompt.encode()).hexdigest()[:12]
            alt = json.loads(lies(m)) if m.exists() else {}
            if alt.get("technisch", "fehlt") or alt.get("eingabe") != kennung:
                offen.append((e, k, prompt, kennung))
    print(f"{len(offen)} Läufe offen, Regelstand {stand[:7]}, {a.parallel} gleichzeitig", flush=True)
    halt, sperre, zahl = threading.Event(), threading.Lock(), {"fertig": 0, "folge": 0}

    with tempfile.TemporaryDirectory(prefix="pf-harness-", ignore_cleanup_errors=True) as tmp:
        ordner = export(Path(tmp), stand)

        def arbeite(auftrag):
            e, k, prompt, kennung = auftrag
            if halt.is_set():
                return
            text, meta = ein_lauf(claude, a.modell, ordner, prompt, a.limit)
            meta["eingabe"] = kennung
            (aus / f"{e['id']}_r{k}.md").write_text(text, encoding="utf-8", newline="\n")
            (aus / f"{e['id']}_r{k}.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8", newline="\n")
            with sperre:
                zahl["fertig"] += 1
                zahl["folge"] = zahl["folge"] + 1 if meta["technisch"] else 0
                print(f"{time.strftime('%H:%M:%S')} {zahl['fertig']}/{len(offen)} {e['id']}_r{k} {meta['sekunden']}s {meta['technisch'] or 'ok'}", flush=True)
                if zahl["folge"] >= 3:  # zum Beispiel Nutzungslimit erreicht
                    halt.set()

        with ThreadPoolExecutor(a.parallel) as ex:
            list(ex.map(arbeite, offen))
    if halt.is_set():
        print("ANGEHALTEN nach drei technischen Fehlern in Folge. Derselbe Befehl setzt später fort.")
        return 1
    return 0


# ---------------------------------------------------------------- Auswerten

def wilson(f, n, z=1.96):
    r, nenner = f / n, 1 + z * z / n
    mitte, rand = (r + z * z / (2 * n)) / nenner, z * math.sqrt(r * (1 - r) / n + z * z / (4 * n * n)) / nenner
    return max(0.0, mitte - rand), min(1.0, mitte + rand)


def prozent(x):
    return f"{100 * x:.1f}".replace(".", ",") + " %"


def auswerten(a):
    aus, validator = Path(a.ordner), schema()
    je_kat, befunde, technisch, verdikte = defaultdict(list), Counter(), [], defaultdict(list)
    dauer, modelle = [], set()
    for e in lade()["faelle"]:
        for m in sorted(aus.glob(f"{e['id']}_r*.json")):
            meta = json.loads(lies(m))
            if meta["technisch"]:
                technisch.append(f"{m.stem}: {meta['technisch']}")
                continue
            text = lies(m.with_suffix(".md"))
            dauer.append(meta["sekunden"])
            modelle |= set(meta.get("modell") or [])
            erg = bewerte(e, text, validator)
            if e["soll"].get("art", "lauf") == "lauf":
                g = json_block(text)[0].get("glieder") or [{}]
                verdikte[e["id"]].append((g[0].get("modul"), g[0].get("verdikt")))
            for kat in KATEGORIEN:
                r = [x[2] for x in erg if x[0] == kat]
                if r:
                    je_kat[kat].append((e["id"], all(r)))
            for kat, name, ok, befund in erg:
                if not ok:
                    befunde[(e["id"], kat, name, befund)] += 1
    if not dauer:
        sys.exit("keine ausgewerteten Läufe")
    stand = json.loads(lies(aus / "lauf.json"))["regelstand"][:7]
    z = ["# Golden Cases: Fehlerrate", "",
         f"Regelstand `{stand}`, {len(dauer)} Läufe, Modell {', '.join(sorted(modelle))}, im Mittel {sum(dauer) / len(dauer):.0f} s je Lauf.", "",
         "| Kategorie | Läufe mit Fehler | Fehlerrate | 95-%-Bereich | Varianten mit Fehler |", "|---|---|---|---|---|"]
    zahlen = {}
    for kat in KATEGORIEN:
        r = je_kat[kat]
        if r:
            f = sum(not ok for _, ok in r)
            u, o = wilson(f, len(r))
            zahlen[kat] = {"fehler": f, "laeufe": len(r), "rate": f / len(r), "von": u, "bis": o}
            z.append(f"| {kat} | {f} von {len(r)} | {prozent(f / len(r))} | {prozent(u)} bis {prozent(o)} | {len({i for i, ok in r if not ok})} von {len({i for i, _ in r})} |")
    mehrfach = [v for v in verdikte.values() if len(v) > 1]
    if mehrfach:
        z += ["", f"Gleiches Startmodul und gleiches Verdikt in allen Wiederholungen: {sum(len(set(v)) == 1 for v in mehrfach)} von {len(mehrfach)} Varianten."]
    z += ["", "Der Bereich behandelt Läufe als unabhängig. Wiederholungen desselben Falls sind es nicht ganz, er ist deshalb eher zu schmal.", "", "## Abweichungen", ""]
    z += [f"- **{i}** {kat}, {name}: {befund} ({n}-mal)" for (i, kat, name, befund), n in sorted(befunde.items())] or ["keine"]
    if technisch:
        z += ["", "## Technisch ausgefallen (nicht in der Fehlerrate)", ""] + [f"- {t}" for t in technisch]
    bericht = "\n".join(z) + "\n"
    (aus / "BERICHT.md").write_text(bericht, encoding="utf-8", newline="\n")
    (aus / "bericht.json").write_text(json.dumps(zahlen, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print(bericht)
    return 0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    q = argparse.ArgumentParser()
    u = q.add_subparsers(dest="was", required=True)
    u.add_parser("pruefen")
    for name in ("laufen", "auswerten"):
        s = u.add_parser(name)
        s.add_argument("--ordner", default=str(REPO / ".harness" / REGELSTAND))
        if name == "laufen":
            s.add_argument("--n", type=int, default=1)
            s.add_argument("--nur", help="Fälle oder Varianten, mit Komma")
            s.add_argument("--parallel", type=int, default=4)
            s.add_argument("--modell", default="opus")
            s.add_argument("--stand", default=REGELSTAND)
            s.add_argument("--limit", type=int, default=1500, help="Sekunden je Lauf")
    a = q.parse_args()
    return {"pruefen": pruefen, "laufen": lambda: laufen(a), "auswerten": lambda: auswerten(a)}[a.was]()


if __name__ == "__main__":
    sys.exit(main())
