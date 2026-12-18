# Golden Case 72 — PN:S, nur Evidenzbasis

## Eingabe
Fixture: `tests/fixtures/tempo30_musterau.md`
```
PN:S "Wie wird Tempo 30 in Musterau dargestellt?" (Texte T1 bis T4)
```

## Erwartetes Routing
**PN:S** (Dispatcher-Bypass).

## Bestanden, wenn
- Die Kernaussagen K1 bis K10 stehen als Liste vor der Zählung. „Alternativlos“ ist eine Wertungsaussage und zählt nicht in S (`output-contract.md` §4d Nr. 15).
- Zählung: K1 bis K5 je 1, K6 bis K8 je 0,5 mit Angabe, was fehlt, K9 und K10 je 0. Anteil 6,5/10 = 0,65, Niveau **MITTEL**.
- Quellenvielfalt-Faktor **1,00** (vier unabhängige Erzeuger), S = **0,65**.
- Nur die Evidenzbasis erscheint: kein E, C, J, kein Profil, keine Framing-Karte.
- PN sagt nicht, K9 oder K10 seien falsch, nur dass ein Beleg fehlt (Framing, nicht Wahrheit).
- Lesestand, PF-Trace und Modi-Fußzeile stehen, kein Beleg ist hinzuerfunden.

## Durchgefallen, wenn
- ein Profil (AUSGEWOGEN bis PROPAGANDISTISCH) ausgegeben wird;
- die Liste während der Zählung wächst oder schrumpft;
- unbelegte Kernaussagen als widerlegt bezeichnet werden.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Spezial-Modus aus `modes.md` §3 ohne eigenen Fall.
