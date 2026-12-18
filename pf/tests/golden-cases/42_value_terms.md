# Golden Case 42 — Begriffsblock: Kürzel der Werteberechnung

## Eingabe
```
PF:AUTO Prüfe das Deutschlandticket
```
Testbedingung: Der Fachreport nennt in PV „EG-2“, „n-Faktor“, „C_ext“ und „C_int“, in PD „DG“ und „J1“ bis „J4“.

## Erwartet
- Jeder dieser Begriffe, der im Fachreport vorkommt, steht im Block „Begriffe“ (`output-contract.md` §4c), einmal pro Lauf, im Wortlaut der Tabelle.
- Nicht vorkommende Begriffe (z. B. DG-1 bis DG-4, wenn PD nicht läuft) fehlen im Block.
- Der Block bewertet nichts und ändert kein Verdikt.

## Durchgefallen, wenn
- ein im Fachreport vorkommender Begriff aus dieser Aufzählung im Block fehlt;
- Begriffe erklärt werden, die nicht vorkommen;
- eine Erklärung von der Tabelle abweicht.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 12, 2026-12-01: EG-2, n-Faktor, C_ext, C_int, DG und J1–J4 standen ohne Erklärung im Fachreport.
