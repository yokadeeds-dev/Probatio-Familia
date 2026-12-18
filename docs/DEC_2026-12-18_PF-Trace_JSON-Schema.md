# DEC 2026-12-18: JSON-Schema für PF-Trace und Verdikt

**Status:** Umsetzung von Yoka beauftragt (Architekturbericht, Punkt 4, „nach Empfehlung“). Gilt mit dem Merge.

## Entscheidung

- `pf/schema/pf-trace.schema.json` beschreibt Lauf, Quelle, Glieder, Verdikte, Vetos und Fremdanweisungen maschinenlesbar.
- PF gibt das JSON **nur auf Wunsch** aus (`pf/system/output-contract.md` §4g). Der Prosabericht bleibt führend und unverändert.
- `scripts/check_trace_schema.py` prüft das Schema, gültige und absichtlich falsche Beispiele und ob die Verdikte im Schema denen der Moduldateien entsprechen. Die Prüfung läuft in GitHub bei jedem Pull Request.

## Warum auf Wunsch

Ein Block in jedem Bericht würde jede Ausgabe länger und schwerer lesbar machen. Bisher wertet auch kein Programm die Berichte aus. Wird das später gebraucht, reicht eine Änderung in §4g.

## Grenzen

- Das Schema prüft Form und Wortschatz. Wertebänder sind bewusst nicht abgebildet, weil Sonderregeln (n-Faktor, Vetos, UNSUBSTANTIATED) Vorrang haben und eine zweite Rechenlogik vom Regeltext abweichen könnte.
- Gewichte, Schwellen, Vetos, Verdikte und Kanon sind unverändert.

## Testlauf 2026-12-18

Zwei Läufe mit „Bitte mit JSON“ (`PV:PLAIN` wie Case 77 und `PF:AUTO` mit der Eingabe aus Case 74): Beide JSON-Blöcke sind gültig nach Schema und stimmen in Modulen, Verdikten und Zeile „Lauf“ mit dem Prosabericht überein.
