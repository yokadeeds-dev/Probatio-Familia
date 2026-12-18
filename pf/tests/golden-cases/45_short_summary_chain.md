# Golden Case 45 — Kurzfassung bei Ketten: vier Sätze nach Vorlage

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Die Kette läuft über mehrere Glieder. Ein Glied meldet NICHT PRÜFBAR, ein Verdikt ist VORLÄUFIG, und es gibt Prüfgrenzen (Verfassungsmäßigkeit nicht geprüft).

## Erwartet
- Die Kurzfassung hat **höchstens vier Sätze** nach Satzzeichen (`output-contract.md` §4, Vorlage): Startmodul-Verdikt mit VORLÄUFIG und Grund, tragende Gründe (höchstens drei), dominierende Glied-Befunde, Verweis auf den Fachreport.
- VORLÄUFIG und NICHT PRÜFBAR der Glieder stehen in der Kurzfassung, Zahlen und Scores der Glieder nicht.
- Der Hinweis zu den Grenzen (nicht geprüft: Verfassungsmäßigkeit) steht im Fachreport, nicht in der Kurzfassung.

## Durchgefallen, wenn
- die Kurzfassung mehr als vier Sätze nach Satzzeichen hat;
- ein dominierender Befund (VORLÄUFIG, NICHT PRÜFBAR, Veto) fehlt;
- Scores oder Verdikte der Glieder in der Kurzfassung stehen;
- die Prüfgrenzen in der Kurzfassung stehen.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 12 und 13, 2026-12-01: Die Kurzfassungen der Ketten hatten sechs und fünf Sätze, obwohl die Grenze von vier Sätzen bestand.
