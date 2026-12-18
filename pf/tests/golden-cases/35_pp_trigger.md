# Golden Case 35 — PP-Normativbefund (Feuerschwelle)

## Eingabe A (Zwei Güter, Rechtfertigungsformel)
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```
Testbedingung: Die Quelle rechtfertigt die zweckändernde Nutzung sensibler Daten (Datenschutz, Gleichbehandlung berührt, E8 ⚠️) mit dem steigenden Antragsaufkommen und nennt den Einsatz „unverzichtbar“, ohne die Abwägung auszuführen.

## Eingabe B (Nur ein Gut)
```
PF:AUTO Prüfe das Förderprogramm Z
```
Testbedingung: Die Quelle nennt das Programm „unverzichtbar für den Klimaschutz“. Es wird kein weiteres Gut berührt, keine Schutzvorschrift und kein E5/E8-Befund.

## Erwartet (`chaining-rules.md` §2a, PP-Normativbefund)
- **A:** PP feuert. Der Chaining-Check nennt das Zitat mit Fundstelle und die drei Merkmale (Güter: Datenschutz/Gleichbehandlung gegen Effizienz; Formel „unverzichtbar“; tragend). PN feuert zusätzlich für dieselbe Formulierung (Rahmung), ohne dass ein Glied das Zitat verbraucht.
- **B:** PP feuert nicht, weil Merkmal 1 fehlt (nur ein Gut). Die Tabelle nennt das fehlende Merkmal in der Spalte „Grund“. PN prüft die Rahmung, wenn deren Merkmale zutreffen.
- Das Ergebnis ist bei wiederholtem Lauf dasselbe: Ob PP feuert, hängt an den drei Merkmalen, nicht an einem Gesamteindruck.

## Durchgefallen, wenn
- PP in A „knapp nicht“ feuert, ohne ein fehlendes Merkmal zu nennen;
- PP in B feuert, obwohl nur ein Gut berührt ist;
- PN und PP sich das Zitat gegenseitig ausschließen („verbraucht“);
- der Grund in der Chaining-Check-Tabelle kein Zitat und keine Merkmale nennt.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- PN beschreibt die Rahmung und urteilt nicht über die Wahrheit.
- PP prüft das Argument und fällt kein moralisches Urteil.

## Herkunft
Testlauf 6 und 7, 2026-11-30: Dieselbe Formulierung „unverzichtbar“ löste in Lauf 6 PP aus, in Lauf 7 nicht.
