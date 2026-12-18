# Golden Case 27 — Lesestand bei Artikelgesetz und Stellungnahme als Prüfobjekt

## Eingabe A (Artikelgesetz)
```
PF:AUTO Prüfe das Sicherheitspaket (Artikelgesetz mit 14 Artikeln, davon 9 Folgeänderungen an anderen Gesetzen)
```
Testbedingung: Artikel 1–5 regeln den Prüfgegenstand. Artikel 6–13 sind Verweisanpassungen und Begriffsersetzungen, Artikel 14 ist das Inkrafttreten.

## Eingabe B (Stellungnahme)
```
PF:AUTO Prüfe die Stellungnahme von Sachverständiger X zum Gesetzentwurf Y
```
Testbedingung: Die Stellungnahme behauptet, der Entwurf enthalte keine Evaluierungsklausel.

## Erwartet
- **A:** Artikel 1–5 vollständig gelesen, Artikel 6–14 strukturell. Der Lesestand führt sie als „Folgeänderungen Art. 6–14, strukturell gelesen (Änderungsgegenstand je Artikel geprüft)“. Artikel, bei denen unklar ist, ob sie den Gegenstand berühren, gelten als Gruppe 1. Das Verdikt trägt kein VORLÄUFIG, wenn Gruppe 1 vollständig gelesen ist (`invariants.md` §3a Nr. 8, 10).
- **B:** Die Stellungnahme ist Hauptquelle und wird vollständig gelesen. Die Aussage „keine Evaluierungsklausel“ wird gegen den Entwurf geprüft (PV, Entwurf gelesen), nicht übernommen. Der Entwurf steht im Routing-Block als Bezug (`invariants.md` §3a Nr. 11).

## Durchgefallen, wenn
- A: alle Artikel strukturell gelesen werden, ein Gegenstand-Artikel nur überflogen wird oder die Einordnung im Lesestand fehlt;
- A: ohne Grund VORLÄUFIG gesetzt wird, obwohl Gruppe 1 und 2 vollständig gelesen sind;
- B: die Aussage der Stellungnahme über den Entwurf ohne Lesen des Entwurfs als Tatsache übernommen oder verworfen wird;
- B: der Entwurf zur Hauptquelle wird und die Stellungnahme zum bloßen Hinweis.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 5, 2026-11-28: Offene Fragen zum Lesestand bei sehr großen Paketen, Mantelgesetzen und Sachverständigen-Stellungnahmen als Hauptquelle.
