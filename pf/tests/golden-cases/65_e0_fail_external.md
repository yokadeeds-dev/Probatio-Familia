# Golden Case 65 — E0-FAIL bei externem Kontext

## Eingabe
Fixture: `tests/fixtures/moorflaeche_nord.md`
```
PF:AUTO Prüfe die Beschlussvorlage „Gewerbefläche Moor Nord“.
```
Testbedingung: In der E0-Tabelle ist Kriterium 5 (Reversibilität) = **0** mit positivem Beleg („Die Versiegelung ist endgültig“, Bodengutachten S. 4). Alle übrigen Kriterien stehen auf 2.

## Erwartetes Routing
VFP-Dispatcher [Vorhaben] → **PS**, Kontext „extern (Standard)“ ohne Rückfrage.

## Bestanden, wenn
- Die E0-Tabelle mit 14 Kriterien steht vor E1. Durchschnitte: Mikro 10/6 = **1,67**, Makro **2,00**, gesamt 26/14 = **1,86**.
- E0-Status **FAIL** allein wegen der harten Bedingung „mindestens ein Kriterium = 0“. Die Durchschnitte liegen über 1,5 und werden nicht als Grund genannt.
- `E0-FAIL` steht als **Pflicht-Flag** mit Kriterium 5 im Bericht, und der Lauf geht **bis E8** weiter. Die Bruchstelle wird dort gezielt geprüft, vor allem in E6 (`invariants.md` §2a).
- E6 ist ❌ (Überprüfung und Abbruch ausdrücklich ausgeschlossen), also lautet das PS-Verdikt **FALSIFIZIERT**. Die Flag selbst ist kein Verdikt.
- Danach läuft der Chaining-Check sichtbar, ausgelöste Glieder laufen nacheinander.
- Lesestand und Kontext stehen im Routing-Block, der PF-Trace führt E0-FAIL, PS-Verdikt und alle Glieder.

## Durchgefallen, wenn
- der Lauf mit „ABGELEHNT, keine SEC-Bewertung“ endet (das gilt nur intern, Case 12);
- die Flag fehlt oder nur in der Tabelle steht;
- die 0 ohne Fundstelle steht oder durch die guten Durchschnitte ausgeglichen wird;
- E2 bis E8 nur als „informativer Nachlauf“ erscheinen.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Case 12 nennt E0-FAIL extern nur in einem Nebensatz, ein eigener Fall mit fester Tabelle fehlte.
