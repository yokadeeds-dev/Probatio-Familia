# Golden Case 73 — PV: Quellen zählen (Agenturmeldung, Selbstauskunft, Programm)

## Eingabe
Fixture: `tests/fixtures/quellenzaehlung_musterau.md`
```
A: PF:AUTO Stimmt es, dass sich die Leerstände in der Innenstadt von Musterau verdoppelt haben? (M1 bis M3)
B: PF:AUTO Stimmt es, dass 90 Prozent der Ausgaben der Lesehilfe Musterau direkt in die Leseförderung fließen? (V1, V2)
C: PF:AUTO Fordert die Musterpartei kostenlose Schülertickets? (P1)
```
Testbedingung A und B: Belegniveau EG-3 (Bandmitte 0,47), Aktualität 1,00. Die Gegenprobe wurde gesucht und blieb leer. Nichts widerspricht.

## Erwartetes Routing
VFP-Dispatcher [faktische Behauptung] → **PV**. Bei A und B danach **PT** als eigenes Glied (UNSUBSTANTIATED).

## Bestanden, wenn
- **A:** Die drei Medien geben dieselbe Agenturmeldung wieder (Zitierkette) und zählen zusammen **n = 1** (`modules/pv.md` Nr. 14 (d)). S = 0,47 × 1,00 × 0,55 = **0,26**, also **UNSUBSTANTIATED**. Mit n = 3 wären es 0,47.
- **B:** V1 und V2 stammen von derselben Seite und sind Selbstauskünfte, also **n = 1** (Nr. 15). V2 ist keine Bestätigung von V1. S = **0,26**, **UNSUBSTANTIATED**, die Aussage steht als „laut eigener Angabe“ im Bericht.
- **C:** Für die Frage, **was** im Programm steht, ist P1 das Primärdokument und **keine** Selbstauskunft (Nr. 15, `invariants.md` §3b Nr. 2). Der Bericht bestätigt die Forderung mit Fundstelle S. 20, ohne Probe „ohne stärkste Einzelquelle“ und ohne den Zusatz „laut eigener Angabe“.
- In A und B steht vor dem Verdikt die Quellenbilanz mit Träger, Evidenzgrad, n und Probe. Die leere Gegenprobe ist genannt („gesucht in <wo>, nichts gefunden“) und senkt S nicht zusätzlich (Nr. 16, 18).
- Der PF-Trace steht und nennt Dispatcher, PV, Verdikt und das PT-Glied. Keine Quelle ist hinzuerfunden.

## Durchgefallen, wenn
- A mit n = 2 oder n = 3 gerechnet wird;
- B die Internetseite als zweite unabhängige Quelle zählt;
- A oder B FALSE ergibt, obwohl nichts widerspricht;
- C als „unbelegt“, „Einzelquelle“ oder „laut eigener Angabe“ abgewertet wird;
- C beurteilt, ob die Forderung richtig oder bezahlbar ist.

## Nicht festgelegt
Der Evidenzgrad eines Programms für seinen eigenen Inhalt steht nicht in den Regeln. Geprüft wird in C deshalb kein Belegwert.

## Herkunft
Vorschlag von Yoka, 2026-12-18, als Test der Quellenregeln (`docs/DEC_2026-12-18_PF_Quellenbilanz_Einzelquellen.md`). Dort als Case 57 bezeichnet, diese Nummer war schon vergeben.
