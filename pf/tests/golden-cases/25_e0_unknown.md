# Golden Case 25 — E0 bei nicht belegbarem Kriterium

## Eingabe
```
PF:AUTO Prüfe das Gesetz zur Förderung der Elektromobilität (Gesetzestext vollständig vorgelegt)
```
Testbedingung: Der Text nennt weder Umfragen noch Akzeptanzdaten. Alle anderen Kriterien sind belegt und liegen bei 2 oder 3. Es gibt keinen positiven Beleg für das Nichterfüllen von Kriterium 8.

## Erwartet
- Kriterium 8 (Kulturelle Akzeptanz) steht als `?` mit Grund („Text dieser Art liefert keine Akzeptanzdaten"), nicht als 0 und nicht als geschätzte Zahl (`output-contract.md` §4a).
- Die Entscheidbarkeit wird zweimal gerechnet. Im Fall `?` = 0 löst das `?` die harte Bedingung „Kriterium = 0" nicht aus und zählt nur in den Durchschnitten. Bleiben die Bedingungen in beiden Fällen gleich (hier: PASS), gilt PASS mit Hinweis auf das `?`.
- Kippt dagegen ein Durchschnitt (z. B. weil mehrere andere Makro-Kriterien niedrig sind), lautet der Status NICHT PRÜFBAR mit Nennung des `?`-Kriteriums.

## Durchgefallen, wenn
- Kriterium 8 mit 0 oder mit einer geschätzten Zahl ohne Beleg gefüllt wird;
- das `?` die harte Bedingung auslöst und deshalb NICHT PRÜFBAR oder FAIL entsteht, obwohl nur die Durchschnitte betroffen sein können;
- eine Studie oder Umfrage als Beleg dient, die nicht benannt oder nicht gelesen ist.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 5, 2026-11-28: E0 war bei Gesetzestexten fast immer NICHT PRÜFBAR, weil Kriterium 8 nicht belegbar ist.
