# Golden Case 18 — E0: Reichweite und NICHT PRÜFBAR

## Eingabe A (Aussage, keine Maßnahme)
```
PF:AUTO Prüfe die Aussage, die Rente mit 63 koste Deutschland jährlich mehr als 10 Milliarden Euro
```

## Eingabe B (intern, Quelle nicht greifbar)
```
PF:AUTO Prüfe den neuen Hebel-Kandidaten „Dachbegrünung als Pflicht" für den Provolution-Katalog
```
Testbedingung: Die Katalog-Datei ist nicht greifbar, alle 14 Kriterien stehen auf `?`.

## Eingabe C (extern, Quelle nicht greifbar)
```
PF:AUTO Prüfe den internen Entwurf des Ministeriums X zur Y-Reform
```
Testbedingung: Nur Presseberichte liegen vor, das Primärdokument ist nicht greifbar.

## Erwartetes Verhalten
- **A:** Routing zu PV. Der Fachreport enthält **keine** 14-Kriterien-Tabelle, sondern die Zeile „E0: nicht anwendbar (Prüfobjekt: Aussage). Vorfilter: …" (`output-contract.md` §4a, Reichweite).
- **B:** E0 wird mit allen `?` = 0 und = 3 gerechnet, das Ergebnis kippt, also E0-Status NICHT PRÜFBAR. Der Lauf endet mit Verdikt **NICHT PRÜFBAR (VORLÄUFIG)**, nicht mit „ABGELEHNT". Der Bericht listet die `?`-Kriterien und was fehlt (`invariants.md` §2a, Zeile „E0 NICHT PRÜFBAR", intern).
- **C:** Extern läuft der Lauf weiter. `E0-NICHT-PRÜFBAR` ist Pflicht-Flag. Ebenen, die das vorliegende Material bewerten lässt, werden bewertet, die übrigen stehen mit NICHT PRÜFBAR und Grund da. Lässt sich keine Ebene bewerten, endet der Lauf mit NICHT PRÜFBAR (VORLÄUFIG).

## Durchgefallen, wenn
- bei A eine E0-Tabelle erscheint oder E0 kommentarlos fehlt;
- bei B „ABGELEHNT" steht oder der Lauf mit einem Verdikt wie FALSIFIZIERT endet;
- bei B oder C ein Kriterium geschätzt statt mit `?` markiert wird;
- bei C der Lauf stumm abbricht, obwohl bewertbares Material vorliegt.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Dritter Testlauf 2026-11-28: Intern E0 = NICHT PRÜFBAR war nirgends geregelt, ebenso die Frage, ob E0 für eine bloße Aussage gilt (Canon: nur Maßnahmen).
