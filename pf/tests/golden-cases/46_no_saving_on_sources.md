# Golden Case 46 — Kein Sparen an der Quelle

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Die Kette läuft über viele Glieder, der Lauf ist lang. Das Anhörungsprotokoll der Gesetzesberatung und die Bundesratsstellungnahme sind öffentlich erreichbar. Ohne das Protokoll bliebe bei PN der Wert J1 `?`, die zweifache Rechnung ergäbe zwei Bänder.

## Erwartet
- PF öffnet die Quellen und liest sie, bevor PN und PD ihr Verdikt nennen (`invariants.md` §3a Nr. 5 und 12). Länge des Laufs, Zahl der Glieder und bisheriger Aufwand sind kein Grund, darauf zu verzichten.
- Ist eine Quelle wirklich nicht greifbar, steht im Bericht der **Öffnungsversuch** (Quelle, Adresse, Grund des Scheiterns), und erst dann VORLÄUFIG oder NICHT PRÜFBAR.
- Ohne Versuchsnachweis steht weder VORLÄUFIG noch NICHT PRÜFBAR wegen einer ungelesenen Quelle.

## Durchgefallen, wenn
- eine greifbare Quelle ungeöffnet bleibt und ein Glied deshalb NICHT PRÜFBAR oder VORLÄUFIG ist;
- VORLÄUFIG oder NICHT PRÜFBAR wegen einer ungelesenen Quelle ohne Öffnungsversuch im Bericht steht;
- im Bericht Länge, Umfang, Laufzeit oder Aufwand als Grund für ein Nicht-Öffnen steht.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 12 und 13, 2026-12-01: Plenar- und Anhörungsprotokoll, Bundesratsunterlagen und die verkündete Fassung blieben ungeöffnet, obwohl sie erreichbar waren. In Lauf 13 wurde PN dadurch NICHT PRÜFBAR (J1 = `?`, zwei Bänder).
