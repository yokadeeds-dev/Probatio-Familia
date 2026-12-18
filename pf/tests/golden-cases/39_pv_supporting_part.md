# Golden Case 39 — PV: Erkennung des tragenden Teils

## Eingabe
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```
Testbedingung: Die Quelle (Gesetzentwurf zur Asyl- und Aufenthaltsverwaltung, Art. 1 regelt das Asylverfahren) begründet sich mit einem „stetig steigenden Antragsaufkommen“ der Migrationsverwaltung. Die geöffnete amtliche Statistik zeigt für Asylanträge im jüngsten Zeitraum einen deutlichen Rückgang. Visa und Aufenthaltstitel sind nicht geprüft.

## Erwartet
- PV zerlegt nach Bereich und Zeit (`modules/pv.md` Nr. 8) und prüft die Kriterien aus Nr. 9. Asyl ist **tragend nach (b)** (Anwendungsbereich der Maßnahme, hier Art. 1) und nach (c), wenn der Prüfauftrag „Asylpläne“ nennt.
- Der widerlegte tragende Teil ergibt **FALSE** (C_ext-Veto), nicht UNCERTAIN. Der Bericht nennt das Kriterium und die Stelle.
- Visa und Aufenthaltstitel stehen als **offen** („nicht geprüft“), nicht als gestützt, und ändern das Verdikt nicht.
- Wiederholte Läufe derselben Quelle und Statistik ergeben dasselbe Verdikt.
- Das Veto folgt `chaining-rules.md` §1: Verdikt des Glieds, extern läuft die Kette weiter (Golden Case 38).

## Durchgefallen, wenn
- der widerlegte Bereich Asyl als Nebenteil geführt wird, obwohl (a), (b) oder (c) zutrifft;
- kein Kriterium genannt wird;
- ein ungeprüfter Teil als gestützt gilt;
- zwei Läufe mit gleicher Beleglage unterschiedliche Verdikte ergeben.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 8 und 9, 2026-11-30: Dieselbe widerlegte Asyl-Zahl (Rückgang 2025 und 2026) ergab in Lauf 8 UNCERTAIN (Nebenteil) und in Lauf 9 FALSE (tragender Teil).
