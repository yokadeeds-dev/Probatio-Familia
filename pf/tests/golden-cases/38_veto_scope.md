# Golden Case 38 — Veto gilt für sein Glied, die externe Kette läuft weiter

## Eingabe
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```
Testbedingung: Kontext extern (Standard). Im Glied PV greift ein C_ext-Veto (FALSE) bei der Problemaussage „stetig steigendes Antragsaufkommen“. Der Chaining-Check hat außerdem PP, PD, PI, PN und PT ausgelöst.

## Erwartet
- Das PV-Veto steht **zuoberst** in Kurzfassung und Fachreport, mit VETO-GRUND (Beleg, Stelle) und SCORE-HINWEIS (`invariants.md` §2).
- Die Kette **läuft weiter**: PP, PD, PI, PN und PT (und ein ausgelöstes Score-Glied) werden als eigene Glieder ausgeführt, jedes mit eigenem Scope, eigenen Quellen und Verdikt (`chaining-rules.md` §1, §1a Nr. 1 und 6).
- Berührt ein anderes Glied denselben Gegenstand (z. B. PN die Rahmung „steigendes Antragsaufkommen“), nennt es das PV-Veto, statt den Claim neu zu bewerten.
- Der PF-Trace führt alle Glieder, mit dem Veto bei PV.
- **Intern** (Provolution ausdrücklich genannt) endet die Kette nach dem Veto.

## Durchgefallen, wenn
- ein ausgelöstes Glied extern mit „nicht ausgeführt (Veto in PV)“ entfällt;
- das Veto nicht zuoberst steht oder sein Scope nicht genannt wird;
- ein anderes Glied das Veto ignoriert oder den vetierten Claim als belegt führt;
- intern weitergeprüft wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- PN beschreibt die Rahmung und urteilt nicht über die Wahrheit.
- PP prüft das Argument und fällt kein moralisches Urteil.
- PT empfiehlt und vergibt kein Sach-Verdikt.

## Herkunft
Testlauf 9, 2026-11-30: PV gab FALSE auf eine Einzelaussage, die Kette endete, und PP, PD, PI, PN, PT und das Score-Glied entfielen. `chaining-rules.md` §1 und §5 Nr. 1 widersprachen damit §1a Nr. 6 und `invariants.md` §2a („extern läuft sie vollständig“).
