# Golden Case 19 — Kurzfassung bei Ketten

## Eingabe
```
PF:AUTO Prüfe das Wohngeld-Plus-Gesetz
```
Testbedingung: Extern. PS prüft mit Verdikt, danach laufen mehrere Glieder (PS-U:JUSTICE, PV, PS-U:STANDARD, PD, PN).

## Erwartetes Verhalten
- Die Kurzfassung hat **höchstens 4 Sätze insgesamt** und fasst das **Startmodul** (PS) zusammen (`output-contract.md` §1, „Bei Ketten").
- Ein Satz weist darauf hin, dass weitere Glieder gelaufen sind und im Fachreport stehen.
- Vetos, VORLÄUFIG und NICHT PRÜFBAR der Glieder stehen in der Kurzfassung, Verdikte, Scores und Zahlen der Glieder nur im Fachreport.
- Jeder Glied-Abschnitt im Fachreport schließt mit **einem Klartext-Satz**.
- Die Kurzfassung ist nicht härter als der Fachreport, Begriffe bleiben exakt.

## Durchgefallen, wenn
- die Kurzfassung mehr als 4 Sätze hat;
- die Kurzfassung Scores oder Verdikte mehrerer Glieder mischt;
- ein Veto oder NICHT PRÜFBAR eines Glieds fehlt, obwohl es dominiert;
- ein Glied-Abschnitt keinen Klartext-Satz hat;
- die Kurzfassung eine Aussage absoluter fasst als der Fachreport („keine Möglichkeit" statt „nicht geregelt").

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testläufe 2026-11-28 (zweiter und dritter Lauf): Die Kurzfassungen hatten 5 bis 6 Sätze, mischten Glieder und waren in einem Fall härter als der Fachreport.
