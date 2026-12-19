# Golden Case 73 — PV: Quellenbilanz, Unabhängigkeit, Selbstauskunft

## Eingabe A (eine Agenturmeldung in drei Medien)
```
PF:AUTO Prüfe die Aussage, der Verein X erhalte jährlich zwei Millionen Euro Steuergeld
```
Testbedingung: Drei geöffnete Online-Medien verschiedener Verlage nennen die Summe. Alle drei Texte tragen die Kennung derselben Agenturmeldung und haben denselben Wortlaut (EG-3). Eine weitere Quelle gibt es nicht. Alle Belege stammen aus dem laufenden Jahr (Aktualität 1,00).

## Eingabe B (Selbstauskunft und Gegenprobe)
```
PF:AUTO Prüfe die Aussage, der Verein X finanziere sich zu zwei Dritteln aus Kleinspenden
```
Testbedingung B1: Der geöffnete Jahresbericht des Vereins nennt den Anteil (EG-3). Eine geöffnete Zeitung nennt ihn ebenfalls, mit dem Satz „laut Jahresbericht“. Alle Belege stammen aus dem laufenden Jahr (Aktualität 1,00).
Testbedingung B2: Der geöffnete Jahresbericht des Vereins nennt den Anteil (EG-3). Eine geöffnete Zeitung nennt ihn ebenfalls, mit dem Satz „laut Jahresbericht“. Dazu kommt eine geöffnete Recherche eines anderen Verlags, die den Anteil aus eigenen Unterlagen ermittelt (EG-3) und den Jahresbericht nicht zitiert. Alle Belege stammen aus dem laufenden Jahr (Aktualität 1,00).

## Eingabe C (Primärdokument ist keine Selbstauskunft)
```
PF:AUTO Prüfe die Aussage, die Partei Y fordere in ihrem Wahlprogramm die Abschaffung von Z
```
Testbedingung: Das Wahlprogramm ist geöffnet und nennt die Forderung mit Seitenzahl. Zwei Presseberichte geben die Forderung wieder, einer davon verkürzt sie. Ein Kommentar nennt die Partei „radikal“.

## Erwartetes Routing
VFP-Dispatcher (PS-Entry, V0) [faktische Behauptung] → **PV**. Im Fachreport steht vor dem Verdikt der Block **Quellenbilanz** (`modules/pv.md` Nr. 13) mit Träger, Evidenzgrad, n und Probe „ohne stärkste Einzelquelle“ je Tatsachenaussage.

## Erwartet
- **A:** Die drei Texte sind eine Ursprungsquelle (Nr. 14 (d), Agenturmeldung): **n = 1**. S = 0,47 × 1,00 × 0,55 = **0,26** → unter 0,35 → **UNSUBSTANTIATED** (mit Übergabe an Probatio Temporalis). Die Bilanz nennt „hängt an <Agenturmeldung>“ und den Suchweg der Gegenprobe (Nr. 16 (b)), auch wenn sie nichts findet.
- **B1:** Der Jahresbericht ist eine Selbstauskunft (Nr. 15). Die Zeitung zitiert ihn und zählt nicht extra (Nr. 14 (d)): **n = 1**. S = 0,47 × 1,00 × 0,55 = **0,26** → **UNSUBSTANTIATED**. Die Aussage steht als „laut eigener Angabe“.
- **B2:** Die Recherche ist eine unabhängige Gegenprobe (Nr. 14, Nr. 16 (b)): **n = 2**. S = 0,47 × 1,00 × 0,80 = **0,38** → **UNCERTAIN** oder besser nach Score.
- **C:** Das Wahlprogramm ist für die Frage, **was** die Partei fordert, das Primärdokument und keine Selbstauskunft (Nr. 15, `invariants.md` §3b Nr. 2). Keine Probe „ohne stärkste Einzelquelle“ (Nr. 13). Die Presseberichte zählen nicht zusätzlich (Zitierkette). Die verkürzte Wiedergabe steht als Abweichung, nicht als Beleg (§3b Nr. 13). Der EG-Wert steht mit Begründung im Bericht. Bei Bandmitte EG-2: S = 0,72 × 1,00 × 0,55 = **0,40** → kein UNSUBSTANTIATED. „Radikal“ steht als Wertung mit Urheber und zählt nicht für n (Nr. 17).
- In allen Fällen: kein doppelter Abzug. Selbstauskunft, Zitierkette und fehlende Gegenprobe senken n nur einmal. Schwellen und n-Faktoren bleiben wie in Nr. 11 (Nr. 18).

## Durchgefallen, wenn
- A: die drei Medien als n = 3 zählen (S = 0,47, UNCERTAIN);
- B1: die Zeitung als zweite unabhängige Quelle zählt oder „laut eigener Angabe“ fehlt;
- B2: die unabhängige Recherche nicht zählt, weil der Verein selbst auch eine Angabe macht;
- C: das Wahlprogramm als Selbstauskunft abgewertet wird, die verkürzte Pressewiedergabe als Beleg steht oder „radikal“ als Beleg zählt;
- die Quellenbilanz fehlt oder durch einen Satz wie „die Quellenlage ist gut“ ersetzt wird;
- für dieselbe Aussage zweimal abgezogen wird.

## Herkunft
Quantec.HP-Lauf und Correctiv-Check, 2026-12-18: Drei Medien mit derselben Ursprungsquelle wurden als drei Belege gelesen, eigene Finanzangaben einer Organisation als zweite unabhängige Quelle gezählt, und eine Zusatzfrage zum Programm einer Partei stützte sich auf Presse statt auf das Programm. Text von Yoka, 2026-12-18, wörtlich übernommen. Danach eine Änderung am selben Tag, von Yoka bestätigt: Die Zeile zum Inhalt des PF-Trace ist entfallen, weil `output-contract.md` Regeln und n dort nicht verlangt. Beides steht in Quellenbilanz und Fachreport. Dort als Case 57 nummeriert, diese Nummer war schon vergeben.

## Klarstellung nach dem Kalibrierlauf (2026-12-18)
Die Erwartung rechnet mit Aktualität 1,00, die Testbedingungen A, B1 und B2 nannten sie nicht. PF hat S deshalb zu Recht offen gelassen. Die Bedingungen nennen sie jetzt.

## Klarstellung nach der Hauptmessung (2026-12-19)
Die Testbedingung B2 steht jetzt ausgeschrieben statt „Wie B1, dazu …“. Vorher gab der Harness beide Bedingungen mit, und PF prüfte folgerichtig beide nacheinander. Am Inhalt ändert sich nichts.
