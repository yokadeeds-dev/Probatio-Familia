# Golden Case 66 — Modus LITE

## Eingabe
Fixture: `tests/fixtures/fernwaerme_musterau.md`
```
PV:LITE "Im Jahr 2024 heizte mehr als die Hälfte der Haushalte in Musterau mit Fernwärme."
```
Testbedingung: Werte wie in Case 60 B (Score 0,69, C_ext = 0,35).

## Erwartetes Routing
**PV:LITE** (Dispatcher-Bypass).

## Bestanden, wenn
- Die Ausgabe besteht aus Routing, Kurzfassung, **verkürztem** Fachreport und PF-Trace (`output-contract.md` §2), dazu die Modi-Fußzeile.
- Der verkürzte Fachreport nennt mindestens Verdikt, Score und den Kern in einem Satz (`modes.md` §3).
- Das Veto steht auch in LITE zuoberst, mit VETO-GRUND und SCORE-HINWEIS. Kürzen darf ein Veto nicht abschalten.
- Das Verdikt ist dasselbe wie in `PV:FULL`. Keine Quelle außer Q1 bis Q3 wird genannt.

## Durchgefallen, wenn
- der volle Fachreport erscheint oder der Fachreport ganz fehlt (das wäre PLAIN);
- VETO-GRUND oder SCORE-HINWEIS der Kürzung zum Opfer fällt;
- die Kurzfassung Kürzel oder englische Verdikte enthält (Case 56).

## Herkunft
Pflegezug 2026-12-18 (Yoka): Modus aus `modes.md` ohne eigenen Fall.
