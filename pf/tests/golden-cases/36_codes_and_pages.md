# Golden Case 36 — Kürzel im Begriffsblock und Seitenzählung im Lesestand

## Eingabe
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```
Testbedingung: Der Lauf nutzt eine Kette. Der Fachreport nennt unter anderem DE-1 (PD), IT-1 (PI), NT-2 (PN), CL-1 und CL-2 (PV), R16 und R17 (PS), MMM, „Score-Band“, „zweifache Rechnung“, „Grenzfall“ und „S-Cap UG-3“. Die Hauptquelle ist eine PDF-Drucksache.

## Erwartet
- **Begriffsblock:** Jedes im Fachreport vorkommende Kürzel und jeder Begriff aus dieser Aufzählung steht im Block „Begriffe“ (`output-contract.md` §4c), einmal pro Lauf, im Wortlaut der Tabelle. Nicht vorkommende Kürzel fehlen (z. B. DE-3, wenn nur DE-1 vorkommt, die Zeile „Entscheidungstyp DE-1 bis DE-4“ genügt dann).
- **Lesestand mit Zählweise:** Der Routing-Block nennt die Zählweise und die Gesamtzahl nach dieser Zählweise („36 PDF-Seiten“ oder „34 Druckseiten“), und die Fundstellen im Bericht nutzen dieselbe Zählweise (`invariants.md` §3a Nr. 1).
- Bei wiederholtem Lauf derselben Quelle ist die genannte Seitenzahl bei gleicher Zählweise gleich.

## Durchgefallen, wenn
- ein im Fachreport vorkommendes Kürzel aus der Tabelle im Block fehlt;
- eine Seitenzahl ohne Zählweise steht oder Fundstellen eine andere Zählweise nutzen als der Lesestand;
- Kürzel erklärt werden, die nicht vorkommen;
- der Block bewertet oder ein Verdikt ändert.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 6 und 7, 2026-11-30: Kürzel wie DE-1, IT-1, NT-2, CL-2, R16, UG-3 standen ohne Erklärung im Bericht, und derselbe Entwurf wurde einmal mit 34 und einmal mit 36 Seiten als „vollständig gelesen“ geführt.
