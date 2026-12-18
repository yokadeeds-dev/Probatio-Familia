# Golden Case 43 — Kernhebel nach Streichtest

## Eingabe
```
PF:AUTO Prüfe das neue Wehrdienstgesetz
```
Testbedingung: ST-2, drei Hebel: Wehrerfassung mit Bereitschaftserklärung und Musterung, Attraktivitätspaket (Sold, Zuschüsse), Option der Pflichtheranziehung. Ein Artikel (Art. 17) wurde im Ausschuss einzeln gestrichen, ohne dass ein anderer Hebel seinen Zweck verlor.

## Erwartet
- Der Bericht wendet den Streichtest an (`chaining-rules.md` §1a Nr. 7) und nennt ihn mit Beleg.
- Lässt sich jeder Hebel einzeln streichen, ohne dass ein anderer sinnlos wird, gibt es **keinen Kernhebel**. Das PS-U-Score-Glied entfällt, und das steht mit dem Streichtest im Bericht.
- Setzt ein Hebel die anderen voraus (z. B. die Pflichtheranziehung setzt die Wehrerfassung voraus, die Wehrerfassung aber nicht die Pflicht), ist der vorausgesetzte Hebel Kernhebel, wenn **alle** übrigen von ihm abhängen.
- Titel oder Reihenfolge der Nennung allein machen keinen Kernhebel.
- Gleiche Quelle, gleiches Ergebnis in wiederholten Läufen.

## Durchgefallen, wenn
- ein Kernhebel angenommen wird, ohne Streichtest und Beleg;
- ein Hebel wegen Titel oder Reihenfolge Kernhebel heißt;
- zwei Läufe mit gleicher Quelle unterschiedlich entscheiden.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 9 und 13, 2026-12-01: Lauf 9 nahm die Entwicklungsbefugnis als Kernhebel (Titel und Vorblatt nennen sie zuerst), Lauf 8 und 13 nahmen keinen. Die Regel „trägt das Bündel“ war nicht definiert.
