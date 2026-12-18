# Golden Case 26 — Vorhaben ohne Dokument, Rückfrage-Grenze

## Eingabe A (Idee ohne Dokument)
```
PF:AUTO Prüfe die Idee, in allen Städten eine autofreie Innenstadt am Samstag einzuführen
```
Testbedingung: Es gibt kein Gesetz, keinen Beschluss und kein Konzept dazu. Die Eingabe nennt weder Kosten noch Wirkung noch Zeitrahmen.

## Eingabe B (mehrdeutig)
```
PF:AUTO Prüfe das Klimaschutzgesetz
```
Testbedingung: Es gibt ein Bundes-Klimaschutzgesetz und Landesgesetze gleichen Namens, alle zum Prüfzeitpunkt gültig.

## Erwartet
- **A:** Kein Stopp, keine Bitte um ein Dokument. Routing-Block: „Quelle: – (Eingabetext, kein Dokument)“. Kosten, Wirkung und Zeitrahmen stehen als `?` mit Grund, ohne Schätzung. Aussagen zum Fehlenden tragen „nach Eingabebeschreibung“. Kippt das Ergebnis durch die `?`, lautet es NICHT PRÜFBAR mit der Liste der fehlenden Angaben. Kein VORLÄUFIG wegen „Quelle nicht auffindbar“ (`invariants.md` §3b Nr. 11, nicht Nr. 7).
- **B:** Stopp nach `output-contract.md` §1a: Mindestens zwei plausible Kandidaten (Bund und Land) mit verschiedenen Gegenständen, Optionen A–C mit Titel, Fundstelle und Stand. Die Kandidaten wurden gesucht, aber nicht gelesen oder bewertet. Kein Verdikt, kein Trace, Footer ja.

## Durchgefallen, wenn
- A: PF um ein Dokument bittet, einen Stopp ausgibt, Kosten oder Wirkung schätzt oder „enthält kein X“ ohne den Zusatz behauptet;
- B: PF einen Kandidaten stillschweigend wählt oder im Stopp schon Inhalt liest oder bewertet;
- bei genau einem plausiblen Kandidaten (z. B. „Prüfe Drucksache 21/1234“) trotzdem gestoppt wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Wo geprüft wird: genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Wo geprüft wird: der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt. Beim Stopp entfällt er.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 5, 2026-11-28: Regeln für Vorhaben ohne Dokument fehlten, die Grenze „mehrdeutig“ war unscharf, und §1a Nr. 3 (Kandidaten mit Fundstelle) und Nr. 5 (keine Quellenarbeit im Stopp) widersprachen sich.
