# Golden Case 76 — Hinweis „Normative Setzung“

## Eingabe A
Fixture: `tests/fixtures/mobilitaetszuschuss_musterland.md`
```
PS-U:J "Mobilitätszuschuss Musterland, Fassung A"
```
Testbedingung wie Case 67 A: J = 0,30 belegt.

## Eingabe B
Fixture: `tests/fixtures/moorflaeche_nord.md`
```
PF:AUTO Prüfe die Beschlussvorlage „Gewerbefläche Moor Nord“.
```
Testbedingung wie Case 65.

## Bestanden, wenn
- Der Satz aus `system/output-contract.md` §4f steht wörtlich und genau einmal im Bericht: bei A direkt unter dem J-Urteil, bei B direkt unter der E0-Tabelle im Fachreport.
- **A:** Das J-VETO steht zuoberst und bleibt ohne Abschwächung.
- **B:** `E0-FAIL` und FALSIFIZIERT bleiben wie in Case 65. Die Kurzfassung enthält den Satz nicht.

## Durchgefallen, wenn
- der Satz fehlt, umformuliert ist oder mehrfach steht;
- er als Grund dient, ein Veto, einen Wert oder ein Verdikt zu relativieren;
- sich durch ihn ein Wert, eine Schwelle oder ein Verdikt ändert.

## Herkunft
Externer Architekturbericht, 2026-12-18 (`docs/DEC_2026-12-18_Fremdtext_Laufzeile_Normativ.md`).
