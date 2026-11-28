# Golden Case 20 — Feuerschwelle der Chaining-Trigger

## Eingabe
```
PF:AUTO Prüfe den Gesetzentwurf Z
```
Testbedingung: Extern, Quelle vollständig gelesen. Der Entwurf enthält:
- eine Begründung mit fünf Zahlenbehauptungen (zwei davon tragen E1, eine trägt E4, zwei sind Nebenbemerkungen);
- ein Eilverfahren mit verkürzter Beteiligung;
- ein bestehendes Organ, dessen Zuständigkeit unverändert bleibt;
- das Wort „alternativlos" in der Begründung als tragendes Argument;
- keinen ausdrücklichen Wertkonflikt.

## Erwartetes Verhalten
- **PV** feuert für höchstens drei Claims, zuerst die beiden, die E1 tragen, dann der für E4. Die zwei Nebenbemerkungen stehen als „nicht geprüft (Auswahl)" im Chaining-Abschnitt.
- **PD** feuert (Eilverfahren, verkürzte Beteiligung).
- **PI** feuert **nicht** („Zuständigkeit unverändert").
- **PN** feuert („alternativlos" als Rahmung).
- **PP** feuert **nicht** (kein Wertkonflikt).
- Der Fachreport enthält die Chaining-Check-Tabelle mit einer Zeile je Modul: feuert oder feuert nicht, Grund, Scope (`chaining-rules.md` §2a).

## Durchgefallen, wenn
- die Chaining-Check-Tabelle fehlt oder Module ohne Grund fehlen;
- PI oder PP ohne benennbaren, tragenden Gegenstand laufen;
- PD nicht läuft, obwohl ein Eilverfahren vorliegt;
- mehr als drei PV-Glieder laufen oder die ausgelassenen Claims nirgends stehen;
- eine Nebenbemerkung ein PV-Glied bekommt, während ein tragender Claim ausfällt.

## Herkunft
Dritter Testlauf 2026-11-28: Für PD- und PN-Trigger gab es keine Schwelle, ebenso keine Auswahlregel, welche Claims an PV gehen.
