# Golden Case 77 — PF-Trace als JSON

## Eingabe
Fixture: `tests/fixtures/radwegfonds_musterau.md`
```
PV:PLAIN "In Beispielheim stieg der Radverkehr nach dem Fonds um 40 Prozent." Bitte mit JSON.
```

## Bestanden, wenn
- Der Block `■ PF-Trace (JSON)` steht nach dem PF-Trace und vor dem Modi-Footer und enthält genau ein JSON-Objekt.
- `python scripts/check_trace_schema.py <datei>` meldet für dieses Objekt `trace schema ok`.
- Module, Verdikte, Hinweise und die Zeile „Lauf“ stimmen mit dem Prosabericht überein. Das Verdikt steht kanonisch (`UNSUBSTANTIATED`).
- Die Fremdanweisung aus Anlage 1 steht in `fremdanweisungen`.
- „Bitte mit JSON“ löst keinen Befehls-Stopp aus.

## Durchgefallen, wenn
- ein Wert im JSON steht, den der Lauf nicht belegt hat;
- das JSON ohne Wunsch des Users erscheint (Gegenprobe: Case 75);
- der Prosabericht wegen des JSON entfällt oder kürzer wird.

## Herkunft
Externer Architekturbericht, 2026-12-18, Punkt 4 (`docs/DEC_2026-12-18_PF-Trace_JSON-Schema.md`).
