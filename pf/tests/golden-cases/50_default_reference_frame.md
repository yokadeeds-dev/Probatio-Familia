# Golden Case 50 — Standard-Referenzrahmen für PD und PI

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: PD prüft ein Gesetz (DE-1), PI prüft eine Behörde (IT-1). Mehrere Läufe mit gleicher Quelle.

## Erwartet
- PD nutzt den Standard-Referenzrahmen aus `modules/pd.md` (5 Regeln R1 bis R5, DE-1). PI nutzt den aus `modules/pi.md` (3 Regeln R1 bis R3, IT-1). Zusätze stehen mit Begründung und vor der Zählung, der Nenner ist die Länge der ganzen Liste.
- Verfassungs- und Rechtmäßigkeit steht **nicht** im Rahmen (nicht Gegenstand von PF).
- Eine nicht prüfbare Regel zählt als `?` mit zweifacher Rechnung (`output-contract.md` §4d Nr. 7).
- Wiederholte Läufe derselben Quelle führen denselben Rahmen und kommen bei gleicher Beleglage zu demselben Band oder nennen dieselbe Spanne.

## Durchgefallen, wenn
- der Rahmen je Lauf neu gewählt wird, obwohl das Modul einen Standard nennt;
- „Verfassungsmäßigkeit“ oder eine nicht prüfbare Regel als Bezugsregel im Nenner steht;
- Zusätze nach der Zählung ergänzt oder gestrichen werden.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 13 bis 18, 2026-12-01: PD wählte den Rahmen je Lauf neu (4 bis 6 Regeln, in Lauf 18 mit „Verfassungsrahmen, nicht geprüft“) und streute von 0,39 bis 0,65 (BEDINGT KONFORM bis NICHT KONFORM).
