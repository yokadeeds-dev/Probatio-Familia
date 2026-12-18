# DEC-Entwurf 2026-12-18: Gemeinsamer Prüfzustand und Widersprüche zwischen Modulen

**Status:** ENTWURF, nicht in Kraft. Entscheidung offen (Yoka). An der Runtime ist nichts geändert.
**Anlass:** Architekturbericht, Punkt 6.

## Ausgangslage

Glieder einer Kette geben Ergebnisse nur über den Berichtstext weiter. Geregelt sind Einzelfälle: die Übernahme von S, E und C (`pf/system/chaining-rules.md` §1a Nr. 7), Belege aus früheren Gliedern (`pf/system/output-contract.md` §4b Nr. 3) und der Vorrang von Vetos (`chaining-rules.md` §1).

**Nicht geregelt** ist, was gilt, wenn ein späteres Glied einem früheren widerspricht. Beispiel: PS bewertet E4 (Datenlage) mit ✅. Danach stellt PV fest, dass die tragende Zahl falsch ist. Beide Aussagen stehen dann im selben Bericht, und niemand muss auf den Widerspruch hinweisen.

## Optionen

| | Inhalt | Vorteil | Nachteil |
|---|---|---|---|
| **A** | Alles bleibt, wie es ist | kein Aufwand | Widersprüche bleiben unbemerkt |
| **B** | Befundliste je Lauf und Pflicht, Widersprüche zu nennen. Verdikte bleiben | Widersprüche werden sichtbar, kein Verdikt ändert sich nachträglich | der Leser muss den Widerspruch selbst gewichten |
| **C** | Wie B, dazu wird das betroffene Glied neu bewertet | Bericht ist am Ende stimmig | Verdikte können sich ändern, Gefahr von Schleifen, mehr Laufzeit, alle Ketten-Fälle neu zu prüfen |

## Empfehlung: B

1. **Befundliste.** Jeder tragende Befund bekommt eine Zeile: Nummer, Glied, Gegenstand, Befund, Fundstelle. Die Liste wird nur ergänzt, nie überschrieben.
2. **Widerspruch benennen.** Betreffen zwei Befunde denselben Gegenstand und schließen sich aus, steht im Fachreport „WIDERSPRUCH ZWISCHEN GLIEDERN“ mit beiden Nummern. Betrifft er ein Veto oder eine kritische Ebene, steht er auch in der Kurzfassung.
3. **Wessen Befund führt.** Für den strittigen Gegenstand führt das zuständige Fachmodul: PV bei Tatsachen, PD beim Verfahren, PI bei Institutionen, PN bei der Rahmung, PP beim Argument, PS-U:JUSTICE beim J-Wert der Achse 10. PS führt bei seinen Ebenen E1 bis E8, soweit kein Fachmodul zuständig ist.
4. **Verdikte bleiben stehen.** Der Bericht nennt, welches Verdikt auf dem überholten Befund beruht und ob es ohne ihn anders lauten könnte.
5. Vetos bleiben absolut. Die Regel hebt keines auf und löst keines aus.

Zeigt die Praxis, dass der Hinweis nicht reicht, kann C später darauf aufbauen.

## Folgen bei Annahme

- Änderung an `chaining-rules.md` (neuer Abschnitt) und `output-contract.md` §5, neue Felder `befunde` und `widersprueche` im JSON-Schema.
- Zwei Golden Cases: PV widerlegt eine Zahl, auf die sich PS stützt, und zwei Befunde mit verschiedenem Gegenstand, die kein Widerspruch sind.
