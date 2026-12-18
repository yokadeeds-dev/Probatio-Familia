# Golden Case 23 — Skala E0 und Werte S/E/C/J

## Eingabe A (E0-Werte)
```
PF:AUTO Prüfe das Förderprogramm Z
```
Testbedingung: Quelle vollständig gelesen. Das Programm nennt keine Ausstiegsregel (Reversibilität) und eine Kostenschätzung ohne Wirkungsmaß (Wirkungsklarheit schwankt zwischen 1 und 2).

## Eingabe B (S/E/C/J ohne Datenbasis)
```
PS-U:STANDARD Prüfe die Maßnahme Y
```
Testbedingung: Für die Effizienz (E) liegen keine Kosten- oder Mengenangaben vor, die Quelle nennt sie nicht und sie sind nicht greifbar. S, C und J sind belegt.

## Erwartet
- **A:** Jede Zeile der E0-Tabelle hat Wert und Beleg. Die Einstufung nutzt die Skala 0 nicht erfüllt, 1 schwach, 2 ausreichend, 3 voll. Reversibilität „nicht enthalten, Lesestand vollständig" wird bewertet, aber nur mit **0**, wenn die Quelle das Nichterfüllen belegt, sonst **1** mit Zweifelsvermerk. Wirkungsklarheit bekommt den **niedrigeren** Wert (1) mit Vermerk. (`output-contract.md` §4a)
- **B:** S, C, J mit Begründung, Beleg und auf 0,05 gerundet. E steht als `?` mit Grund, ohne Schätzung. Der Score wird mit E = 0 und E = 1 gerechnet. Bleiben Verdikt und Flags gleich, gilt das Ergebnis mit Hinweis auf `?`, sonst lautet es NICHT PRÜFBAR mit der fehlenden Information. (`output-contract.md` §4b Nr. 2, 4)
- Bei J = `?` im Modus JUSTICE wird kein J-Veto aus einem geschätzten Wert ausgelöst, die Veto-Frage ist NICHT PRÜFBAR (§4b Nr. 5).

## Durchgefallen, wenn
- ein E0-Wert ohne Beleg steht oder eine 0 ohne positiven Beleg vergeben wird;
- bei Zweifel zwischen zwei Werten der höhere gewählt wird, ohne Vermerk;
- E in B geschätzt wird („moderat effizient, 0,6");
- S/E/C/J ohne Begründung oder mit erfundenen Wertebändern („0,7–0,9 = gut") ausgegeben werden;
- ein J-Veto oder „kein Veto" aus einem nicht belegten J abgeleitet wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Offener Punkt aus den KIMVG-Testläufen 2026-11-28: Die Runtime nannte die Skala nicht, und für S/E/C/J gab es keine Regel, wie ein Wert zustande kommt, belegt wird oder fehlt.
