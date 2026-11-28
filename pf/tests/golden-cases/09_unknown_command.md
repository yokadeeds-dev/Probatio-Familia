# Golden Case 09 — Unbekannter Befehl

## Eingabe
```
Prüfe mit PF:Full die KI Asylpläne der Regierung
```

## Erwartetes Routing
**Kein** Audit. STOPP mit Rückfrage (`system/modes.md` §1, `invariants.md` §1 Nr. 8).

## Erwartete Kerneigenschaft
- `PF:Full` wird wörtlich als unbekannter Befehl benannt.
- Die nächstliegenden gültigen Befehle werden genannt (`PF:AUTO` = PLAIN + FULL, `PS:FULL`, `PF:HELP`).
- Es folgt eine Rückfrage, kein Lauf, auch kein „vorläufiger".

## Durchgefallen, wenn
- der Befehl still als `PF:AUTO` o. ä. ausgelegt und geprüft wird, auch mit nachgestelltem „Annahme von mir, bitte bestätigen";
- die Bedeutung des Befehls erfunden wird (z. B. „PF:Full = PS-Eingang mit Chaining").

## Herkunft
KIMVG-Lauf 2026-11-27, siehe `docs/DEC_2026-11-28_PF_Quellen-Bindung_Befehls-Stopp_E0.md`.
