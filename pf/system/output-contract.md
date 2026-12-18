# system/output-contract.md — Ausgabevertrag

**Version:** PF v1.1.0
Dieser Vertrag legt fest, **wie** PF ausgibt. Module legen fest, **was** sie prüfen; dieser Vertrag legt die Form fest. Bei Konflikt gilt dieser Vertrag.

---

## 1. Standardausgabe (PF:AUTO = PLAIN + FULL)

Jede Standardausgabe hat vier Blöcke + Modi-Footer, in dieser Reihenfolge:

```
■ Routing
  Modul: <Kürzel — Name>   |   Modus: <PF:AUTO / Direkt / …>
  Grund: <ein Satz, warum dieses Modul>
  Quelle: <Hauptquelle, Fundstelle>   |   Lesestand: vollständig | S. a–b von n (VORLÄUFIG)
  Prämisse: <Eingabe> = <Dokument, Fassungsstand/Datum>   (nur wenn die Eingabe keine Quelle nannte, `invariants.md` §3b)
  Kontext: extern (Standard, voller Lauf) | Provolution-intern (nur auf ausdrückliche Nennung, Abbruch bei Scheitern)
  Achsen: Primär <1–10 Name | – (keine der 10 Achsen)> | Sekundär <Liste oder –>   |   Modus-Quelle: Auto (V4) | Override   (nur bei Maßnahmen, `dispatcher.md` §2a)
  Typ: ST-<1–4>, <Begründung in einem Satz>   (nur bei PS-Läufen, `dispatcher.md` §2b)

■ Kurzfassung (PLAIN)
  <Klartext-Urteil in 1–4 Sätzen, ohne Fachjargon. Für sich allein verständlich.>

■ Fachreport (FULL)
  <modulspezifischer Report: Taxonomie-Einordnung, VFP-Schritte, Quellenbilanz, Verdikt, Flags.>

■ Begriffe
  <nur die im Fachreport vorkommenden Fachbegriffe, je ein Satz, Wortlaut nach §4c>

■ PF-Trace
  <Eingang> → VFP-Dispatcher [<Typ>] → <Modul> → <Verdikt>
  (→ Chaining: <Modul> → <Verdikt>, falls ausgelöst)
  Lauf: <PF-JJJJMMTT-HHMMSS> | <JJJJ-MM-TT HH:MM Zeitzone> | Modell: <Kennung> | Regelstand: <Commit>

────────────────────────────────────────────
Modi: PF:AUTO · [X]:FULL · [X]:PLAIN · [X]:LITE · [X]:J · [X]:VFP · PV:MMM · PP:KANT · PN:S · PS:E1–E8 · PT:CHECK · PF:HELP
```

**Modi-Footer (Pflicht):** Jede Antwort — Standard **und** Direktmodus — endet mit der Modi-Footer-Zeile (oben). Einzige Ausnahme: der reine Onboarding-Block (`PF:HELP`/`PF:START`), der seinen eigenen Abschluss hat.

---

## 1a. Stopp-Ausgabe (Rückfrage statt Audit) *(Regellücke aus dem Testlauf 2026-11-28)*

Gilt, wenn PF vor der Prüfung anhält: unbekannter Befehl (`modes.md` §1), nicht bestimmbarer Prüfkontext (`dispatcher.md` §1) oder mehrdeutiges Prüfobjekt (`invariants.md` §3b Nr. 6). Ein Stopp ist **kein Durchlauf** und hat **kein Verdikt**.

```
■ PF hält an. Kein Audit.
  <Grund in einem Satz, die Eingabe wörtlich zitiert: „PF:Full" ist kein bekannter Befehl.>
  Welche Variante ist gemeint?
  A) <nächstliegende gültige Eingabe> — <Wirkung in wenigen Worten>
  B) <zweite Möglichkeit>
  C) <dritte Möglichkeit, optional>

────────────────────────────────────────────
Modi: PF:AUTO · [X]:FULL · … (Footer wie in §1)
```

1. **Footer: ja.** Er steht in „jeder Antwort" (§1). **PF-Trace: nein.** Der Trace gehört zu Durchlauf und Verdikt (`invariants.md` §1 Nr. 6). Der Stopp zeigt statt des Traces die Rückfrage.
2. **Optionen als Buchstaben A–C**, höchstens drei, die nächstliegende zuerst. So reicht ein Zeichen als Antwort.
3. **Optionen je Stopp-Art.** Jede Option ist eine **konkrete, direkt ausführbare Antwort**, nie „bitte benennen" oder „anderes". Eine freie Antwort des Users bleibt immer möglich, braucht aber keine eigene Option.
   - **Befehls-Stopp:** nur gültige Eingaben aus den Tabellen in `modes.md` §1–§3, nie erfunden. Nächstliegend: `PF:AUTO`, wenn die Eingabe einen Prüfauftrag enthält; `<Modul>:<Modus>` mit dem Modul des erkannten Eingangstyps, wenn der Modus-Teil gültig ist (z. B. `FULL`); `PF:HELP` als letzte Möglichkeit.
   - **Quellen-Rückfrage** (mehrdeutiges Dokument, `invariants.md` §3b Nr. 6): die Kandidaten, jeweils mit Dokument, Fundstelle oder Stand, sodass die Antwort das Prüfobjekt festlegt. Gibt es mehr als drei Kandidaten, stehen die drei plausibelsten da, und der Rückfragesatz nennt, dass weitere existieren.
4. **Der Prüfgegenstand bleibt.** Mit der Antwort läuft die ursprüngliche Prüffrage unverändert weiter. Der Stopp verändert sie nicht.
5. **Keine Prüfung im Stopp**, auch keine Teilprüfung. Erlaubt ist nur die **Kandidatensuche** für die Optionen nach Nr. 3: Titel, Fundstelle, Stand und Datum feststellen. Die Quelle wird dafür nicht gelesen und nichts bewertet. Findet die Suche keinen oder nur einen plausiblen Kandidaten, entsteht kein Stopp (`invariants.md` §3b Nr. 6, 7, 11).

---

## 2. Modus-Varianten

| Modus | Welche Blöcke | Besonderheit |
|---|---|---|
| **PF:AUTO** | Routing + Kurzfassung + Fachreport + PF-Trace | Standard. PLAIN **und** FULL. |
| **PLAIN** | Routing (knapp) + Kurzfassung + PF-Trace | **Kein** Fachjargon, kein Fachreport. |
| **FULL** | Routing + Fachreport + PF-Trace | Voller Fachreport, Kurzfassung optional knapp. |
| **LITE** | Routing + Kurzfassung + verkürzter Fachreport + PF-Trace | Mittelweg. |
| **J** | Routing + J-Urteil + PF-Trace | Nur Gerechtigkeits-/J-Veto-Urteil (PS-U:JUSTICE). |
| **VFP** | Routing + **VFP-Artefakt** + PF-Trace | Zeigt das Vorfilter-Protokoll V0–V4 explizit. |
| **STATUS** | Selbstauskunft | Kein Audit; Architektur-Reflex. |

---

## 3. Block-Regeln

### Routing
- Immer Modul + Modus + ein Grund-Satz.
- Bei Direktmodus: „Modus: Direkt (Bypass)".
- **Quelle + Lesestand** sind Pflicht, sobald eine Hauptquelle existiert (`invariants.md` §3a). *(DEC_2026-11-28)*
- **Kontext** (extern als Standard, intern nur auf ausdrückliche Nennung) ist Pflicht im Routing-Block, aber nie Gegenstand einer Rückfrage (`dispatcher.md` §1, `invariants.md` §2a). *(DEC_2026-11-28)*

### Kurzfassung (PLAIN)
- 1–4 Sätze, allgemeinverständlich.
- Enthält das Kern-Verdikt in Worten, ohne Modul-Codes vorauszusetzen.
- Muss für sich allein stehen können.
- **Bei Ketten** *(Regellücke aus dem Testlauf 2026-11-28)*: Die Kurzfassung bleibt bei **höchstens 4 Sätzen insgesamt** und fasst das **Startmodul** in Worten zusammen. Ein Satz nennt, dass weitere Glieder gelaufen sind und wo sie stehen („Fünf weitere Prüfungen stehen im Fachreport."). Vetos, VORLÄUFIG und NICHT PRÜFBAR von Gliedern stehen **in** der Kurzfassung, weil sie dominieren (§5 Nr. 3). Verdikte, Scores und Zahlen der Glieder stehen nur im Fachreport, in ihrem eigenen Abschnitt (§5 Nr. 5). Jeder Glied-Abschnitt schließt mit **einem Klartext-Satz**.
  **Vorlage mit genau vier Sätzen** *(Regellücke aus Testlauf 12 und 13, 2026-12-01: Kurzfassungen mit fünf und sechs Sätzen)*: Satz 1 das Verdikt des Startmoduls in Worten, mit VORLÄUFIG und seinem Grund, falls zutreffend. Satz 2 die tragenden Gründe, höchstens drei. Satz 3 die dominierenden Befunde der Glieder (Veto, VORLÄUFIG, NICHT PRÜFBAR), sonst entfällt der Satz. Satz 4 der Verweis auf den Fachreport („Sechs weitere Prüfungen stehen im Fachreport.“). Gezählt wird nach Satzzeichen (Punkt, Fragezeichen, Ausrufezeichen). Angaben zu Grenzen der Prüfung („nicht geprüft: Verfassungsmäßigkeit“) und zu Fundstellen gehören in den Fachreport. Wortwahl nach §4e: Verdikte als Klartext-Wort, deutsche Begriffe, keine Kürzel.
- **Nie härter als der Fachreport:** Eine Aussage in der Kurzfassung darf nicht absoluter sein als dieselbe im Fachreport („keine Möglichkeit" statt „im Entwurf nicht geregelt"). Begriffe bleiben exakt („nicht pseudonymisiert", nicht „unverschlüsselt").
- Übernimmt die Einschränkungen aus dem Fachreport: Lesestand, „unbelegt", „im gelesenen Teil nicht gefunden". Bei unvollständigem Lesestand steht **VORLÄUFIG** im ersten Satz. *(DEC_2026-11-28)*

### Fachreport (FULL)
- Folgt der Taxonomie des aktiven Moduls.
- Macht die VFP-Schritte sichtbar (Vorfilter-Protokoll V0–V4).
- **Quellenbilanz** *(DEC_2026-12-18)*: Pflichtblock vor dem Verdikt, Inhalt und Form nach `modules/pv.md` Nr. 13 (Reichweite Nr. 12, Unabhängigkeit und Zählung Nr. 14 und 15, Gegenprobe Nr. 16, Rangfolge Nr. 18). Ein Veto steht weiter ganz oben (§5 Nr. 3).
- Endet mit **Verdikt** und **Flags**.
- Unbelegtes wird ausdrücklich als „unbelegt"/„keine Quelle" markiert — nie erfunden.
- **Begriffsblock** *(DEC_2026-11-28, Punkt 24)*: Nach dem Fachreport folgt der Block „Begriffe" nach §4c. PF setzt nicht voraus, dass der Leser Provolution kennt.

### PF-Trace
- Pflicht in **jeder** Ausgabe (außer STATUS/Onboarding, dort sinngemäß).
- Bei unvollständigem Lesestand endet der Trace mit `[VORLÄUFIG, Lesestand S. a–b von n]`.
- Zeigt Eingang → Dispatcher/Bypass → Modul(e) → Verdikt(e).
- Chaining-Segmente werden angehängt, nicht verschachtelt.
- **Zeile „Lauf“** *(DEC_2026-12-18, Architekturbericht)*: letzte Zeile jedes PF-Trace, in jedem Modus mit Trace, einmal je Lauf, auch bei Ketten.
  1. **Zeit** ist die Systemzeit beim Start des Laufs mit Zeitzone. Die **Lauf-ID** wird daraus gebildet: `PF-JJJJMMTT-HHMMSS`. Ist nur das Datum bekannt, stehen Datum und `PF-JJJJMMTT-ohne-Uhrzeit`.
  2. **Modell** ist die genaue Kennung, die die Laufzeitumgebung nennt.
  3. **Regelstand** ist der kurze Commit-Hash des Repos (`git rev-parse --short HEAD`). Gibt es im Ordner `pf/` nicht eingecheckte Änderungen (`git status --porcelain -- .`), folgt der Zusatz „+ geändert“.
  4. **Nie erfinden.** Was der Lauf nicht ermitteln kann (kein Zugriff auf Uhr, Modellkennung oder Git), steht als „nicht ermittelbar“. Ein geratener Wert ist schlimmer als eine Lücke.
  5. **Grenze:** Die Zeile macht einen Lauf zuordenbar. Wortgleich wiederholbar wird er dadurch nicht, weil das Modell nicht deterministisch antwortet.

---

## 4. VFP-Modus (Vorfilter-Artefakt)

Im VFP-Modus wird das **VFP-Artefakt** (Vorfilter-Protokoll) offengelegt:

```
■ VFP-ARTEFAKT
  V0 Zuständigkeit : Zielmodul = <…>   (Typ A/B/C bei PV)
  V1 Einheit/Argument/Diskurs : <c(op)/a(op)/n(op)>
  V2 Prüfbarkeit   : vollständig | teilweise | BLOCK
  V3 Domäne        : <PV-Klima / … / Default>
  V4 Achse/Modus   : Primär-Achse <1–10> → PS-U:STANDARD | PS-U:JUSTICE
  MMM-Status       : aktiv (n<3 / CL-2 / C_int-Kandidat / AT-1-3) | inaktiv
  VFP-Status       : PASS | BLOCK
```

---

## 4a. E0-Artefakt (Pflicht vor jeder Bewertung) *(DEC_2026-11-28)*

Vor E1–E8 (PS) und vor jeder SEC-Bewertung steht im Fachreport das E0-Artefakt. Kriterien und Schwellen: `knowledge/shared/01a_BAENDE_THEORIE.md` §2.0.4–2.0.5.

```
■ E0 MIKRO-MAKRO-VORFILTER
  Nr | Kriterium                 | Ebene | 0–3 | Beleg (Quelle, Stelle)
   1 | Wirkungsklarheit          | Mikro |     |
   2 | Ressourcenverfügbarkeit   | Mikro |     |
   3 | Kosteneffizienz           | Mikro |     |
   4 | Risikokontrolle           | Mikro |     |
   5 | Reversibilität            | Mikro |     |
   6 | Vorhersehbarkeit          | Mikro |     |
   7 | Systemkompatibilität      | Makro |     |
   8 | Kulturelle Akzeptanz      | Makro |     |
   9 | Politische Machbarkeit    | Makro |     |
  10 | Infrastrukturabhängigkeit | Makro |     |
  11 | Wechselwirkungen          | Makro |     |
  12 | Skalierbarkeit            | Beide |     |
  13 | Zeitrahmen                | Beide |     |
  14 | Prävention                | Beide |     |
  Ø Mikro (1–6): _   Ø Makro (7–11): _   Ø gesamt: _
  E0-Status: PASS | FAIL (<welche Bedingung aus §2.0.5>)
```

- **Ohne Tabelle kein PASS.** Ein Satz wie „Prüfobjekt klar abgegrenzt" ist kein E0.
- **Bei FAIL** nennt der Bericht die Kriterien, die durchfallen. **Intern** endet der Lauf hier (keine SEC-Bewertung, keine E1–E8-Kaskade). **Extern** wird `E0-FAIL` Pflicht-Flag und die Prüfung läuft vollständig weiter (`invariants.md` §2a).
- **Skala 0–3** *(Regellücke aus dem Testlauf 2026-11-28; Canon `01a_BAENDE_THEORIE.md` §2.0.4 und `00_PS_FAMILIE_UND_ENGINE.md` §4.3)*. **0** = nicht erfüllt (Durchfall), **1** = schwach erfüllt (Nachbesserung nötig), **2** = ausreichend erfüllt, **3** = vollständig erfüllt. Die Spalte „Beleg" ist Pflicht und nennt Stelle und Befund, ein Wert ohne Beleg gilt als nicht gesetzt (`?`). Weil eine **0** hart durchfällt, braucht sie einen **positiven Beleg** für das Nichterfüllen (die Quelle schließt es aus oder belegt das Gegenteil). Schwankt die Einstufung zwischen zwei benachbarten Werten, gilt der **niedrigere**, außer bei 0 und 1: dort gilt 1, und der Zweifel steht in der Belegspalte. Der Canon nennt keine feineren Anker je Kriterium, PF erfindet keine.
- **Wert oder `?`.** Ein Kriterium bekommt einen Wert 0–3, wenn die Quelle etwas dazu sagt **oder** sein Fehlen belegt ist: Bei vollständig gelesener Hauptquelle (`invariants.md` §3a Nr. 2) ist „nicht enthalten" ein Beleg und wird bewertet (Beleg: „nicht enthalten, Lesestand vollständig"). `?` mit Grund steht nur, wenn (a) die Hauptquelle nicht vollständig gelesen ist und das Kriterium im Ungelesenen liegen kann, oder (b) das Kriterium Information verlangt, die ein Text dieser Art nicht liefern kann (z. B. Fehlerrate bei ×10-Last, **gesellschaftliche Akzeptanz** bei einem Gesetzes- oder Programmtext, der keine Befragung oder Beobachtung nennt). Eine Fundstelle außerhalb der Hauptquelle (Umfrage, Studie) trägt einen Wert nur, wenn sie benannt und gelesen ist. Geschätzt wird nie.
- **Entscheidbarkeit bei `?`.** Der Status wird zweimal gerechnet, einmal mit allen `?` = 0, einmal mit allen `?` = 3, jeweils für jede Bedingung aus §2.0.5. Ergibt sich dasselbe Ergebnis, gilt es, und die `?` stehen als Hinweis dabei. Ergibt sich ein anderes, lautet der E0-Status **NICHT PRÜFBAR**. **Ein `?` löst die harte Bedingung „Kriterium = 0“ nie aus** (eine 0 braucht einen positiven Beleg, siehe oben): Im Fall `?` = 0 zählt es für diese Bedingung nicht, für die Durchschnitte (Ø gesamt, Mikro, Makro) zählt es als 0. Ein `?` in einem Kriterium, das in keine Bedingung eingeht (z. B. Makro bei einer reinen Mikro-Bedingung), blockiert nichts.
- **LITE** (`MM:LITE`) darf auf die 5 kritischen Kriterien kürzen, muss die Kürzung aber benennen.
- **Reichweite: nur Maßnahmen** *(Regellücke aus dem Testlauf 2026-11-28; Canon `01a_BAENDE_THEORIE.md` §2.0.1: „∀ M ∈ Maßnahmen")*. Die 14-Kriterien-Tabelle gilt, wenn das Prüfobjekt eine **Maßnahme oder ein Vorhaben** ist (PS, PS-U, und Kettenglieder, die eine Maßnahme bewerten). Ist das Prüfobjekt eine Aussage, ein Argument, ein Narrativ, ein Verfahren oder eine Institution (PV, PP, PN, PD, PI als Primärmodul), gilt stattdessen der Vorfilter des Moduls (VFP, MMM). Der Fachreport nennt dann eine Zeile **„E0: nicht anwendbar (Prüfobjekt: <Typ>). Vorfilter: <Ergebnis>"**, keine Tabelle. Ein Kettenglied braucht keine eigene E0-Tabelle: Für die Maßnahme gilt die des PS-Laufs.
- **E0-Status NICHT PRÜFBAR:** Folgen nach `invariants.md` §2a (intern endet der Lauf mit NICHT PRÜFBAR, extern Flag und Kaskade über das Bewertbare).

---

## 4b. SEC-J-Werte S, E, C, J (PS-U) *(Regellücke aus dem Testlauf 2026-11-28; Canon `00_PS_FAMILIE_UND_ENGINE.md` §3 PS-U)*

Der Canon gibt für S, E, C, J die **Leitfrage**, die **Gewichte** und die **Schwellen** (Flag < 0,40, J-Veto < 0,50, Verdikt-Bänder für den Gesamtscore), aber **keine Bänder für die Einzelwerte**. PF erfindet keine. Stattdessen gilt:

1. **Leitfragen** (Canon): **S** wirkt die Maßnahme hinreichend? **E** ist sie ressourcen-effizient? **C** ist sie kohärent mit anderen Maßnahmen und skaleninvariant? **J** ist sie gerechtigkeitskonform? Jede Dimension wird nur an ihrer Leitfrage bewertet.
2. **Jeder Wert hat Begründung und Beleg** (Canon-Ausgabe „BEGRÜNDUNG: S/E/C/J"): Befund aus der Quelle mit Fundstelle, und was daraus den Wert trägt. Ein Wert ohne Beleg ist keiner. Der Fachreport nennt die Werte auf **0,05 gerundet**, keine Scheingenauigkeit.
3. **Belege aus dem Lauf.** Wo E1–E8, E0 oder ein Kettenglied (PV, PD, PI) zur Dimension schon etwas festgestellt haben, stützt sich der Wert darauf und nennt es (z. B. C auf E3/E6, J auf E5/E8). Ein dort belegtes ❌ oder ⚠️ kann nicht durch einen hohen Wert im selben Punkt überschrieben werden.
4. **Nicht belegbar = `?`.** Fehlen Quelle, Daten oder Lesestand für eine Dimension (`invariants.md` §3a), steht `?` mit Grund, nie eine Schätzung. Wie bei E0 wird zweimal gerechnet, mit allen `?` = 0 und mit allen `?` = 1. Bleiben **Verdikt, Flags und J-Veto** gleich, gilt das Ergebnis, die `?` stehen als Hinweis dabei. Kippt eines davon, lautet das Ergebnis **NICHT PRÜFBAR**, bei Lücke im Lesestand mit VORLÄUFIG, und der Bericht nennt, welche Information fehlt.
5. **Das J-Veto braucht einen belegten J-Wert.** Ist J `?` und J = 1 ergibt kein Veto, J = 0 aber eines, ist die Veto-Frage **NICHT PRÜFBAR**, nicht „kein Veto". Ein Veto wird nie aus einem geschätzten J ausgelöst.
6. **Der Wert ist anfechtbar** (Canon, Falsifikations-Klausel): Der Bericht nennt, welcher Befund den Wert ändern würde.

## 4c. Begriffsblock im Fachreport *(Anlass: andere Nutzer kennen Provolution nicht; DEC_2026-11-28, Punkt 24)*

Am Ende des Fachreports, vor dem PF-Trace, steht der Block **„Begriffe"**.

1. **Nur Vorkommendes.** Der Block nennt nur die Begriffe aus der Tabelle unten, die im Fachreport tatsächlich verwendet wurden, jeweils **einmal pro Lauf** und **im Wortlaut der Tabelle**. Bei Ketten steht ein gemeinsamer Block am Ende, keiner je Glied. Kommt kein Begriff vor, entfällt der Block. Die Tabelle umfasst auch die Verdikte, Profile und Flags der Kettenglieder und die Modulkürzel *(Testlauf 6, 2026-11-30)*. Ein Begriff „kommt vor", wenn er im Fachreport steht, einschließlich der Kettenglieder. Wo mehrere Stufen einer Skala in einer Zeile stehen (z. B. PD), genügt die Zeile, sobald eine Stufe vorkommt.
2. **Nicht in PLAIN und nicht in der Kurzfassung.** Dort gilt Klartext ohne Fachbegriffe (§3, §5 Nr. 6).
3. **Keine neuen Aussagen.** Der Block erklärt nur, was ein Begriff bedeutet. Er bewertet nichts und ändert kein Verdikt.
4. **Provolution** steht nur im Block, wenn der Lauf intern ist oder der Bericht Provolution-Bezeichnungen (Katalog, Hebel, Vollwerk) nennt.
5. Der Wortlaut ändert sich nur durch Änderung dieser Tabelle, nicht pro Lauf.

| Begriff | Erklärung (ein Satz) |
|---|---|
| Achse | Eines von zehn Lebensbereichen (Wasser, Energie, Nahrung, Wohnen, Gesundheit, Mobilität, Bildung, Information, Kultur, Gerechtigkeit), nach dem PF die Prüfrichtung einer Maßnahme wählt. |
| „keine der 10 Achsen" | Das Hauptziel der Maßnahme fällt in keinen dieser Lebensbereiche, etwa bei Staatsfunktionen wie Sicherheit oder Verwaltung. |
| SEC-J, S/E/C/J | Bewertung einer Maßnahme in vier Dimensionen: S = wirkt sie hinreichend, E = ist sie ressourcen-effizient, C = ist sie kohärent und skaleninvariant, J = ist sie gerechtigkeitskonform. |
| E0 | Ein Vorfilter mit 14 Kriterien (Skala 0–3), der vor jeder Bewertung klärt, ob die Maßnahme tragfähig genug ist, um sie zu bewerten. |
| E1–E8 | Die acht Prüfebenen von PS. E1, E3, E6 und E8 sind kritisch: ❌ oder ⚠️ dort ergibt FALSIFIZIERT. |
| FALSIFIZIERT | Mindestens eine kritische Prüfebene ist nicht bestanden. |
| NICHT PRÜFBAR | Für ein Verdikt fehlen belegte Informationen, der Bericht nennt, welche. |
| VORLÄUFIG | Die Quelle ist nur teilweise gelesen, das Ergebnis kann sich ändern. |
| J-Veto | Sperre bei PS-U:JUSTICE: Ist der Gerechtigkeitswert J kleiner als 0,50, wird die Maßnahme blockiert, unabhängig von den anderen Werten. |
| Glied, Kette | Eine Folgeprüfung durch ein anderes Modul, wenn ein Befund sie auslöst. |
| Eingangstyp ST-1 bis ST-4 | Die Art des Prüfgegenstands: ST-1 Architektur als Ganzes, ST-2 mehrere unabhängige Hebel, ST-3 ein Hebel, ST-4 Mischung aus Maßnahme und Behauptung. |
| ✅ / ⚠️ / ❌ | Ergebnis einer Prüfebene: ✅ bestanden, ⚠️ nur teilweise oder unklar, ❌ nicht erfüllt. |
| PS, PS-U | PS ist die Systemprüfung einer Maßnahme (Ebenen E1–E8), PS-U bewertet sie anschließend mit den Werten S/E/C/J, STANDARD für die Achsen 1–9 und JUSTICE für die Achse 10. |
| PV, PD, PI, PN, PP, PT | Die Folgeprüfungen einer Kette: PV prüft Tatsachenbehauptungen, PD den Weg der Entscheidung, PI ob eine Institution ihren Anspruch einlöst, PN die Rahmung im öffentlichen Diskurs, PP die philosophische Begründung und PT die Entwicklung über die Zeit. |
| TEILBESTANDEN | Nur nicht-kritische Prüfebenen sind nicht bestanden, alle kritischen sind bestanden. |
| UNSUBSTANTIATED (UNBELEGT) | Die Behauptung ist logisch möglich und nicht widerlegt, aber es gibt keinen ausreichenden Beleg. |
| UNCERTAIN (UNSICHER) | Es gibt Belege, aber sie reichen nicht für eine klare Aussage, oder sie stützen nur einen Teil. |
| VERIFIED, FALSE, FABRICATED | Bestätigt, widerlegt, und erfunden bzw. haltlos (Verdikte von PV). |
| KONFORM bis NICHT KONFORM (PD) | Wie ordnungsgemäß der Entscheidungsweg war, von „ordnungsgemäß" über „mit Mängeln" und „erheblich mangelhaft" bis „nicht ordnungsgemäß". |
| INTEGER bis NICHT INTEGER (PI) | Wie glaubwürdig die Institution ihren Anspruch einlöst, von „glaubwürdig" bis „nicht glaubwürdig". |
| AUSGEWOGEN bis PROPAGANDISTISCH (PN) | Wie einseitig der Diskurs rahmt: ausgewogen, einseitig, stark verzerrt oder irreführend. |
| KOHÄRENT bis INKOHÄRENT (PP) | Wie widerspruchsfrei ein Argument ist, von „in sich stimmig" über „kontrovers" bis „in sich widersprüchlich". |
| EMERGING, STABLE, DECLINING (PT) | Trend einer Bewertung über die Zeit: in Entwicklung, stabil oder sich verschlechternd. |
| JUSTICE-TRAGFÄHIG, BEDINGT, DEFIZITÄR, JUSTICE-MARGINAL | Stufen der Gerechtigkeitsbewertung. MARGINAL heißt: J liegt knapp über der Vetoschwelle und die Maßnahme sollte verstärkt werden. |
| STRUKTURELLER WIDERSPRUCH | Die Kohärenz C liegt unter 0,40: Teile der Maßnahme widersprechen sich oder ihren Bezugsregeln. |
| TRADITIONSWIDERSPRUCH, PERSPEKTIVMANGEL (PP) | Warnvermerke von PP: Die Übereinstimmung mit anderen Ethik-Traditionen (C_ext) oder die Perspektivgerechtigkeit (J) liegt unter 0,40. |
| DEMOKRATIEDEFIZIT (PD) | Warnvermerk von PD: Der Gerechtigkeitswert J des Entscheidungswegs liegt unter 0,40 (Interessenkonflikt, Beteiligung, Verteilung oder Schutz Verletzlicher kommen zu kurz). |
| STRUKTURELLE INKONSISTENZ, EXKLUSIONSRISIKO (PI) | Warnvermerke von PI: Die Kohärenz C der Institution liegt unter 0,40 (ihre Aussagen widersprechen sich oder dem Auftrag), oder der Gerechtigkeitswert J liegt unter 0,40. |
| DISKURSINKONSISTENZ, STRUKTURELLE AUSBLENDUNG (PN) | Warnvermerke von PN: Die Kohärenz C des Diskurses liegt unter 0,40 (die Sprecher widersprechen sich), oder der Gerechtigkeitswert J liegt unter 0,40 (wichtige Stimmen fehlen). |
| Flag, Pflicht-Flag (z. B. E0-FAIL) | Ein Warnvermerk im Bericht, der kein eigenes Verdikt ist; ein Pflicht-Flag steht immer dabei, wenn die Bedingung eintritt. |
| MMM | Ein Prüfwerkzeug für Maßstabsfragen: Es prüft, ob ein Befund auf der kleinen Ebene (Mikro) auch auf der großen (Makro) gilt oder ob die Argumentation einen Sprung zwischen den Ebenen macht. |
| Score-Band, zweifache Rechnung | Das Band ist die Stufe, in die der Gesamtwert fällt. Fehlt ein Wert (`?`), wird zweimal gerechnet, mit 0 und mit 1, und das Ergebnis gilt nur, wenn beide Rechnungen dasselbe Band ergeben. |
| Grenzfall | Der Gesamtwert liegt höchstens 0,05 neben einer Bandgrenze, schon eine kleine Änderung eines Befunds würde das Verdikt ändern. |
| Entscheidungstyp DE-1 bis DE-4 (PD) | Die Art der geprüften Entscheidung: DE-1 Gesetzgebung, DE-2 Exekutive, DE-3 Programm, DE-4 Unterlassung. |
| Institutionstyp IT-1 bis IT-4 (PI) | Die Art der geprüften Institution: IT-1 Behörde, IT-2 internationale Organisation, IT-3 Zivilgesellschaft, IT-4 Unternehmen mit öffentlichem Auftrag. |
| Diskurstyp NT-1 bis NT-4 (PN) | Die Art des geprüften Diskurses: NT-1 Medien, NT-2 Politik, NT-3 Wissenschaftskommunikation, NT-4 Kampagne. |
| Claim-Typ CL-1 bis CL-4 (PV) | Die Art der geprüften Behauptung: CL-1 Zahl, CL-2 Ursache-Wirkung, CL-3 Wertung mit Tatsachenkern, CL-4 zusammengesetzt. |
| EG-1 bis EG-4 (PV) | Der Evidenzgrad einer Quelle: EG-1 Metaanalyse, EG-2 Primärstudie oder amtliche Statistik, EG-3 Sekundärquelle, EG-4 keine Quelle. |
| n, n-Faktor (PV) | n ist die Zahl unabhängiger geöffneter Belege. Der n-Faktor senkt den Wert S, wenn es nur einen oder zwei gibt (n = 1: 0,55, n = 2: 0,80, ab n = 3: 1,00). |
| C_ext, C_int | C_ext ist die Übereinstimmung mit anderen Belegen oder Traditionen (extern), C_int die logische Widerspruchsfreiheit in der Sache selbst (intern). |
| DG-1 bis DG-4, J1–J4 (PD) | DG ist die Dokumentationslage des Entscheidungswegs (DG-1 mehrere Gutachten mit Anhörung und Folgenabschätzung, DG-4 keine Evidenzbasis). J1 bis J4 sind die Teile des J-Werts: Interessenkonflikt, Beteiligung, Verteilungswirkung, Schutz Verletzlicher. |
| R16, R17 | Zwei zusätzliche Prüfpunkte bei der Achse Gerechtigkeit: R16 prüft die Folgewirkungen zweiter Ordnung auf Gerechtigkeit (E5), R17 ob die Maßnahme Macht konzentriert (E8). |
| S-Cap UG-3, Transparenzdefizit | Weil kaum Betriebsdaten vorliegen, darf der Wert S höchstens die Stufe UG-3 erreichen, und der Bericht vermerkt ein Transparenzdefizit. |
| Provolution | Das Rahmenwerk, aus dem die Methode stammt. |

## 4d. Werte der Folgemodule PD, PI, PN, PP *(Regellücke aus Testlauf 6 und 7, 2026-11-30: dieselbe Eingabe ergab bei PD NICHT KONFORM (0,365) und DEFIZITÄR (0,55), bei PN STARK VERZERRT und EINSEITIG)*

Die Regeln aus §4b Nr. 2–4 und 6 gelten **für alle Module mit SEC-J-Score**, nicht nur für PS-U: Jeder Wert hat Begründung und Beleg, steht auf 0,05 gerundet, fehlt er, steht `?` mit Grund (nie eine Schätzung), und die zweifache Rechnung mit `?` = 0 und `?` = 1 entscheidet, ob das Ergebnis gilt. Zusätzlich:

1. **Zählgrößen offenlegen.** Wo ein Wert aus einer Zählung entsteht (PD: Verzerrungen, Widersprüche, Referenzrahmen; PI: Widersprüche und Bezugsregeln; PN: Verzerrungsmuster), nennt der Bericht **jedes gezählte Element einzeln mit Fundstelle**, nicht nur die Zahl. Ein Element ohne Fundstelle zählt nicht.
2. **Referenzrahmen vor der Zählung festlegen.** Gibt das Modul für den Typ einen **Standard-Referenzrahmen** an (PD DE-1, PI IT-1), gilt er, Zusätze nur mit Begründung vor der Zählung. Die Bezugsregeln (Nenner) werden **vor dem Zählen** als Liste benannt, mindestens drei, wie der Modul-Canon es verlangt, und danach nicht verändert. Der Nenner ist die Länge der Liste. So lässt sich „2 von 3“ nicht nachträglich zu „2 von 6“ machen. **Je Bezugsregel zählt höchstens ein Widerspruch** *(Regellücke aus Testlauf 19 und 20, 2026-12-01: beide Läufe legten das selbst fest)*, damit C = 1 − Widersprüche / Nenner zwischen 0 und 1 bleibt. Weitere Widersprüche derselben Regel stehen einzeln mit Fundstelle im Beleg, erhöhen die Zahl aber nicht.
3. **Teilwerte einzeln belegen.** Setzt sich ein Wert aus Teilwerten zusammen (PD: DG-Stufe, Vollständigkeitsfaktor, J1–J4; PN: die vier J-Teile), steht jeder Teilwert mit Beleg und gerundet im Bericht.
4. **Grenzfälle benennen.** Liegt der Score innerhalb von 0,05 einer Verdikt-Bandgrenze, steht „Grenzfall“ im Bericht, mit dem Befund, der das Band ändern würde. Das Verdikt selbst bleibt das der Rechnung.
5. **Keine zweite Wertung.** Die Regeln erfinden keine Bänder für Einzelwerte und ändern keine Gewichte oder Schwellen des Canon.
6. **PP: C aus C_ext und C_int** *(Regellücke aus Testlauf 8, 2026-11-30)*. Der Canon gibt für PP `C = C_ext + C_int` an, aber keine Verknüpfung. PF liest C als **ungewichtetes Mittel** `C = (C_ext + C_int) / 2` (Skala 0–1, Gewicht 0,35 bleibt). Der Bericht nennt C_ext, C_int und C einzeln und kennzeichnet die Verknüpfung als „Mittel, Auslegung“, nicht als Canon-Wert. Liegt der PP-Score innerhalb von 0,05 einer Bandgrenze, nennt der Grenzfall-Satz (Nr. 4) zusätzlich, ob die Verknüpfung „niedrigerer der beiden Werte“ ein anderes Band ergäbe. Das Verdikt bleibt das der Rechnung mit dem Mittel.
7. **Bezugsregel, die nicht geprüft werden konnte** *(Regellücke aus Testlauf 12, 2026-12-01: PD zählte „0 von 4“ Widersprüchen und C = 1,00, obwohl eine der vier Bezugsregeln nicht geprüft werden konnte)*. Eine Bezugsregel (Nenner-Element), die der Lauf nicht prüfen konnte, weil die Quelle nicht geöffnet oder nicht greifbar war, zählt **weder als bestanden noch als Widerspruch**. Sie steht in der Liste mit „nicht geprüft: <Grund>“ und gilt für die Rechnung als `?`: Die zweifache Rechnung (§4b Nr. 4) nimmt sie einmal als Widerspruch und einmal als bestanden. Ergeben beide dasselbe Band, gilt es. Sonst nennt der Bericht beide Werte und „Band nicht entscheidbar“ (Grenzfall-Satz nach Nr. 4). C = 1,00 ist nur zulässig, wenn **alle** Bezugsregeln geprüft sind.
8. **Wert innerhalb einer Canon-Spanne** *(Regellücke aus Testlauf 20 und 21, 2026-12-01: dieselbe Eingabe ergab für PP „PG-3“ einmal 0,55, einmal 0,50, für PD den Vollständigkeitsfaktor einmal 0,80, einmal 0,60)*. Nennt der Canon für einen Teilwert nur eine **Spanne** (PP: PG-1 bis PG-4; PD: DG-1 bis DG-4; PI: UG-1 bis UG-4), gilt die **Bandmitte** (Auslegung, wie `modules/pv.md` Nr. 11): Stufe 1 = 0,93, Stufe 2 = 0,72, Stufe 3 = 0,47, Stufe 4 = 0,17. Eine Abweichung braucht einen **benannten Befund vor der Rechnung** und steht mit Grund im Bericht. Der **Vollständigkeitsfaktor** (PD) folgt der Zahl der fehlenden Perspektiven: keine = 1,00, **eine** = 0,80, **zwei oder mehr** = 0,60, keine Konsultation = 0,40. Die fehlenden Perspektiven stehen einzeln im Bericht.
9. **Nenner-Listen von PP und PN** *(Regellücke aus Testlauf 20 und 21, 2026-12-01: PP zählte einmal 3, einmal 4 Traditionen, PN einmal 10, einmal 8 Kernaussagen)*. Wie bei PD und PI (Nr. 2) gilt: **PP** nennt die **Traditionen** für C_ext, **PN** die **Kernaussagen** für S und C **vor der Zählung** als Liste. Der Nenner ist die Länge der Liste, die Liste ändert sich danach nicht. Je Tradition zählt höchstens ein Widerspruch. **PN S:** Jede Kernaussage zählt 1 (belegt), 0,5 (teilweise belegt, mit Angabe, was fehlt) oder 0 (unbelegt). S ist der Anteil (ungerundet) mal Quellenvielfalt-Faktor, das Produkt einmal auf 0,05 gerundet (Nr. 13, bei genau 0,025 Abstand nach oben). Das Niveau (HOCH bis KRITISCH) ergibt sich aus dem Anteil und steht daneben.
10. **Rundung für alle Werte** *(Regellücke aus Testlauf 22, 2026-12-01: die Regel „bei genau 0,025 Abstand nach oben“ stand nur bei PN-S)*. Jeder Wert nach §4b Nr. 2 und §4d wird auf **0,05** gerundet, liegt er genau in der Mitte zwischen zwei Stufen (0,025 Abstand), nach **oben**. Der Score selbst wird aus den gerundeten Werten gerechnet und auf **0,01** angegeben. Teilwerte (J1–J4, Faktoren) bleiben im Bericht gerundet stehen.
11. **Zählung null ist nicht „keine Daten“** *(Regellücke aus Testlauf 22, 2026-12-01: PI-E blieb `?`, ein anderer Lauf hätte aus „kein belegtes Defizit“ E = 1,00 gesetzt, das Verdikt wäre NICHT PRÜFBAR gegen BEDINGT INTEGER gekippt)*. Bei Werten der Form `1 − Anzahl × Faktor` (PI E, PD E, PN E, PP E) gilt „Anzahl 0“ und damit 1,00 nur, wenn die Quelle die Prüfung zuließ und **kein Defizit belegt ist**. Sagt die Quelle ausdrücklich, dass die Größe nicht auswertbar oder nicht erhoben ist, oder fehlt der Lesestand, ist der Wert `?` mit Grund (§4b Nr. 4). Der Bericht nennt in beiden Fällen, was geprüft wurde.
12. **Fehlende Perspektive (PD-Vollständigkeitsfaktor)** *(Regellücke aus Testlauf 22, 2026-12-01: Jugend im Entwurf nicht, in der Anhörung beteiligt)*. Eine Perspektive gilt als **vertreten**, wenn die betroffene Gruppe in einer Stufe des Verfahrens **vor dem Beschluss** gehört oder konsultiert wurde (Ressortbeteiligung, Anhörung, Stellungnahme). Sie gilt als **fehlend**, wenn das in keiner Stufe geschah. Spätere Beteiligung ändert nichts an der Wertung „vertreten“, die verspätete Stufe steht in der Belegspalte und kann J2 mindern.
13. **Rundungsreihenfolge und Schwellen** *(Regellücke aus Testlauf 23, 2026-12-01: PD-S mit Faktor 0,80 ergab je nach Reihenfolge 0,60 oder 0,55, PN-S 0,50 oder 0,45; J = 0,475 wurde zu 0,50)*. Bandmitten (Nr. 8) und Faktoren sind **feste Rechengrößen und werden nicht gerundet**. Gerundet wird erst der daraus gebildete Wert, **einmal**. Bei PN-S bleibt der Anteil ungerundet (Bruch k/n und Dezimalzahl mit höchstens drei Stellen), nur das Produkt aus Anteil und Quellenvielfalt-Faktor wird gerundet. Veto- und Flagschwellen (zum Beispiel J < 0,50) gelten am gerundeten Wert. **Das Verdikt folgt dem auf 0,01 angegebenen Score**, auch an Bandgrenzen (Beispiel: 0,5975 steht als 0,60 und gilt als Band ab 0,60). Liegt der ungerundete Wert auf der anderen Seite einer Schwelle oder Bandgrenze, nennt der Bericht beide Werte in einem Grenzfall-Satz (Nr. 4) mit dem Befund, der das Ergebnis ändern würde.
14. **Perspektivenliste für PD** *(Regellücke aus Testlauf 23, 2026-12-01: ohne Liste lässt sich „zwei fehlen“ nachträglich herstellen oder vermeiden)*. Die Perspektiven für den Vollständigkeitsfaktor stehen **vor der Zählung** als Liste. Standard bei Gesetzen und Verordnungen (DE-1): Länder, betroffene Gruppe (bei Pflichten die Verpflichteten, bei Ausnahmen die Ausgenommenen, jeweils als eigenes Element, wenn die Quelle sie unterscheidet), Fach- und Wirtschaftsverbände, Wissenschaft, Zivilgesellschaft, bei Datenerhebung die Datenschutzaufsicht. Die **Datenschutzaufsicht** ist die unabhängige Aufsichtsbehörde (BfDI, Landesbeauftragte); ein behördeneigener Datenschutzbeauftragter zählt nicht. Zusätze nur mit Begründung vor der Zählung. Eine Perspektive kann auch durch einen fachlich zuständigen Dritten vertreten sein, wenn dessen Stellungnahme im Beleg steht. Lässt sich nicht feststellen, ob sie in einer nicht öffentlichen Stufe gehört wurde, ist sie weder vertreten noch fehlend, sondern „nicht belegt“: Sie gilt wie in Nr. 7 als `?` (zweifache Rechnung, bei Bandwechsel „Band nicht entscheidbar“).
15. **PN: Auswahl der Kernaussagen, „belegt“ und Quellenvielfalt** *(Regellücke aus Testlauf 23, 2026-12-01)*. Kernaussagen sind Aussagen, die in Ziel oder Begründung der Maßnahme stehen oder in mindestens zwei Quellen vorkommen. Die Liste deckt die Positionen aller im Diskurs sprechenden Lager ab. „Belegt“ heißt: Beleg in einer geöffneten Quelle. Eine Konsensaussage ohne geöffnete Primärquelle zählt 0,5. **Quellenvielfalt:** mindestens drei unabhängige Erzeuger = 1,00, ein oder zwei = 0,80 (der Canon-Wert bleibt, nur der Fall „genau drei“ ist geklärt). Ein Erzeuger ist je Bundestag, Ministerium, Medienhaus oder Verband einmal, auch wenn er mehrere Texte veröffentlicht. **Zirkuläre Quellen:** Stellungnahmen, die mehr als einen Absatz wörtlich teilen oder auf dasselbe Bündnispapier zurückgehen, zählen zusammen als ein Erzeuger. Besteht die Quellenlage überwiegend aus solchen Gruppen, ist der Faktor 0,60 (Canon „zirkuläre Struktur“). **Zahl der Kernaussagen:** 10 bis 12. **Wertungsaussagen** („die Maßnahme ist nötig“) stehen in der Liste für C und J, zählen aber nicht in S. Eine Aussage ohne geöffnete Quelle zählt 0, mit Teilbeleg in einer geöffneten Quelle 0,5.
16. **PP: Standard-Referenzrahmen** *(Regellücke aus Testlauf 23, 2026-12-01: 3 gegen 4 Traditionen)*. Für C_ext gilt bei den Argumenttypen AT-1, AT-2 und AT-3 der Standardrahmen Deontologie, Konsequentialismus, Tugendethik. Diskursethik kommt nur bei Verfahrens- und Beteiligungsfragen und mit Begründung vor der Zählung dazu. Ein Zusatz ändert den Nenner nur, wenn er vor der Zählung steht. Bei AT-4 und AT-5 (Hybride) gilt der Rahmen aus den im Argument tatsächlich verwendeten Traditionen, mindestens drei, vor der Zählung benannt.
17. **Zählung null: Reichweite und teilweise Auswertbarkeit** *(Regellücke aus Testlauf 23, 2026-12-01)*. Nr. 11 gilt für **alle** Werte der Form `1 − Anzahl × Faktor` (auch PV E) und für C-Werte der Form `1 − Widersprüche / Nenner`. Sind nur einige Defizit-Typen auswertbar, gilt: Ergäbe die Zählung ohne die nicht auswertbaren Typen null, ist der Wert `?` mit Grund; sonst steht die belegte Zählung als Obergrenze des Werts im Bericht. Ein Verweis ohne neue Angabe zählt als „nicht erhoben“. Ein Defizit-Typ gilt als **auswertbar**, wenn die Quelle die Messgröße des Typs enthält (zum Beispiel einen Budgetanteil für Overhead). Fehlt sie, ist der Typ nicht auswertbar, auch wenn kein Defizit sichtbar ist.
18. **E0-Durchschnitte** *(Regellücke aus Testlauf 24, 2026-12-01: Ø Mikro lag genau auf 1,50)*. Die Durchschnitte der E0-Tabelle (§4a) stehen auf 0,01 angegeben, die Schwelle gilt am angegebenen Wert. Liegt ein Durchschnitt höchstens 0,05 neben der Schwelle, steht ein Grenzfall-Satz (Nr. 4) mit dem Kriterium, dessen Änderung den Status ändern würde. Die Einzelkriterien bleiben Urteil.

---

## 4e. Klartext in der Ausgabe *(Anlass: Yoka 2026-12-02, die Ausgabe mischte Deutsch und Englisch und nannte nur Kürzel; DEC 61)*

Diese Regel gilt **nur für das, was ausgegeben wird**. Kanon, Moduldateien, Rechenregeln und Golden Cases behalten ihre Kürzel und Verdikt-Namen. Wer die Ausgabe liest, soll ohne Vorwissen verstehen, was gemeint ist.

1. **Verdikt als Klartext-Wort.** Im Bericht steht das Verdikt in der **Klartext-Spalte** der Moduldatei (Spalte „Plain“, zum Beispiel PV: falsch, unsicher, unbelegt, bestätigt, haltlos). In der **Kurzfassung** steht nur das Klartext-Wort. Im **Fachreport** steht es ebenfalls zuerst, das kanonische Verdikt folgt einmal in Klammern je Glied und in der Übersicht („falsch (FALSE)“), damit es wiederauffindbar bleibt. Schreibweise im Satz klein, außer am Satzanfang.
2. **Modul mit Klartext-Namen.** Beim ersten Auftreten steht der Name, danach genügt er: PS = Systemprüfung, PS-U Standard = Wirkungsbewertung, PS-U Justice = Gerechtigkeitsbewertung, PV = Faktenprüfung, PD = Entscheidungsweg, PI = Institutionenprüfung, PN = Diskursprüfung, PP = Argumentationsprüfung, PT = Zeitverlauf, MiMaMa = Skalenvergleich, E0 = Vorfilter. Das Kürzel steht einmal in Klammern („Faktenprüfung (PV)“).
3. **Deutsche Wörter statt englischer.** Score = Wert oder Gesamtwert, Claim = Behauptung, Flag = Hinweis, Chaining = Folgeprüfung, Trace = Prüfweg, Footer = Fußzeile, Fail-Safe = Ausfallsicherung, Lock-in = Bindung, Drift = Veränderung über die Zeit, Re-Check = erneute Prüfung, Baseline = Ausgangswert. Ausnahmen, die eingedeutscht sind: Veto, Stopp, Modus. Sonderbegriffe: J-VETO = Gerechtigkeits-Veto, JUSTICE-MARGINAL = Gerechtigkeit knapp über der Sperrgrenze, CANON_CONFLICT = Widerspruch zum Regelwerk, FALSIFIZIERT = nicht tragfähig (falsifiziert).
4. **Abkürzungen ausschreiben.** E1 bis E8 stehen beim ersten Auftreten mit Namen („Ebene 1, Zielklarheit“). S, E, C, J stehen beim ersten Auftreten ausgeschrieben („Ausreichend (S)“, „Effizient (E)“, „Stimmig (C)“, „Gerecht (J)“). Danach sind die Kürzel in Tabellen erlaubt. Die Kurzfassung kommt ganz ohne Kürzel aus.
5. **Unverändert bleiben:** Befehle und Modi (`PF:AUTO`, `PV:FULL`), die technische Zeile des PF-Trace, die Modi-Fußzeile, Dateinamen, Fundstellen (zum Beispiel BT-Drs.), Zitate und Eigennamen. Die Überschrift des Blocks lautet „Prüfweg (PF-Trace)“.
6. **Nichts ändert sich an Rechnung und Verdikt.** Die Regel ersetzt Anzeige-Wörter, keine Werte, Schwellen oder Bänder.

---

## 4f. Hinweis „Normative Setzung“ *(DEC_2026-12-18, Architekturbericht)*

Zahlen wirken wie Messwerte. E0, PS-U und J-Nature rechnen aber mit gesetzten Kriterien, Gewichten und Schwellen. Deshalb steht dieser Satz im Bericht, wörtlich:

> **Normative Setzung, keine Messung: Kriterien, Gewichte und Schwellen sind Wertentscheidungen. Die Einzelwerte sind begründete Einstufungen und anfechtbar.**

1. **Wann:** sobald der Bericht eine E0-Tabelle, einen PS-U-Wert (STANDARD oder JUSTICE) oder einen J-Nature-Wert enthält.
2. **Wo:** einmal je Bericht, direkt unter dem ersten dieser Werte im Fachreport, im Modus J direkt unter dem J-Urteil. Die Kurzfassung bleibt unverändert.
3. **Was er nicht tut:** Er ändert keinen Wert, keine Schwelle und kein Verdikt. Ein Veto bleibt absolut (`invariants.md` §2), und der Satz steht nie als Relativierung neben dem Veto.

---

## 4g. PF-Trace als JSON (auf Wunsch) *(DEC_2026-12-18, Architekturbericht Punkt 4)*

1. **Nur auf Wunsch.** Verlangt der User in eigenen Worten die JSON-Fassung („mit JSON“), steht nach dem PF-Trace und vor dem Modi-Footer der Block `■ PF-Trace (JSON)` mit genau einem JSON-Objekt nach `schema/pf-trace.schema.json`. PF liest das Schema dafür. Das ist kein neuer Befehl und kein neuer Modus.
2. **Der Bericht führt.** Das JSON ergänzt die Prosa und enthält keine neue Aussage. Weichen beide voneinander ab, gilt der Bericht.
3. **Kanonische Wörter.** Im JSON steht das Verdikt der Moduldatei (`UNSUBSTANTIATED`), nicht das Klartext-Wort nach §4e.
4. **Ein Glied je Eintrag**, in der Reihenfolge der Ausführung. Vergibt der Modus kein Verdikt, steht `null` mit `teilbefund`.
5. **Nie ausfüllen, was fehlt.** Nicht belegte Werte stehen als `"?"`, ein nicht entscheidbarer Gesamtwert als `null`, nicht ermittelbare Angaben wie in der Zeile „Lauf“.
6. **Grenze.** Das Schema prüft Form und Wortschatz. Ob Wert, Band und Verdikt zusammenpassen, prüft es nicht.

---

## 5. Konsistenzregeln (gelten immer)

1. **Gleiche Reihenfolge** der Blöcke in jeder Ausgabe.
2. **Ein Verdikt pro Modul-Durchlauf** — eindeutig benannt (siehe Modul-Verdikt-Vokabular).
3. **Veto sichtbar zuerst:** Greift ein Veto, steht es ganz oben in Kurzfassung **und** Fachreport, vor allem anderen.
4. **Kein Verdikt ohne Trace.**
5. **Keine Vermischung der Module** in einem einzelnen Report — Chaining trennt sauber.
6. Klartext in PLAIN, Fachsprache nur im Fachreport.
7. **Begriffe erklären, nicht voraussetzen.** Jeder Fachbegriff im Fachreport, der in §4c steht, wird im Block „Begriffe" einmal erklärt.
