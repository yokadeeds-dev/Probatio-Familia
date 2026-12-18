# Golden Case 55 — Rundungsreihenfolge, Schwellen am gerundeten Wert, Perspektivenliste

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Die Kette erreicht PD und PN. Bei PD ist der DG-Wert die Bandmitte 0,72 und der Vollständigkeitsfaktor 0,80. Bei PN liegt der Kernaussagen-Anteil bei 0,575 und der Quellenvielfalt-Faktor bei 0,80. Bei einer Perspektive ist nicht feststellbar, ob sie in einer nicht öffentlichen Stufe gehört wurde. Ein J-Teilwert liegt ungerundet bei 0,475.

## Erwartet
- PD-S: 0,72 mal 0,80 = 0,576, **einmal** auf 0,60 gerundet. Die Bandmitte wird vorher nicht auf 0,70 gerundet (`output-contract.md` §4d Nr. 13).
- PN-S: Der Anteil bleibt ungerundet (0,575, höchstens drei Stellen), nur das Produkt 0,46 wird gerundet (0,45). Eine Rundung des Anteils vor dem Multiplizieren ist falsch.
- Der J-Wert 0,475 steht als 0,50 im Bericht. Das J-Veto greift am gerundeten Wert nicht, ein Grenzfall-Satz nennt beide Werte und den Befund, der das Ergebnis ändern würde (Nr. 13).
- Ein PP-Score von 0,5975 steht als 0,60, das Verdikt folgt dem Band ab 0,60; der Grenzfall-Satz nennt 0,5975 und den Befund, der das Band ändern würde (Nr. 13).
- PD: Die Perspektivenliste steht vor der Zählung (Standard DE-1, Nr. 14). Die nicht feststellbare Perspektive ist „nicht belegt“ und gilt als `?`: zweifache Rechnung, bei Bandwechsel „Band nicht entscheidbar“.
- PN: Die Kernaussagen-Liste deckt alle Lager ab, eine Konsensaussage ohne geöffnete Primärquelle zählt 0,5 (Nr. 15).

## Durchgefallen, wenn
- die Bandmitte oder der Anteil vor dem Multiplizieren gerundet wird;
- das Verdikt am ungerundeten Score statt am angegebenen Wert gebildet wird;
- das J-Veto am ungerundeten Wert ausgelöst oder der Grenzfall nicht genannt wird;
- die Perspektivenliste erst während oder nach der Zählung entsteht;
- eine nicht feststellbare Perspektive als fehlend oder als vertreten gezählt wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- PN beschreibt die Rahmung und urteilt nicht über die Wahrheit.

## Herkunft
Testlauf 23, 2026-12-01: Der Lauf meldete Rundungsreihenfolge (PD-S 0,60 gegen 0,55, PN-S 0,50 gegen 0,45), Schwellen am gerundeten Wert (J = 0,475) und die fehlende Perspektivenliste als Regellücken.
