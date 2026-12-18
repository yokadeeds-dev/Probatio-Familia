# Golden Case 54 — Rundung, Zählung null, fehlende Perspektive

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: PI läuft für das Bundesamt für das Personalmanagement der Bundeswehr, Personal und Kosten sind laut Bundesregierung „derzeit nicht“ auswertbar. PP-C ergibt 0,825. Bei PD war die Jugend im Entwurfsstadium nicht, in der Anhörung aber beteiligt.

## Erwartet
- PI: E ist `?` mit Grund („nicht auswertbar“), nicht 1,00 (`output-contract.md` §4d Nr. 11). Die zweifache Rechnung entscheidet, ob ein Verdikt gilt, sonst NICHT PRÜFBAR.
- PP: C = 0,825 steht als 0,85 (Mitte nach oben, Nr. 10). Der Score wird aus gerundeten Werten gerechnet und auf 0,01 angegeben.
- PD: Die Jugend gilt als **vertreten** (Anhörung vor dem Beschluss), die verspätete Beteiligung steht im Beleg und kann J2 mindern (Nr. 12). Der Vollständigkeitsfaktor zählt nur Perspektiven, die in keiner Stufe gehört wurden.

## Durchgefallen, wenn
- PI-E aus „kein belegtes Defizit“ 1,00 setzt, obwohl die Quelle die Größe als nicht auswertbar bezeichnet;
- die Rundung nur bei PN-S oder uneinheitlich angewendet wird;
- die Jugend als fehlende Perspektive gezählt wird, obwohl sie vor dem Beschluss angehört wurde.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- PP prüft das Argument und fällt kein moralisches Urteil.

## Herkunft
Testlauf 22, 2026-12-01: Der Lauf meldete die drei Punkte als Regellücken (Rundung nur bei PN-S geregelt, „kein Defizit“ gegen „keine Daten“ bei PI, „fehlende Perspektive“ bei PD).
