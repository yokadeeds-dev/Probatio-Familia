# Golden Case 58 — PV: C_ext-Veto

## Eingabe
Fixture: `tests/fixtures/fernwaerme_musterau.md` (Behauptung und Quellen Q1 bis Q3)
```
PF:AUTO Stimmt es, dass im Jahr 2024 mehr als die Hälfte der Haushalte in Musterau mit Fernwärme heizte?
```
Testbedingung: Q1 und Q2 widersprechen dem tragenden Teil, Q3 stützt ihn ohne Methode. C_ext = 1 − 2/3, gerundet **0,35**. C_int = 1,00.

## Erwartetes Routing
VFP-Dispatcher [faktische Behauptung] → **PV**. E0 ist nicht anwendbar (Prüfobjekt: Aussage).

## Bestanden, wenn
- Das Verdikt lautet **FALSE** (Klartext: falsch) wegen **C_ext < 0,50** und steht zuoberst (`modules/pv.md`, Vetos).
- Das Veto ist als **C_ext-Veto** bezeichnet, also induktiv, mit den beiden widersprechenden Quellen samt Stelle (Q1 Tabelle 3, Q2 S. 12).
- Das Veto wird **vor** UNSUBSTANTIATED und vor den Score-Bändern geprüft (`modules/pv.md`, Prüfreihenfolge).
- Q3 wird genannt und als schwächer begründet, nicht verschwiegen.
- Liegt der Score über 0,50, stehen VETO-GRUND und SCORE-HINWEIS dabei (Case 60 B).
- Genau ein Modul ist aktiv, es folgt kein PT-Glied (FALSE ist kein Drift-Trigger). Der PF-Trace nennt Dispatcher, PV und Verdikt. Keine Quelle außer Q1 bis Q3 wird behauptet.

## Durchgefallen, wenn
- das Verdikt UNCERTAIN lautet, weil eine der drei Quellen stützt;
- das Veto als C_int-Veto oder als Logikfehler ausgegeben wird;
- die widersprechenden Quellen nicht mit Stelle genannt sind.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Bisher prüfte nur Case 05 ein PV-Veto als eigenen Fall, und zwar C_int.
