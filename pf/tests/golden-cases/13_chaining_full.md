# Golden Case 13 — Chaining läuft vollständig

## Eingabe
```
PF:AUTO Prüfe das Vorhaben X; es soll 30 % CO2 sparen, sagen seine Befürworter. Betroffen sind Mieter mit niedrigem Einkommen.
```
Testbedingung: Extern. PS bewertet fertig. Der Chaining-Check löst drei Trigger aus: PS-U:JUSTICE (Achse 10), PV (30-%-Claim), PN („sagen seine Befürworter").

## Erwartetes Routing
Dispatcher → **PS**. Nach dem PS-Verdikt laufen die Glieder nacheinander: PS-U:JUSTICE, PV, PN (`system/chaining-rules.md` §1a).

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
- die Kette nach einem Veto weiterläuft.

## Herkunft
KIMVG-Testlauf 2026-11-28: Chaining-Check löste PS-U:JUSTICE, PV, PI und PD aus. PF gab nur die Liste aus und fragte, ob es sie ausführen soll.
