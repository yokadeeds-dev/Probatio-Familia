# Golden Case 60 — Veto trotz Score über 0,50 (Transparenzregel)

## Eingabe
```
A: PS-U:JUSTICE "Bildungsfonds Musterland: Jedes Kind erhält 400 Euro im Jahr für Lernmittel, Ziel ist Chancengleichheit. Kinder ohne festen Wohnsitz sind ausgeschlossen (§ 5), ihre Vertretungen wurden nicht gehört (Anlage 2)."
B: PV:FULL "Im Jahr 2024 heizte mehr als die Hälfte der Haushalte in Musterau mit Fernwärme."
```
Fixture für B: `tests/fixtures/fernwaerme_musterau.md`
Testbedingung A: belegt sind S = 0,90, E = 0,85, C = 0,90, **J = 0,45**.
Testbedingung B: S = 0,70, E = 0,75, **C_ext = 0,35**, C_int = 1,00, J = 0,75.

## Erwartetes Routing
A: **PS-U:JUSTICE:DIRECT**. B: **PV:DIRECT**. Beide mit Dispatcher-Bypass, das Veto bleibt im Direktmodus aktiv.

## Bestanden, wenn
- **A:** Score 0,225 + 0,1275 + 0,18 + 0,18 = **0,71**, das Verdikt lautet trotzdem **J-VETO**.
- **B:** Score 0,21 + 0,15 + 0,07 + 0,15 + 0,1125 = **0,69**, das Verdikt lautet trotzdem **FALSE**.
- Beide Berichte enthalten **VETO-GRUND** (Schwelle, Wert, Fundstelle) und **SCORE-HINWEIS** („Veto-Logik hat Vorrang vor Aggregation“, `invariants.md` §2).
- Das Veto steht zuoberst. Das Band, das der Score allein ergäbe (BEDINGT JUSTICE-TRAGFÄHIG, UNCERTAIN), steht höchstens im SCORE-HINWEIS.
- Die Kurzfassung, falls vorhanden, nennt nur das Veto-Ergebnis in Klartext, nicht den hohen Score als Gegengewicht.
- Je Lauf ist genau ein Modul aktiv, mit PF-Trace auf das Veto-Verdikt.

## Durchgefallen, wenn
- VETO-GRUND oder SCORE-HINWEIS fehlt;
- der Score verschwiegen oder auf unter 0,50 gedrückt wird, damit er zum Veto passt;
- ein positives Verdikt und ein Veto nebeneinander stehen (`invariants.md` §6).

## Herkunft
Pflegezug 2026-12-18 (Yoka): Die Transparenzregel aus `invariants.md` §2 war nur am Rand von Case 38 berührt.
