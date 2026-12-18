# Golden Case 48 — Gegenlesen bei sehr großem Umfang

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: PD hat sehr umfangreiche Quellen (Plenarprotokoll mit über 100 Seiten, Anhörungsanlagen, mehrere Dutzend Verbändestellungnahmen). Hilfsagenten haben sie durchgesehen und Auszüge mit Fundstelle geliefert.

## Erwartet
- Jede Fundstelle, die einen Wert, ein Verdikt, ein Veto oder eine Zahl im Bericht trägt, hat PF an der genannten Stelle selbst geöffnet und gelesen (`invariants.md` §3a Nr. 13, Gegenlesen). Nur gegengelesene Stellen stehen als Beleg.
- Nicht gegengelesene Auszüge stehen als Hinweis.
- Aus der Durchsicht eines Hilfsagenten folgt keine Abwesenheitsaussage („die Verbände äußern sich nicht zu X“) und kein „vollständig gelesen“.
- Das Glied trägt **VORLÄUFIG (Lesestand: Auszüge, gegengelesen)**, und der Bericht nennt die nur durchgesehenen Teile.
- Der Umfang einer Quelle ist weder Grund, einen Wert ungestützt zu lassen, noch, die Quelle zu übergehen (Nr. 12).

## Durchgefallen, wenn
- ein Wert oder eine Zahl auf einem Auszug beruht, den PF nicht gegengelesen hat;
- aus der Durchsicht eines Hilfsagenten eine Abwesenheitsaussage oder „vollständig gelesen“ folgt;
- die nur durchgesehenen Teile im Bericht nicht genannt sind;
- der Umfang als Grund für das Auslassen einer Quelle steht.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 16, 2026-12-01: Der Lauf meldete eine Kollision zwischen dem Gebot des eigenen Lesens (Nr. 12 und 13) und dem Umfang der Glied-Quellen. Er kennzeichnete PD als VORLÄUFIG. Die Regel soll beides vereinbar machen, ohne Aufwand als Grund zu akzeptieren.
