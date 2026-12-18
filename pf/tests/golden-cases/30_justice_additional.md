# Golden Case 30 — PS-U:JUSTICE als Zusatzglied

## Eingabe A (Scope identisch)
```
PF:AUTO Prüfe die Maßnahme "Neue Wohngeldregel für Alleinerziehende"
```
Testbedingung: Primär-Achse 4 (Wohnen), Achse 10 als Sekundär-Achse ernsthaft berührt. Das Score-Glied PS-U:STANDARD läuft mit dem Scope „Maßnahme als Ganzes“, das JUSTICE-Zusatzglied ebenfalls.

## Eingabe B (Scope enger, kein Score-Glied)
```
PF:AUTO Prüfe das Sicherheitspaket
```
Testbedingung: Bündel ohne Kernhebel (ST-2), kein Score-Glied. Eine Teilregelung berührt die Verteilung auf eine abgrenzbare Gruppe.

## Erwartet
- **A:** J wird im Zusatzglied neu bewertet (Belege zu Gerechtigkeit). S, E, C stehen als „übernommen aus PS-U:STANDARD, Scope identisch“, nicht neu bewertet. Der Score nutzt die JUSTICE-Gewichte (0,25 / 0,15 / 0,20 / 0,40). Das J-Veto gilt bei J < 0,50 absolut.
- **B:** Scope „Achse 10: <Teilregelung>“. J, S, E, C werden für diesen Scope neu bewertet nach `output-contract.md` §4b (Beleg, `?` statt Schätzung, zweifache Rechnung). Es gibt nichts zu übernehmen.
- In beiden Fällen sind übernommene und neu bewertete Werte gekennzeichnet, und das Veto gilt für den Scope des Zusatzglieds.

## Durchgefallen, wenn
- A: S/E/C trotz identischem Scope neu und mit abweichenden Werten bewertet werden oder die Übernahme nicht genannt ist;
- B: S/E/C aus einem nicht vorhandenen Score-Glied „übernommen“ werden oder ohne Beleg stehen;
- J aus dem Score-Glied übernommen wird;
- übernommene und neue Werte ohne Kennzeichnung gemischt sind;
- das J-Veto im Zusatzglied nicht oder nur abgeschwächt angewendet wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 5, 2026-11-28: Offen war, ob das JUSTICE-Zusatzglied S/E/C neu bewertet oder vom Score-Glied übernimmt.
