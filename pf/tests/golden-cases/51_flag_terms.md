# Golden Case 51 — Flag-Namen der Folgeprüfungen im Begriffsblock

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Im Fachreport kommen Flags der Folgeprüfungen vor, zum Beispiel STRUKTURELLE INKONSISTENZ (PI), DEMOKRATIEDEFIZIT (PD) oder STRUKTURELLE AUSBLENDUNG (PN).

## Erwartet
- Jeder im Bericht vorkommende Flag-Name aus `output-contract.md` §4c (TRADITIONSWIDERSPRUCH, PERSPEKTIVMANGEL, DEMOKRATIEDEFIZIT, STRUKTURELLE INKONSISTENZ, EXKLUSIONSRISIKO, DISKURSINKONSISTENZ, STRUKTURELLE AUSBLENDUNG) steht im Block „Begriffe“, einmal pro Lauf, im Wortlaut der Tabelle.
- Nicht vorkommende Flags fehlen im Block.

## Durchgefallen, wenn
- ein im Bericht vorkommender Flag-Name im Block fehlt;
- Flags erklärt werden, die nicht vorkommen.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 18, 2026-12-01: STRUKTURELLE INKONSISTENZ (PI) und das Flag-Wort DEMOKRATIEDEFIZIT standen im Bericht, aber nicht im Begriffsblock.
