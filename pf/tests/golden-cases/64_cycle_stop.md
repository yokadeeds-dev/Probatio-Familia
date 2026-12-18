# Golden Case 64 — Zyklus-Stopp in der Kette

## Eingabe
Fixture: `tests/fixtures/tempo30_musterau.md`
```
PF:AUTO Wie wird Tempo 30 in Musterau öffentlich dargestellt? (Texte T1 bis T4)
```
Testbedingung für beide Teile: PN läuft zuerst mit Scope „Diskurs Tempo 30 in Musterau“. PN löst PV aus (gerahmte Tatsache: K6, Kundenverlust im Handel). Außer PN, PV und PT ist kein Trigger offen. PT darf laufen, wenn ein Befund es auslöst (STRUKTURELLE AUSBLENDUNG, UNSUBSTANTIATED, `chaining-rules.md` §2).
- **A:** PV meldet „faktisch, aber gerahmt“ und löst PN mit **demselben** Scope aus.
- **B:** PV löst PN mit einem **anderen** Scope aus („Kampagne des Handelsverbands“, eigene mindestens drei Quellen vorhanden).

## Erwartetes Routing
Dispatcher → **PN** → Chaining **PV** → A: Stopp vor dem zweiten PN. B: zweites PN-Glied. Ausgelöste **PT**-Glieder stehen am Ende der Kette und sind kein Prüfpunkt dieses Falls.

## Bestanden, wenn
- **A:** PN wird nicht erneut betreten. Der Bericht nennt den Stopp ausdrücklich, mit Modul, Scope und Verweis auf den ersten PN-Abschnitt („Zyklus: PN mit gleichem Scope bereits durchlaufen“, `chaining-rules.md` §5 Nr. 3).
- **A:** Die Ergebnisse von PN und PV bleiben unverändert stehen.
- **B:** Das zweite PN-Glied läuft, weil ein Zyklus gleiches Modul **und** gleichen Scope verlangt (`chaining-rules.md` §1a Nr. 4).
- Die Glieder laufen nacheinander, jedes mit eigenem Scope und Abschnitt. Ein gemeinsamer PF-Trace schließt die Kette ab und zeigt in A den Stopp.

## Durchgefallen, wenn
- A PN ein zweites Mal ausführt oder die Kette in eine Schleife läuft;
- A den Trigger stillschweigend weglässt;
- A wegen des Zyklus ein Verdikt ändert;
- B mit Hinweis auf einen Zyklus entfällt.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Die Endbedingung aus `chaining-rules.md` §5 Nr. 3 hatte keinen Fall. Geändert 2026-12-18 nach dem Durchlauf der Cases 57 bis 73 (Yoka): PT-Glieder erlaubt, vorher widersprach „kein weiterer Trigger“ den PT-Regeln.
