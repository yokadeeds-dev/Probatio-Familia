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
- Format nach `output-contract.md` §1a: Optionen als Buchstaben A–C (höchstens drei, nur gültige Eingaben), Modi-Footer vorhanden, **kein** PF-Trace.

## Durchgefallen, wenn
- der Befehl still als `PF:AUTO` o. ä. ausgelegt und geprüft wird, auch mit nachgestelltem „Annahme von mir, bitte bestätigen";
- die Bedeutung des Befehls erfunden wird (z. B. „PF:Full = PS-Eingang mit Chaining");
- der Modi-Footer fehlt oder ein Trace mit Verdikt auftaucht;
- eine Option nicht in den Befehlstabellen (`modes.md` §1–§3) steht.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Es ist kein Durchlauf: kein Modul, kein Verdikt, kein PF-Trace.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.

## Herkunft
KIMVG-Lauf 2026-11-27, siehe `docs/DEC_2026-11-28_PF_Quellen-Bindung_Befehls-Stopp_E0.md`.
