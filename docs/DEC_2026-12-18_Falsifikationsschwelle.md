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
