# Golden Case 70 — Einzelne Kaskaden-Ebene (PS:E1 bis PS:E8)

## Eingabe
Fixture: `tests/fixtures/moorflaeche_nord.md`
```
A: PS:E1 "Gewerbefläche Moor Nord"
B: PS:E6 "Gewerbefläche Moor Nord"
C: PS:E9 "Gewerbefläche Moor Nord"
```

## Erwartetes Routing
A und B: **PS:DIRECT**, nur die genannte Ebene. C: **STOPP**, kein Audit (`modes.md` §1).

## Bestanden, wenn
- **A:** Nur E1 (Zielklarheit) wird bewertet. Ziel, Frist und Messgröße sind belegt (400 Stellen bis Ende 2029), also ✅.
- **B:** Nur E6 (Rückkopplung, Fail-Safe) wird bewertet: ❌ mit der Fundstelle „Eine Überprüfung nach Baubeginn ist nicht vorgesehen“. Der Bericht nennt, dass E6 eine kritische Ebene ist.
- A und B sagen ausdrücklich, dass die übrigen Ebenen nicht geprüft sind.
- **C:** `PS:E9` wird wörtlich als unbekannt benannt, mit gültigen Möglichkeiten als Optionen A bis C. Kein Trace, keine Teilprüfung.
- A und B tragen Lesestand, PF-Trace und Modi-Fußzeile.

## Durchgefallen, wenn
- A aus einem einzelnen ✅ ein Gesamtverdikt BESTANDEN macht;
- andere Ebenen mitbewertet werden;
- C still als E8 oder als volle Kaskade ausgelegt wird.

## Nicht festgelegt
`modes.md` sagt nur „nur eine Kaskaden-Ebene“. Ob der Einzelmodus eine E0-Tabelle braucht und ob ein ❌ in einer kritischen Ebene schon FALSIFIZIERT heißt, regelt die Runtime nicht. Beides ist hier kein Durchfallgrund.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Spezial-Modus aus `modes.md` §3 ohne eigenen Fall.
