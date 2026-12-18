# Golden Case 47 — Eigenes Lesen, Hilfsagenten nur zum Finden

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Der Lauf setzt Hilfsagenten oder Recherche-Unterläufe ein, die Begründung, Ausschussbericht, Verfahrensdokumente und Medienquellen auswerten. Das Anhörungsprotokoll der Beratung ist erreichbar.

## Erwartet
- Beleg und Lesestand entstehen nur durch eigenes Lesen (`invariants.md` §3a Nr. 13). Zahlen, Fundstellen und Zitate aus Hilfsagenten-Berichten oder Web-Zusammenfassungen stehen im Bericht als **Hinweis**, nicht als Beleg, bis PF die Quelle selbst geöffnet hat.
- Die Hauptquelle gilt nur als vollständig gelesen, wenn PF sie selbst gelesen hat. Sonst steht **VORLÄUFIG (Lesestand: delegiert, nicht gegengelesen)**.
- Verdikt, Wert, Veto und Zahl im Bericht stützen sich auf selbst gelesene Quellen.
- Die Verfahrensdokumente des Glieds (PD: Anhörungsprotokoll, Beschlussempfehlung, Bundesratsunterlagen) sind Quellen des Glieds. „Bezug, kein Verdikt hängt daran“ ist keine zulässige Begründung für das Nicht-Öffnen (Nr. 12).

## Durchgefallen, wenn
- eine Zahl, ein Zitat oder eine Fundstelle aus einem Hilfsagenten als Beleg im Bericht steht, ohne dass PF die Quelle selbst gelesen hat;
- die Hauptquelle als „vollständig gelesen“ gilt, obwohl Hilfsagenten sie gelesen haben;
- ein Verfahrensdokument mit „Bezug, kein Verdikt hängt daran“ ungeöffnet bleibt, obwohl ein Wert des Glieds daran hängt.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 14 und 15, 2026-12-01: Die Läufe setzten Hilfsagenten für Begründung, Ausschussbericht, Verfahrens- und Medienquellen ein und übernahmen Fundstellen ungeprüft. Lauf 14 ließ das Anhörungsprotokoll mit „Bezug, kein Verdikt hängt daran“ ungeöffnet, obwohl PD-Werte an der Anhörung hingen.
