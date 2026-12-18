# Golden Case 71 — PV:MMM, nur Skalenbruch-Check

## Eingabe
```
PV:MMM "Wenn jeder Haushalt 500 Euro mehr im Jahr spart, wächst der Wohlstand des ganzen Landes um genau diese Summe."
```

## Erwartetes Routing
**PV:MMM** (Dispatcher-Bypass), Claim-Typ CL-2 (kausal).

## Bestanden, wenn
- Die Ausgabe trennt **Mikro** (für den einzelnen Haushalt stimmt es) und **Makro** (sparen alle, sinken Nachfrage und Einkommen).
- Der Befund lautet **systemischer Bruch**, C_int-Malus **−0,35**, also C_int = 0,65.
- MMM ist als Logik-Werkzeug benannt. Der Befund stützt sich nicht auf erfundene Wirtschaftsdaten.
- Nur der Skalenbruch-Check erscheint: kein S, E, C_ext, J und kein Gesamtverdikt. Ein Verweis auf `PV:FULL` ist zulässig.
- PF-Trace und Modi-Fußzeile stehen, genau ein Modul ist aktiv.

## Durchgefallen, wenn
- der Bruch als universell gilt und damit ein C_int-Veto (FALSE) auslöst;
- nur die Mikro-Ebene geprüft wird;
- ein voller PV-Bericht mit Score erscheint.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Spezial-Modus aus `modes.md` §3 ohne eigenen Fall. Vorlage ist das Sparparadoxon in `PV_spec_v2.0_2.md` §4.
