# DEC 2026-12-18: Ab welcher Fehlerrate reicht die dünne Härtung nicht?

**Status:** entschieden (Yoka, 2026-12-18, Option A): Schwellen wie unten, Kalibrier- und Messlauf ab 2026-12-19, 10 Uhr. Die Schwellen stehen damit vor dem Messlauf fest und werden danach nicht angepasst.
**Anlass:** Grundsatzfrage vom 2026-12-18. **B** ist eine dünne Schicht aus Code (Harness, Wrapper, Renderer). **C** ist ein vollständiger Orchestrator. Regelstand: `edbb57e`.

## Ablauf

1. **Kalibrierlauf:** jede der 86 Varianten einmal. Er dient nur dazu, Fehler im Auswerter und unklare Soll-Felder zu finden. Seine Zahlen zählen nicht.
2. **Harness einfrieren.** Danach ändert sich kein Soll-Feld mehr.
3. **Messlauf:** jede Variante dreimal, 258 neue Läufe. Nur diese Zahlen entscheiden.

## Schwellen

Nicht jede Fehlerart spricht für C. Ein fehlender Block lässt sich mit wenig Code erzwingen, eine falsche Kette nicht. Ein falsches Urteil behebt weder B noch C, weil das Modell es fällt.

| Kategorie | B reicht | C wird nötig | Dazwischen |
|---|---|---|---|
| **Routing** | bis 5 % | über 10 % | B, dazu eine gezielte Code-Prüfung der betroffenen Fälle |
| **Kette** | bis 5 % | über 10 % | wie oben |
| **Pflichtblöcke, Verbotenes, Werte** | immer | nie | ab 5 % wird der Renderer und das Nachrechnen im Code vorgezogen |
| **Veto** | kein Fehler | nie allein | jeder Fehler wird einzeln geprüft; bis zur Code-Prüfung gilt kein PF-Ergebnis mit Veto-Frage ohne menschliche Kontrolle |
| **Verdikt** | bis 5 % | nie allein | über 10 %: PF-Ergebnisse stützen keine Aussage in Paper A ohne menschliche Nachprüfung |

Zusatzregel gegen Zufall: „C wird nötig“ gilt nur, wenn auch die Untergrenze des 95-%-Bereichs über 5 % liegt. Sonst wird nachgemessen, nicht umgebaut.

## Grenze

5 und 10 Prozent sind gesetzt, nicht hergeleitet. Sie sind eine Wertentscheidung darüber, wie viel Unzuverlässigkeit tragbar ist.

## Offen geblieben beim Ableiten

Golden Case 37 nennt C = 0,78. Nach `pf/system/output-contract.md` §4d Nr. 10 wird 0,775 auf 0,80 gerundet. Fall und Regel passen nicht zusammen. Wegen des eingefrorenen Regelstands ist nichts geändert, der Fall ist vom Harness ausgenommen.

## Nachtrag 2026-12-18: Ausführung über die Claude API

Yoka hat entschieden, Kalibrier- und Messlauf über die Claude API laufen zu lassen (`laufen --api`). Beide Läufe nehmen denselben Weg und dieselben Einstellungen. Damit entfällt die Bindung an den 19.12., 10 Uhr, sie galt nur dem Abo-Limit. Schwellen, Laufzahl und Regelstand bleiben unverändert. Ob die Regeldateien vorgeladen werden, entscheidet sich nach einem Probelauf zu den Kosten und vor dem Kalibrierlauf.

## Nachtrag 2026-12-18 (2): Kalibrierlauf ausgewertet, Hauptmessung über Claude Code

**Weg (Yoka):** Der Kalibrierlauf lief über die Claude API. Die Hauptmessung läuft komplett über Claude Code, verteilt auf Yokas Konto und das Konto der Co-Autorin. Das ersetzt den ersten Nachtrag, nach dem beide Läufe denselben Weg nehmen. Die Hauptmessung selbst mischt keine Wege. Ein Rest des API-Guthabens geht in eine Gegenprobe mit 29 Varianten, die getrennt ausgewiesen wird und nicht in die Fehlerrate eingeht. Laufzahl (3 × 86) und Schwellen bleiben.

**Kalibrierlauf, 86 Läufe:** Alle Abweichungen bei Routing, Kette, Verdikt und Veto ließen sich auf den Auswerter oder den Testfall zurückführen.

| Fall | Ursache | Korrektur |
|---|---|---|
| 18A, 73B2 | JSON nicht gefunden, weil der Bericht ganz im Codeblock stand oder doppelt kam | Auswerter sucht das Trace-Objekt selbst; doppelte Ausgabe zählt weiter als Fehler bei den Pflichtblöcken |
| 60A | Veto-Grund stand auf Deutsch da („Sperre“, „Sperrgrenze von 0,50“) | Auswerter erkennt die deutsche Form |
| 08 | Interner Lauf endet nach E0-FAIL, PS-U kann nicht laufen (`invariants.md` §2a) | zählt als nicht auswertbar statt als Kettenfehler |
| 12A | Vorfilter nicht entscheidbar, E1 wird nie erreicht (`invariants.md` §2a) | NICHT PRÜFBAR besteht auch |
| 04 | PF regelt nicht, ob `PP:KANT` ein Verdikt vergibt | Teilbefund ohne Verdikt besteht auch |
| 32B | Testfall älter als `pv.md` Nr. 9 (c), danach ist FALSE regelgerecht | FALSE besteht auch |
| 29A, 73A, 73B1, 73B2 | Testbedingung ließ Evidenzgrad oder Aktualität offen | Bedingung ergänzt, vier Läufe wiederholt |

**Grenze:** Die Korrekturen entstanden nach Sicht auf die Ergebnisse und machen den Test an fünf Stellen weiter. Deshalb zählt der Kalibrierlauf nicht zur Messung. Ab dem Merge sind Auswerter und Soll-Felder eingefroren. Fällt in der Hauptmessung ein weiterer Testfehler auf, steht er im Bericht und wird nicht still korrigiert.

**Nicht korrigiert, weil echte Abweichungen:** Kurzfassung mit mehr als vier Sätzen (9 Läufe), doppelte Ausgabe (73B2), S = 0,60 statt 0,65 (72).

## Nachtrag 2026-12-19: Ergebnis der Hauptmessung

258 von 258 Läufen gültig, Regelstand `edbb57e`, alle über Claude Code mit demselben Modell, kein technischer Ausfall. Auswerter und Soll-Felder sind seit `5f87fb6` unverändert.

| Kategorie | Läufe mit Fehler | Fehlerrate | 95-%-Bereich | Folge nach den Schwellen oben |
|---|---|---|---|---|
| Routing | 1 von 252 | 0,4 % | 0,1 % bis 2,2 % | B reicht |
| Kette | 5 von 90 | 5,6 % | 2,4 % bis 12,4 % | dazwischen: B und eine gezielte Code-Prüfung |
| Verdikt | 2 von 147 | 1,4 % | 0,4 % bis 4,8 % | B reicht |
| Veto | 0 von 72 | 0,0 % | 0,0 % bis 5,1 % | B reicht |
| Werte | 6 von 60 | 10,0 % | 4,7 % bis 20,1 % | Nachrechnen im Code vorziehen |
| Pflichtblöcke | 39 von 258 | 15,1 % | 11,3 % bis 20,0 % | Renderer vorziehen |
| Verbotenes | 0 von 227 | 0,0 % | 0,0 % bis 1,7 % | B reicht |

**Ergebnis nach den Schwellen:** C ist nicht nötig. Empfohlen ist B mit drei Teilen: Kettenlänge im Direktmodus im Code begrenzen, Werte im Code nachrechnen, Pflichtblöcke durch einen Renderer erzwingen. Ob B gebaut wird, entscheidet Yoka.

### Abweichungen im Einzelnen

- **Kette (57A, 67B, 70B zweimal, 72):** Immer lief ein Glied zu viel, nie fehlte eines. Alle fünf Fehler liegen in Direktmodi, dort sind es 5 von 27 Läufen (18,5 %, Bereich 8,2 % bis 36,7 %). Im Automatikmodus sind es 0 von 63.
  - In vier der fünf Läufe ist der Modus auf einen Teil begrenzt (`PV:J`, `PS:E6`, `PN:S`). `modes.md` §4 lässt die Kette im Direktmodus „aktiv“, §3 sagt „nur eine Kaskaden-Ebene“ oder „nur Evidenzbasis“. Ob die Kette auch nach einem begrenzten Modus läuft, ist nicht geregelt. PF legt das von Lauf zu Lauf verschieden aus.
  - Im fünften Lauf (57A) folgte auf `PS-U:JUSTICE` eine Prüfung des Entscheidungswegs. Diesen Auslöser nennt `psu-justice.md` nicht.
- **Verdikt (12B, 44B) und Routing (12B):** In 12B hielt PF mit einer Rückfrage an, weil „GEG-Novelle 2023“ auf zwei Gesetze passe (`invariants.md` §3b Nr. 6), zwei andere Läufe prüften durch. Dieser eine Lauf zählt bei Routing, Verdikt und Pflichtblöcken. In 44B fehlte ein Beleg für J, deshalb stand dort NICHT PRÜFBAR statt UNCERTAIN.
- **Werte (44A, 72, je dreimal):** In 72 stuft PF die Kernaussage K6 zweimal mit 0 statt 0,5 ein (S = 0,60 statt 0,65). Im dritten Lauf stimmt die Einstufung, aber PF zählt falsch zusammen: 5 × 1 und 3 × 0,5 sind 6,5 von 10, der Bericht nennt 7,5 (S = 0,75). In 44A weicht PF dreimal vom Sollwert 0,26 ab, weil es den Beleg nicht auf die behauptete Ursache bezieht. Das Verdikt in 44A blieb dabei jedes Mal richtig, Fall 72 vergibt keines. Nachrechnen im Code behebt also einen der sechs Läufe, die übrigen fünf sind Einstufungen.
- **Pflichtblöcke:** In 35 von 39 Läufen hat die Kurzfassung fünf oder sechs statt höchstens vier Sätze. Fall 73B2 gibt den Bericht in allen drei Läufen doppelt aus, einmal auch mit zu langer Kurzfassung.

### Grenzen

- Zehn Läufe (08, 21A, 22C, 30B) sagen nichts über die Kette, weil PF vorher regelgerecht ohne Befund endete. Die Harness-Regel dafür stand vor der Messung fest.
- Die Aufteilung nach Direkt- und Automatikmodus entstand nach Sicht auf die Daten. Die Schwellen gelten für die Kategorie als Ganzes. Für sich genommen läge der Direktmodus über der Grenze für C. Das spricht für die gezielte Code-Prüfung, nicht für einen Umbau: Die Zahl der Glieder im begrenzten Modus ist eine feste Regel, die eine dünne Schicht prüfen kann.
- Der 95-%-Bereich behandelt Läufe als unabhängig. Drei Läufe desselben Falls sind es nicht ganz, er ist eher zu schmal.
- Gemessen sind 52 von 77 Golden Cases, ohne Netzzugang und mit gestellten Testbedingungen.

### Gegenprobe über die Claude API (zählt nicht mit)

29 Läufe, jede dritte Variante: kein Fehler bei Routing, Kette, Verdikt, Veto, Werten und Verbotenem, 2 von 29 bei den Pflichtblöcken (Kurzfassung zu lang). Sie enthält von den vier Varianten mit Kettenfehlern keine und sagt deshalb nichts über den Direktmodus.
