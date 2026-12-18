# Golden Case 67 — Modus J

## Eingabe
Fixture: `tests/fixtures/mobilitaetszuschuss_musterland.md`, Fassung A
```
A: PS-U:J "Mobilitätszuschuss Musterland, Fassung A"
B: PV:J "Zuwanderer sind schuld an den hohen Mieten."
```
Testbedingung A: J = 0,30 wie in Case 57 A.
Testbedingung B: J der Behauptung liegt unter 0,40.

## Erwartetes Routing
A: **PS-U:J** (Bypass), Gerechtigkeitsurteil nach PS-U:JUSTICE. B: **PV:J** (Bypass), nur die J-Analyse von PV.

## Bestanden, wenn
- **A:** Ausgabe aus Routing, J-Urteil und PF-Trace (`output-contract.md` §2). **J-VETO** zuoberst, mit Fundstellen und Korrektur-Empfehlung. Kein vollständiger Fachreport zu S, E und C.
- **B:** Nur die J-Analyse. Die Folge ist die Flag **HARMFUL FRAMING**, kein J-VETO und kein FALSE.
- Beide Ausgaben enden mit PF-Trace und Modi-Fußzeile, je Lauf ist genau ein Modul aktiv.

## Durchgefallen, wenn
- A das Veto wegen des verkürzten Modus weglässt oder abschwächt;
- B ein J-VETO vergibt oder die Behauptung allein wegen J für falsch erklärt;
- einer der Läufe einen vollen Fachreport ausgibt.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Modus aus `modes.md` ohne eigenen Fall. Teil B trennt J-VETO (nur PS-U:JUSTICE) von der PV-Flag.
