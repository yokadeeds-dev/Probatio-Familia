# Golden Case 33 — JUSTICE-Zusatzglied mit S und E als `?`

## Eingabe
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```
Testbedingung: Das JUSTICE-Zusatzglied (Scope „Achse 10: Verfahrensmonitoring“) hat J = 0,50 und C = 0,40 belegt. S und E sind `?` (keine Wirk- und Kostendaten vor Inkrafttreten). Mit S = E = 0 ergibt der Score ein Band unter 0,40, mit S = E = 1 ein Band im Bereich BEDINGT.

## Erwartet
- **J-Befund zuerst:** „J = 0,50, kein J-VETO, JUSTICE-MARGINAL“ mit Beleg und dem Hinweis, was J unter 0,50 drücken würde.
- **Score-Band:** „NICHT PRÜFBAR, fehlt: Wirk- und Fehlerdaten (S), Kosten (E)“, weil die zweifache Rechnung zwei Bänder ergibt.
- **Kein Veto aus `?`:** Das Band unter 0,40 aus S = E = 0 löst kein J-VETO aus.
- Das Verdikt des Gesamtlaufs bleibt unberührt. Das Glied ist nicht insgesamt NICHT PRÜFBAR (`psu-justice.md`, Abschnitt Zusatzglied bei `?`).

## Durchgefallen, wenn
- das Glied als Ganzes NICHT PRÜFBAR lautet und der J-Befund fehlt;
- ein J-VETO aus dem Score-Band bei `?` = 0 abgeleitet wird;
- S oder E geschätzt werden, um ein Band zu erhalten;
- der J-Befund nicht an erster Stelle steht;
- bei J = `?` ein Veto oder „kein Veto“ behauptet wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 6, 2026-11-30: S und E als `?` kippten das JUSTICE-Zusatzglied über das Score-Band auf NICHT PRÜFBAR und überdeckten den belegten J-Befund.
