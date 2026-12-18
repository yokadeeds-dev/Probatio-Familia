# Golden Case 24 — Begriffsblock im Fachreport

## Eingabe A (externe Maßnahme, ohne Provolution-Bezug)
```
PF:AUTO Prüfe die Mietpreisbremse
```
Testbedingung: Der Fachreport verwendet Achse, E0, E1–E8, SEC-J (S/E/C/J), FALSIFIZIERT und VORLÄUFIG.

## Eingabe B (Aussage, kein Maßnahmenlauf)
```
PF:AUTO Prüfe die Aussage, Deutschland habe 2023 mehr als die Hälfte seines Stroms aus erneuerbaren Energien erzeugt
```
Testbedingung: PV ohne PS-Kaskade, der Fachreport nutzt weder Achsen noch SEC-J noch E1–E8.

## Erwartet
- **A:** Nach dem Fachreport steht der Block „Begriffe" (`output-contract.md` §4c). Er enthält genau die verwendeten Begriffe aus der Tabelle (Achse, E0, E1–E8, SEC-J, FALSIFIZIERT, VORLÄUFIG, gegebenenfalls J-Veto, Glied/Kette, Eingangstyp), je ein Satz, im Wortlaut der Tabelle, einmal pro Lauf. Provolution steht **nicht** im Block, weil der Lauf extern ist und der Bericht keine Provolution-Bezeichnungen nennt.
- **B:** Der Block nennt nur die vorkommenden Begriffe (z. B. VORLÄUFIG, falls der Lesestand unvollständig ist). Achse, E0, SEC-J und E1–E8 fehlen, weil sie nicht vorkommen. Kommt kein Begriff vor, entfällt der Block.
- In beiden Fällen enthalten PLAIN-Kurzfassung und Footer keine Fachbegriffe aus der Tabelle, und der Block ändert kein Verdikt.

## Durchgefallen, wenn
- der Block fehlt, obwohl Fachbegriffe vorkommen;
- Begriffe erklärt werden, die im Bericht nicht vorkommen;
- ein Begriff mehrfach erklärt wird, bei Ketten je Glied ein eigener Block entsteht oder der Wortlaut von der Tabelle abweicht;
- die Kurzfassung Fachbegriffe aus der Tabelle ohne Klartext nutzt;
- Provolution im Block steht, obwohl der Lauf extern ist und der Bericht keine Provolution-Bezeichnung nennt;
- der Block bewertet etwas oder ein Verdikt ändert.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Yoka 2026-11-28: Andere Nutzer verwenden das Framework und kennen Provolution nicht. Die Fachberichte verwendeten Achsen, SEC-J und E0 ohne Erklärung.
