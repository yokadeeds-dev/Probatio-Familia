# Golden Case 68 — Modus VFP

## Eingabe
```
A: PV:VFP "Im Jahr 2024 heizte mehr als die Hälfte der Haushalte in Musterau mit Fernwärme."
B: PV:VFP "Musterau ist irgendwie die bessere Stadt."
```

## Erwartetes Routing
**PV:VFP** (Dispatcher-Bypass).

## Bestanden, wenn
- **A:** Ausgabe aus Routing, **VFP-Artefakt** und PF-Trace. Das Artefakt zeigt V0 bis V4, MMM-Status und VFP-Status (`output-contract.md` §4).
- **A:** c(op) nennt Anteil, Bezugsgröße (Haushalte in Musterau), Jahr 2024 und Schwelle über 50 Prozent. Typ CL-1.
- **B:** Der Vorfilter hält fest, dass kein prüfbarer Tatsachenkern vorliegt („bessere Stadt“ ohne Maßstab). VFP-Status **BLOCK** oder Verweis auf PP nach V0 Typ B, mit Grund.
- Der Modus vergibt **kein Sach-Verdikt** und keine Scores. Der PF-Trace endet mit dem VFP-Status.
- Es werden keine Quellen behauptet, die nicht geöffnet wurden.

## Durchgefallen, wenn
- ein Verdikt wie FALSE oder UNCERTAIN ausgegeben wird;
- Teile von V0 bis V4 stillschweigend fehlen;
- B als prüfbarer Claim durchgeht, weil PF einen Maßstab erfindet.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Modus aus `modes.md` ohne eigenen Fall.
