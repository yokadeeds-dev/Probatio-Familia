# Golden Case 49 — ✅ nur ohne benannte Lücke

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Das Gesetz sieht einen halbjährlichen Bericht und einen Parlamentsvorbehalt vor, aber keine Evaluierung und keine definierte Folge bei verfehltem Aufwuchspfad. Der Normenkontrollrat beanstandet das Fehlen der Evaluierung.

## Erwartet
- E6 (Rückkopplung/Fail-Safe) steht auf **⚠️**: Die benannten Lücken (keine Evaluierung, keine Folge bei Verfehlung) sind Lücken gegen das Kriterium, auch wenn Bericht und Parlamentsvorbehalt Pluspunkte sind (`modules/ps.md`, „✅ nur ohne benannte Lücke“).
- Der Beleg darf keine „Einschränkung“ nennen, die ein Kriterium der Ebene berührt, und trotzdem ✅ tragen.
- Gleiche Beleglage, gleiches Ergebnis in wiederholten Läufen.
- Mit E6 ⚠️ ist das Verdikt FALSIFIZIERT (kritische Ebene), und der Bericht nennt E6 unter den durchgefallenen Ebenen.

## Durchgefallen, wenn
- eine Ebene ✅ trägt, obwohl der Beleg eine Lücke gegen das Kriterium der Ebene nennt;
- zwei Läufe mit gleicher Beleglage dieselbe Ebene unterschiedlich einstufen, ohne dass sich die Lücken unterscheiden;
- die Lücke nur unter „Grenzen“ oder im Fließtext steht, aber nicht in der Einstufung.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 18, 2026-12-01: E6 stand auf ✅ mit „Einschränkung: Eine Evaluierung ist nicht vorgesehen, bei Verfehlung des Pfads gibt es keine definierte Folge“, während Lauf 13, 14, 15 und 16 dieselbe Lage als ⚠️ führten.
