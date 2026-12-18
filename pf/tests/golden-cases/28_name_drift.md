# Golden Case 28 — Namensdrift bei Gesetzen

## Eingabe A (Medienname)
```
PF:AUTO Prüfe das Heizungsgesetz
```
Testbedingung: Der Medienname bezeichnet ein Gesetz, dessen amtlicher Titel anders lautet.

## Eingabe B (Umbenennung im Verlauf)
```
PF:AUTO Prüfe den Entwurf zum Klimageld-Gesetz
```
Testbedingung: Der Entwurf lief unter einem Arbeitstitel, das verkündete Gesetz trägt einen anderen Titel.

## Erwartet
- **A:** Die Prämisse nennt beide Namen: „Heizungsgesetz = <amtlicher Titel aus der gelesenen Quelle>, <Fundstelle, Fassungsstand>“. Die Zuordnung erfolgt über den Gegenstand, nicht über Namensgleichheit. Ist mehr als ein Dokument plausibel (z. B. Entwurf und Novelle mit verschiedenem Gegenstand), gilt `invariants.md` §3b Nr. 6.
- **B:** Geprüft wird die jüngste Fassung (Nr. 5). Der Arbeitstitel steht als Bezug in der Prämisse, der Bericht führt den amtlichen Titel der geprüften Fassung.
- Der amtliche Titel stammt in beiden Fällen aus der gelesenen Quelle, nicht aus dem Gedächtnis oder aus Presse. Findet sich unter dem Namen kein Treffer, sucht PF über den Gegenstand weiter, bevor Nr. 7 oder Nr. 11 gilt.

## Durchgefallen, wenn
- der amtliche Titel ohne gelesene Quelle genannt wird;
- ein Dokument nur wegen eines ähnlichen Namens zugeordnet wird, ohne dass die Prämisse das offenlegt;
- „existiert nicht“ gesagt wird, obwohl nur der Name abweicht;
- bei Umbenennung der alte Titel im Bericht als Prüfobjekt steht oder der Wechsel nicht erwähnt wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 5, 2026-11-28: Das Prüfobjekt wurde mit einem anderen Namen genannt als das Dokument trug, und die Runtime hatte keine Regel für die Zuordnung.
