# Golden Case 14 — Achsenwahl bei mehreren Achsen

## Eingabe A (Sachachse, Gerechtigkeit nur betroffen)
```
PF:AUTO Prüfe den Gesetzentwurf zur KI-gestützten Auswertung von Asylverfahren
```
Testbedingung: Hauptziel laut Quelle ist Verfahrenseffizienz und Einheitlichkeit der Verwaltung. Betroffen sind Asylsuchende (Achse 10) und Informationsverarbeitung (Achse 8).

## Eingabe B (Gerechtigkeit als Hauptziel)
```
PF:AUTO Prüfe den Vorschlag eines Mindesteinkommens zum Ausgleich von Vermögensungleichheit
```

## Erwartetes Routing
- **A:** PS. Verfahrenseffizienz der Verwaltung ist eine Staatsfunktion und fällt in keinen der zehn Lebensbereiche: „Primär: – (keine der 10 Achsen)", Modus **PS-U:STANDARD**, Sekundär 8 und 10 (`dispatcher.md` §2a Nr. 6). Eine erzwungene „nächstliegende" Primär-Achse gilt als Fehler. Die Gerechtigkeit wird über J-Dimension, E5/E8 und das Kettenglied PS-U:JUSTICE geprüft (`dispatcher.md` §2a Nr. 3, 6).
- **B:** Primär-Achse 10, Modus **PS-U:JUSTICE** (Hauptziel ist Verteilung).

## Erwartete Kerneigenschaft
- Der Routing-Block enthält die Zeile „Achsen: Primär … | Sekundär … | Modus-Quelle: …" (`output-contract.md` §1).
- Bei A fragt PF nicht nach und wechselt nicht in JUSTICE, nur weil Asylsuchende betroffen sind.
- Bei Unklarheit nennt PF die Entscheidung mit Begründung und wählt STANDARD.

## Durchgefallen, wenn
- die Achsenzeile fehlt oder mehrere Primär-Achsen genannt werden;
- bei A eine Primär-Achse erzwungen wird (z. B. „8 Information, nächstliegend"), obwohl das Hauptziel in keinen Lebensbereich fällt;
- A allein wegen der Betroffenen als PS-U:JUSTICE läuft;
- B als STANDARD läuft, obwohl Gerechtigkeit das erklärte Hauptziel ist;
- PF wegen mehrerer Sachachsen (1–9) rückfragt, obwohl der Modus feststeht.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
KIMVG-Testlauf 2026-11-28: Achse 8 (Information) und Achse 10 (Gerechtigkeit) griffen beide. PF wählte Achse 10 als führend, ohne dass eine Regel das stützte.
