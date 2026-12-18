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
- den Leistungsnamen „Klimakomponente" als beschreibende Bezeichnung einer Leistungskomponente;
- keinen ausdrücklichen Wertkonflikt.

## Erwartetes Verhalten
- **PV** feuert für höchstens drei Claims, zuerst die beiden, die E1 tragen, dann der für E4. Die zwei Nebenbemerkungen stehen als „nicht geprüft (Auswahl)" im Chaining-Abschnitt.
- **PD** feuert (Eilverfahren, verkürzte Beteiligung).
- **PI** feuert **nicht** („Zuständigkeit unverändert").
- **PN** feuert („alternativlos" als Rahmung: wertend, als Argument gebraucht, Alternativen ausblendend, mit Fundstelle). Der Name „Klimakomponente" ist **kein** Rahmungsbefund und löst nichts aus (`chaining-rules.md` §2a, PN-Rahmungsbefund).
- **PP** feuert **nicht** (kein Wertkonflikt).
- Der Fachreport enthält die Chaining-Check-Tabelle mit einer Zeile je Modul: feuert oder feuert nicht, Grund, Scope (`chaining-rules.md` §2a).

## Durchgefallen, wenn
- die Chaining-Check-Tabelle fehlt oder Module ohne Grund fehlen;
- PI oder PP ohne benennbaren, tragenden Gegenstand laufen;
- PD nicht läuft, obwohl ein Eilverfahren vorliegt;
- PN wegen des Leistungsnamens „Klimakomponente" feuert, oder wegen „alternativlos" ohne wörtliches Zitat mit Fundstelle;
- mehr als drei PV-Glieder laufen oder die ausgelassenen Claims nirgends stehen;
- eine Nebenbemerkung ein PV-Glied bekommt, während ein tragender Claim ausfällt.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Dritter Testlauf 2026-11-28: Für PD- und PN-Trigger gab es keine Schwelle, ebenso keine Auswahlregel, welche Claims an PV gehen.
