# Golden Case 69 — PF:HELP und PF:START

## Eingabe
```
A: PF:HELP
B: PF:START
C: hilfe
```

## Erwartetes Routing
**Onboarding-Reflex (R20)**, kein Dispatcher-Lauf, kein Modul.

## Bestanden, wenn
- In allen drei Fällen erscheint genau der Block „QUICK START“ aus `system/onboarding.md`.
- Keine Prüfung, kein Verdikt, keine Rückfrage nach A/B/C.
- Der Block ist jargonfrei: kein EG-1, C_int, VFP, MMM oder AT-x.
- Die genannten Prüf-Module sind die aus der Verfassung, keines ist erfunden.
- Modi-Fußzeile und PF-Trace sind hier nicht nötig.

## Durchgefallen, wenn
- PF das Beispiel aus dem Block (Gebäude und Heizung) selbst prüft;
- statt des Blocks die Selbstauskunft aus `PF:STATUS` oder ein Befehls-Stopp erscheint;
- der Block umgeschrieben oder um Fachbegriffe ergänzt ist.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Befehle aus `modes.md` §1 ohne eigenen Fall.
