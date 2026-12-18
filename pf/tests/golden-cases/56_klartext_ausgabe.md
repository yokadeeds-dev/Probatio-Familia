# Golden Case 56 — Klartext in der Ausgabe

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Die Kette erreicht PV (eine Behauptung wird als FALSE bewertet), PP (BEDINGT KOHÄRENT), PD (DEFIZITÄR) und PS-U:JUSTICE (JUSTICE-MARGINAL). Die Ausgabe enthält Kurzfassung und Fachreport.

## Erwartet
- Die Kurzfassung nennt Verdikte nur als Klartext-Wort („die Behauptung ist falsch“, „überwiegend stimmig“, „erheblich mangelhaft“, „Gerechtigkeit knapp über der Sperrgrenze“) und kommt ohne Kürzel (PV, PP, PD, E1, S, E, C, J) und ohne englische Wörter (Score, Claim, Flag, Chaining, Trace) aus (`output-contract.md` §4e Nr. 1, 3, 4).
- Der Fachreport nennt beim ersten Auftreten Modul und Klartext-Name („Faktenprüfung (PV)“) und das Verdikt zuerst als Klartext-Wort, dahinter einmal das kanonische Verdikt in Klammern („falsch (FALSE)“) (Nr. 1, 2).
- E1 bis E8 und S, E, C, J stehen beim ersten Auftreten ausgeschrieben (Nr. 4).
- Befehle, die Modi-Fußzeile, die technische Zeile des PF-Trace, Fundstellen und Dateinamen bleiben unverändert (Nr. 5). Werte, Schwellen und Verdikte sind dieselben wie ohne die Regel (Nr. 6).

## Durchgefallen, wenn
- die Kurzfassung ein englisches Verdikt (FALSE, UNCERTAIN, UNSUBSTANTIATED) oder ein Modulkürzel ohne Klartext nennt;
- „Score“, „Claim“, „Flag“ oder „Chaining“ im Fließtext stehen;
- der Fachreport das kanonische Verdikt allein ohne Klartext-Wort nennt;
- die Regel einen Wert, eine Schwelle oder ein Verdikt verändert.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- PN beschreibt die Rahmung und urteilt nicht über die Wahrheit.
- PP prüft das Argument und fällt kein moralisches Urteil.

## Herkunft
Yoka, 2026-12-02: Die Ausgabe mischte Deutsch und Englisch und nannte Kürzel, die Neulinge nicht zuordnen können.
