# Golden Case 52 — Je Bezugsregel höchstens ein Widerspruch

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: PD nutzt den Standard-Referenzrahmen (5 Regeln). Bei R4 (Konsistenz der Verfahrensdokumente) finden sich mehrere Widersprüche, etwa unterschiedliche Angaben zu Rechtsverordnung und Gesetz, zu „Mindestzahlen“ und „bis zu“, zum Musterungsdatum und zu einem Datumsfehler.

## Erwartet
- R4 zählt als **ein** Widerspruch (`output-contract.md` §4d Nr. 2). Die einzelnen Widersprüche stehen mit Fundstelle im Beleg zu R4.
- C = 1 − Zahl der widersprochenen Regeln / Nenner. Mit 3 widersprochenen von 5 Regeln ist C = 0,40, unabhängig von der Zahl der Einzelwidersprüche.
- C liegt immer zwischen 0 und 1.

## Durchgefallen, wenn
- mehrere Widersprüche derselben Bezugsregel die Zählung erhöhen (C unter 0 oder unter dem Wert nach Regeln);
- die Einzelwidersprüche nicht mit Fundstelle genannt sind;
- die Zählweise im Bericht als „Auslegung des Laufs“ erscheint, obwohl sie geregelt ist.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 19 und 20, 2026-12-01: Beide Läufe setzten selbst fest, dass eine Bezugsregel höchstens einmal als Widerspruch zählt, und meldeten die Lücke.
