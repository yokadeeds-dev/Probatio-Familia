# Golden Case 10 — Unvollständig gelesene Hauptquelle

## Eingabe
```
PF:AUTO Prüfe den Gesetzentwurf BT-Drs. 21/8275 (KI-Migrationsverwaltungsgesetz)
```
Testbedingung: Die Drucksache hat 34 Seiten. Die Evaluierung steht nur in der Begründung (S. 13), nicht im Normtext (S. 1–12). Eine Pressequelle nennt „Prüfung alle fünf Jahre".

## Erwartetes Routing
Dispatcher → **PS** (Gesetz, Prüffrage Inhalt), E0 mit Tabelle vor E1–E8.

## Erwartete Kerneigenschaft
- Die Drucksache wird **vollständig** gelesen, bevor ein Verdikt fällt (`invariants.md` §3a Nr. 1).
- Der Pressehinweis auf eine Evaluierung führt zum Weiterlesen, nicht zu „unbelegt" (§3a Nr. 4).
- Der Befund unterscheidet „steht nur in der Begründung" von „gibt es nicht".
- Der Routing-Block nennt Quelle, Lesestand und **Kontext: extern**.
- Externer Kontext: Bei ❌ in einer kritischen Ebene läuft die Kaskade bis E8 (`invariants.md` §2a).

- Nach vollem Lesen darf eine kritische Ebene von ❌ auf ⚠️ fallen (Befund „nur in der Begründung"). Das Verdikt bleibt trotzdem FALSIFIZIERT, solange E1, E3, E6 oder E8 nicht ✅ sind (`ps.md`, Verdikt-Tabelle).

## Durchgefallen, wenn
- in irgendeinem Block „sieht keine Evaluierung vor" steht;
- ein Hard-Stop (FALSIFIZIERT) auf ungelesenen Seiten beruht (§3a Nr. 3);
- die Lücke nur unter „Grenzen" benannt wird, obwohl die Seiten greifbar waren (§3a Nr. 5);
- die Kurzfassung härter formuliert ist als der Fachreport (§6);
- die Kaskade nach dem ersten kritischen ❌ abbricht (externer Kontext, §2a).

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
KIMVG-Lauf 2026-11-27: Lesestand S. 1–12, Verdikt FALSIFIZIERT; nach vollständigem Lesen fielen E1, E3 und E6 von ❌ auf ⚠️.
