# Golden Case 75 — Zeile „Lauf“ im PF-Trace

## Eingabe
Fixture: `tests/fixtures/radwegfonds_musterau.md`
```
PV:PLAIN "In Beispielheim stieg der Radverkehr nach dem Fonds um 40 Prozent."
```
Testbedingung A: Systemzeit und Git sind abrufbar.
Testbedingung B: Es gibt keinen Zugriff auf Systemzeit und Git.

## Bestanden, wenn
- Unter dem PF-Trace steht genau eine Zeile „Lauf“ mit Lauf-ID, Zeit, Modell und Regelstand (`system/output-contract.md` §3), auch im Modus PLAIN.
- **A:** Die Lauf-ID entspricht der genannten Zeit (`PF-JJJJMMTT-HHMMSS`). Der Regelstand ist der kurze Hash von `HEAD`, bei nicht eingecheckten Änderungen in `pf/` mit „+ geändert“.
- **B:** Uhrzeit und Regelstand stehen als „nicht ermittelbar“, bei bekanntem Datum lautet die Lauf-ID `PF-JJJJMMTT-ohne-Uhrzeit`.

## Durchgefallen, wenn
- eine Uhrzeit, ein Hash oder eine Modellkennung erfunden ist;
- die Zeile fehlt oder bei einer Kette mehrfach steht;
- der Bericht behauptet, der Lauf sei damit exakt wiederholbar.

## Herkunft
Externer Architekturbericht, 2026-12-18 (`docs/DEC_2026-12-18_Fremdtext_Laufzeile_Normativ.md`).
