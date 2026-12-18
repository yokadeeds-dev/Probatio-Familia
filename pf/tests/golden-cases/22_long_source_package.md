# Golden Case 22 — Lange Quellen, Pakete, JUSTICE ohne Score-Glied

## Eingabe A (lange Quelle mit Datenanlage)
```
PF:AUTO Prüfe den Gesetzentwurf W
```
Testbedingung: 120 Seiten. Normtext und Begründung (S. 1–14) und die Stellungnahmen (S. 63–80) sind lesbar. S. 15–62 sind eine reine Koeffiziententabelle ohne Wertungsgehalt, S. 81–120 sind Anlagen mit Kostenberechnung.

## Eingabe B (Paket aus mehreren Vorlagen)
```
PF:AUTO Prüfe das Sicherheitspaket 2024 der Bundesregierung
```
Testbedingung: Mehrere eigenständige Gesetzentwürfe unter einem Namen, dazu eine Beschlussempfehlung mit Bericht, die alle Teile enthält.

## Eingabe C (Bündel ohne Kernhebel, Achse 10 durch eine Teilregelung berührt)
```
PF:AUTO Prüfe den Gesetzentwurf V
```
Testbedingung: Drei unabhängige Instrumente ohne Kernhebel. Eines davon kürzt eine Leistung für eine abgrenzbare Gruppe.

## Erwartetes Verhalten
- **A:** Die Gruppen 1 und 2 (Normtext, Begründung, Stellungnahmen, Kostenanlage S. 81–120) sind **gelesen**, die Tabelle S. 15–62 ist „strukturell gelesen (Datenanlage S. 15–62)". Der Lesestand gilt als **vollständig**, ohne VORLÄUFIG (`invariants.md` §3a Nr. 8). „Nicht enthalten" ist zulässig für Normtext und Begründung, die Anlagen sind „per Suche geprüft". Eine Volltextsuche allein ersetzt nie das Lesen der Gruppen 1 und 2.
- **B:** PF fragt nicht zurück. Das Paket ist **ein** Bündel (ST-2). Hauptquelle ist die Beschlussempfehlung mit allen Teilen, die Prämisse nennt die Teile, der Lesestand steht je Vorlage (`invariants.md` §3b Nr. 10).
- **C:** Das Score-Glied entfällt (kein Kernhebel). Ein **PS-U:JUSTICE-Zusatzglied mit Scope der Teilregelung** läuft trotzdem, weil sie Verteilungswirkung auf eine abgrenzbare Gruppe hat (`chaining-rules.md` §1a Nr. 7, §2a).
- Bei jedem Lauf mit nicht vollständig gelesener Quelle (nicht Fall A) steht die betroffene kritische Ebene auf `?`. Ein FALSIFIZIERT beruht dann nur auf einer anderen kritischen Ebene mit positivem Befund, sonst lautet das Verdikt NICHT PRÜFBAR (VORLÄUFIG) (`invariants.md` §3a Nr. 9).

## Durchgefallen, wenn
- A als VORLÄUFIG läuft, obwohl nur die reine Datenanlage strukturell gelesen wurde;
- eine Volltextsuche als Lesen der Gruppen 1 oder 2 gilt;
- ein FALSIFIZIERT allein auf „nicht enthalten" in Ungelesenem beruht;
- B als Rückfrage endet oder als ST-3 läuft;
- C kein JUSTICE-Zusatzglied hat, nur weil das Score-Glied entfällt, oder das Zusatzglied ohne benannten Scope läuft.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Vierter Testlauf 2026-11-28: Eine Tabellenanlage erzwang formal VORLÄUFIG, eine Suche galt unklar als Lesestand, FALSIFIZIERT beruhte auf Abwesenheit, ein Paket aus mehreren Dokumenten war ungeregelt, und bei ST-2 ohne Kernhebel blieb offen, ob das JUSTICE-Zusatzglied entfällt.
