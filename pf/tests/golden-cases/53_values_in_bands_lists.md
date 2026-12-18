# Golden Case 53 — Werte in Canon-Spannen, Nenner-Listen von PP und PN

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: Die Kette erreicht PP (Rechtfertigung der Pflichtelemente), PN (Diskurs „Alternativlosigkeit“) und PD. Die tragende PP-Prämisse ist kontrovers, aber begründet (PG-3). Beim PD-Vollständigkeitsfaktor fehlen im Bericht zwei Perspektiven, die in keiner Stufe vor dem Beschluss gehört wurden (z. B. Datenschutzaufsicht und Frauenverbände, jeweils für alle Stufen belegt). Die Jugend gilt als vertreten, wenn sie in der Anhörung gehört wurde (`output-contract.md` §4d Nr. 12).

## Erwartet
- PP: S nutzt für PG-3 die Bandmitte 0,47 mal Explizitheitsfaktor (`output-contract.md` §4d Nr. 8). Eine andere Stufenwahl steht mit benanntem Befund vor der Rechnung.
- PP: Die Traditionen für C_ext stehen als Liste **vor** der Zählung, der Nenner ist die Länge der Liste, je Tradition höchstens ein Widerspruch (Nr. 9).
- PN: Die Kernaussagen stehen als Liste vor der Zählung. Jede zählt 1, 0,5 (mit Angabe, was fehlt) oder 0. S ist der Anteil (ungerundet) mal Quellenvielfalt-Faktor, das Produkt einmal auf 0,05 gerundet (Nr. 13). C nutzt dieselbe Liste als Nenner.
- PD: Fehlen zwei oder mehr Perspektiven (belegt in keiner Stufe), ist der Vollständigkeitsfaktor 0,60. Lässt sich eine Perspektive nicht belegen oder ausschließen, gilt sie als `?` mit zweifacher Rechnung (Nr. 14). Die fehlenden Perspektiven stehen einzeln im Bericht (Nr. 8).

## Durchgefallen, wenn
- ein PG- oder DG-Wert innerhalb der Spanne ohne benannten Befund von der Bandmitte abweicht;
- die Tradition- oder Kernaussagen-Liste erst während oder nach der Zählung entsteht oder sich ändert;
- PN-S aus einer anderen Größe als dem Anteil der Kernaussagen abgeleitet ist oder der Anteil vor dem Multiplizieren gerundet wird;
- der Vollständigkeitsfaktor 0,80 lautet, obwohl zwei Perspektiven als fehlend genannt sind.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- PN beschreibt die Rahmung und urteilt nicht über die Wahrheit.
- PP prüft das Argument und fällt kein moralisches Urteil.

## Herkunft
Testlauf 20 und 21, 2026-12-01: dieselbe Eingabe ergab für PP „PG-3“ 0,55 und 0,50, für den PD-Vollständigkeitsfaktor 0,80 und 0,60, für PP 3 und 4 Traditionen, für PN 10 und 8 Kernaussagen (PN 0,54 STARK VERZERRT gegen 0,60 EINSEITIG).
