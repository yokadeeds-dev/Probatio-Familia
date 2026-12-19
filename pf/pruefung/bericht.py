"""Formpruefung fuer PF-Berichte. Claude Code ruft sie ueber pf/.claude/settings.json auf.

  eingabe  vor dem Lauf: begrenzte Modi (system/modes.md §4) bekommen die Vorgabe, keine Kette auszufuehren
  stop     nach dem Bericht: Kurzfassung hoechstens vier Saetze, kein Folgeglied im begrenzten Modus

Aendert nie ein Verdikt, einen Wert oder ein Veto. Verlangt hoechstens eine Korrektur je Antwort.
Endet immer mit 0: Ein Fehler hier darf keinen Bericht verhindern. Nur Standardbibliothek.
"""
import json
import re
import sys
import tempfile
from pathlib import Path

HOECHSTENS = 4
BEGRENZT = re.compile(r"\b(?:(?:PS-U|PS|PV|PD|PI|PN|PP|PT):(?:J|VFP)|PV:MMM|PP:KANT|PN:S|PS:E[1-8])(?![\w:-])")
# Muss nach einer Korrektur noch dastehen, wenn es vorher da war.
PFLICHT = {"Veto": r"veto|sperre", "vorläufig": r"vorläufig", "nicht prüfbar": r"nicht (?:prüfbar|beurteilbar)"}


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
    t = re.sub(r"(?m)^([ \t>]*)\d+[.)][ \t]+", r"\1", t)  # Listennummern sind keine Saetze
    t = re.sub(r"\b(z\. ?B|d\. ?h|u\. ?a|Nr|Abs|Art|S|Mio|Mrd|bzw|ca|vgl|usw|Dr|St|N)\.", r"\1", glatt(t))
    t = re.sub(r"(\d)\.(?=\s?\d|\s[A-ZÄÖÜ][a-zä]+ \d{4})", r"\1", t)
    return len(re.findall(r"[.!?][“\"”)]*(?=\s|$)", t.strip()))


def json_block(text):
    """Letztes Trace-Objekt, Zahl der Objekte, Text ohne sie. Der Codezaun ist egal, PF setzt manchmal den ganzen Bericht in einen."""
    funde, rest, ab = [], "", 0
    for m in re.finditer(r'\{\s*"schema"\s*:\s*"pf-trace/', text):
        try:
            d, ende = json.JSONDecoder().raw_decode(text, m.start())
        except ValueError:
            continue
        funde.append(d)
        rest, ab = rest + text[ab:m.start()], ende
    return funde[-1] if funde else {}, len(funde), rest + text[ab:]


def einsetzen(text, neu):
    """Bericht mit der korrigierten Kurzfassung anstelle der alten."""
    alt, kurz = abschnitt(text, "Kurzfassung"), abschnitt(neu, "Kurzfassung") or neu
    return text.replace(alt, "\n" + kurz.strip() + "\n\n", 1) if alt else text


# ---------------------------------------------------------------- Pruefen

def begrenzt(text):
    """Begrenzter Modus am Anfang der Eingabe oder des Felds modus, sonst None."""
    m = BEGRENZT.match(text.strip())
    return m and m.group(0)


def lies_bericht(text):
    """(Modus, Folgeglieder) aus JSON oder Pruefweg. Modus ist None, wenn der Text kein PF-Bericht ist, zum Beispiel ein Stopp."""
    if not re.search(r"(?m)^[ \t#*]*■?[ \t*]*(Prüfweg \()?PF-Trace", text):
        return None, []
    d = json_block(text)[0]
    folge = [g.get("modul") for g in (d.get("glieder") or [])[1:] if isinstance(g, dict)]
    folge = folge or re.findall(r"Chaining ?\[→ ?([A-Z:-]+)\]", text)
    if d.get("modus"):
        return d["modus"], folge
    m = re.search(r"→ ?((?:PS-U|P[SVDINPT]):[A-Z0-9:]+)", text)
    return (m.group(1) if m else "PF:AUTO" if "VFP-Dispatcher" in text else ""), folge


def fehlende(alt, neu):
    return [n for n, muster in PFLICHT.items() if re.search(muster, alt, re.I) and not re.search(muster, neu, re.I)]


def pruefe(text):
    """(zu lange Kurzfassung oder None, Folgeglieder im begrenzten Modus)"""
    modus, folge = lies_bericht(text)
    if modus is None:
        return None, []
    kurz = abschnitt(text, "Kurzfassung") if modus.startswith("PF:AUTO") else None
    return (kurz if kurz and saetze(kurz) > HOECHSTENS else None), (folge if begrenzt(modus) else [])


# ---------------------------------------------------------------- Aufrufe durch Claude Code

def eingabe(o):
    modus = begrenzt(o.get("prompt") or "")
    if not modus:
        return None
    return {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": (
        f"Formvorgabe aus system/modes.md §4: {modus} ist ein begrenzter Modus. Genau ein Glied, keine Kette. "
        "Ausgelöste Trigger stehen nur als Liste „nicht geprüft (begrenzter Modus)“ im Bericht.")}}


def merkzettel(o):
    return Path(tempfile.gettempdir()) / ("pf-pruefung-" + re.sub(r"\W", "", str(o.get("session_id"))) + ".json")


def stop(o):
    text, zettel = o.get("last_assistant_message") or "", merkzettel(o)
    if o.get("stop_hook_active"):
        if not zettel.exists():
            return None
        alt = json.loads(zettel.read_text(encoding="utf-8"))
        zettel.unlink()
        neu = abschnitt(text, "Kurzfassung") or text
        mangel = [f"sie hat {saetze(neu)} statt höchstens {HOECHSTENS} Sätze"] if saetze(neu) > HOECHSTENS else []
        mangel += [f"„{w}“ fehlt, stand aber in der ersten Fassung" for w in fehlende(alt, neu)]
        return {"systemMessage": "PF-Formprüfung: Die neue Kurzfassung ist nicht in Ordnung: " + "; ".join(mangel) + ". Es gilt der Fachreport."} if mangel else None
    kurz, folge = pruefe(text)
    antwort = {}
    if folge:
        antwort["systemMessage"] = "PF-Formprüfung: Der Modus ist begrenzt, diese Folgeglieder gehören nicht dazu: " + ", ".join(folge) + "."
    if kurz:
        zettel.write_text(json.dumps(kurz), encoding="utf-8")
        antwort |= {"decision": "block", "reason": (
            f"Formprüfung: Die Kurzfassung hat {saetze(kurz)} Sätze, erlaubt sind höchstens {HOECHSTENS} (system/output-contract.md). "
            "Gib nur die neue Kurzfassung aus, beginnend mit der Überschrift „■ Kurzfassung (PLAIN)“, ohne Einleitung und ohne den übrigen Bericht. "
            "Verdikt, Veto, VORLÄUFIG und „nicht beurteilbar“ bleiben darin stehen, nichts wird neu geprüft. "
            "Lass Nebensächliches weg, statt Sätze mit Semikolon oder Doppelpunkt aneinanderzuhängen.")}
    return antwort or None


def main():
    try:
        antwort = {"eingabe": eingabe, "stop": stop}[sys.argv[1]](json.loads(sys.stdin.buffer.read().decode("utf-8")))
        if antwort:
            print(json.dumps(antwort))  # ASCII: unabhaengig von der Zeichentabelle der Konsole
    except Exception as f:
        print(f"PF-Formpruefung ausgefallen: {f!r}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
