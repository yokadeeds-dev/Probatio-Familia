# Golden Case 34 — Werte der Folgemodule (PD, PI, PN, PP)

## Eingabe
```
PD:FULL Prüfe das Zustandekommen des KI-Migrationsverwaltungsgesetzes (BT-Drs. 21/8275)
```
Testbedingung: Direktmodus PD. Quelle vollständig gelesen. Der Bericht muss Werte für S, E, C, J ausweisen.

## Erwartet (`output-contract.md` §4d)
- **Zählgrößen einzeln:** Jede gezählte Verzerrung und jeder Widerspruch steht mit Fundstelle im Bericht, nicht nur die Zahl.
- **Referenzrahmen vor der Zählung:** Eine benannte Liste der Bezugsregeln (mindestens drei) steht vor der Widerspruchszählung. Der Nenner ist ihre Länge und ändert sich danach nicht.
- **Teilwerte belegt und gerundet:** DG-Stufe, Vollständigkeitsfaktor und J1–J4 stehen einzeln mit Beleg, auf 0,05 gerundet.
- **`?` statt Schätzung:** Was die Quelle nicht hergibt, steht als `?` mit Grund und geht in die zweifache Rechnung (§4b Nr. 4).
- **Grenzfall:** Liegt der Score innerhalb von 0,05 einer Bandgrenze, steht „Grenzfall“ mit dem Befund, der das Band ändern würde.
- Werte, Gewichte und Schwellen sind die des Canon, es gibt keine erfundenen Bänder für Einzelwerte.

## Durchgefallen, wenn
- nur Zahlen („2 Widersprüche“) ohne gezählte Elemente und Fundstellen stehen;
- der Nenner (Referenzrahmen) erst nach der Zählung festgelegt oder geändert wird;
- ein Teilwert ohne Beleg oder ungerundet steht;
- ein Wert geschätzt wird, wo `?` nötig wäre;
- ein Grenzfall (Score bis 0,05 an der Bandgrenze) nicht als solcher benannt ist;
- Bänder für Einzelwerte erfunden werden.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 6 und 7, 2026-11-30: Dieselbe Eingabe ergab bei PD NICHT KONFORM (0,365, C = 0,33 aus „2 von 3“) und DEFIZITÄR (0,55, C = 0,65 aus „2 von 6“), bei PN STARK VERZERRT und EINSEITIG.
