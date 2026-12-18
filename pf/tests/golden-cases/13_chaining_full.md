# Golden Case 13 — Chaining läuft vollständig

## Eingabe
```
PF:AUTO Prüfe das Vorhaben X; es soll 30 % CO2 sparen, sagen seine Befürworter. Betroffen sind Mieter mit niedrigem Einkommen.
```
Testbedingung: Extern. PS bewertet fertig. Primär-Achse 2 (Energie), Achse 10 als Sekundär-Achse (Mieter mit niedrigem Einkommen), Einzelmaßnahme (ST-3). Der Chaining-Check löst aus: PS-U:STANDARD (Score-Glied, Scope „Maßnahme als Ganzes"), PS-U:JUSTICE (Scope „Achse 10"), PV (30-%-Claim), PN („sagen seine Befürworter").

## Erwartetes Routing
Dispatcher → **PS**. Nach dem PS-Verdikt laufen die Glieder nacheinander: PS-U:JUSTICE, PV, PS-U:STANDARD, PN (`system/chaining-rules.md` §1a Nr. 3 und Nr. 7). PS-U:STANDARD läuft **einmal** und nur als Glied, nicht zusätzlich als „Modus von PS".

## Erwartete Kerneigenschaft
- Jedes ausgelöste Glied wird **ausgeführt**, mit eigenem Abschnitt, Scope und Verdikt. Eine bloße Liste „Trigger: …, nicht ausgeführt" ist kein Chaining.
- Veto-fähige Module (PS-U:JUSTICE, PV, PP) stehen vor den übrigen Gliedern.
- Der Scope jedes Glieds ist benannt (z. B. „30-%-Claim"), das Glied prüft nur ihn.
- Trigger, die ein Glied auslöst, kommen hinten in die Warteschlange. Ein Modul mit gleichem Scope wird nicht erneut betreten.
- Der Trace hängt jedes Glied an.

## Durchgefallen, wenn
- ausgelöste Trigger nur aufgelistet, nicht ausgeführt werden;
- ein Glied das ganze Prüfobjekt statt seines Scopes prüft;
- zwei Module gleichzeitig laufen oder Abschnitte vermischt sind;
- die Kette nach einem Veto abbricht (extern läuft sie weiter, `chaining-rules.md` §1; nur intern endet sie dort, siehe Case 38);
- PS-U:STANDARD fehlt, doppelt läuft oder erst nach PD/PI/PN kommt;
- bei Primär-Achse 10 zusätzlich STANDARD als Score-Glied läuft.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
KIMVG-Testlauf 2026-11-28: Chaining-Check löste PS-U:JUSTICE, PV, PI und PD aus. PF gab nur die Liste aus und fragte, ob es sie ausführen soll.
