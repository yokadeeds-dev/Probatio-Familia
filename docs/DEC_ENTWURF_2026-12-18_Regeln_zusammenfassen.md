# DEC-Entwurf 2026-12-18: Einzelregeln zu Prinzipien zusammenfassen

**Status:** ENTWURF, nicht in Kraft. Entscheidung offen (Yoka). An der Runtime ist nichts geändert.
**Anlass:** Architekturbericht, Punkt 7.

## Ausgangslage

Viele PF-Regeln sind einzeln aus Testläufen entstanden und hintereinander angefügt. `pf/CLAUDE.md`, `pf/system/` und `pf/modules/` haben zusammen rund 21.700 Wörter (gezählt am 18.12.2026, vor Punkt 4). Rund hundert Vermerke wie „Regellücke aus Testlauf 12“ stehen mitten im Regeltext, das sind etwa 900 Wörter.

Die Herkunftsvermerke sind also nicht das Hauptproblem. Schwerer wiegt, dass derselbe Gedanke an mehreren Stellen steht. Die Rundung auf 0,05 regeln zum Beispiel `output-contract.md` §4b Nr. 2, der Kopf von §4d sowie §4d Nr. 10 und 13.

## Vorschlag für die Prinzipien

| Prinzip | Fasst zusammen |
|---|---|
| **1. Erst lesen, dann urteilen** | `invariants.md` §3a, `pv.md` Nr. 7 |
| **2. Fehlendes wird benannt, nie geschätzt** (`?`, zweifache Rechnung) | `output-contract.md` §4a, §4b Nr. 4 und 5, §4d Nr. 7, 11 und 17 |
| **3. Erst die Liste, dann die Zählung** | `output-contract.md` §4d Nr. 1, 2, 9, 14 und 16 |
| **4. Einmal runden, am Ende** | `output-contract.md` §4b Nr. 2, §4d Nr. 8, 10, 13 und 18 |
| **5. Jede Herkunft zählt einmal** | `pv.md` Nr. 11, 14, 15 und 18 |
| **6. Kein Glied verschwindet still** | `chaining-rules.md` §1a Nr. 1 und 8, §2a |

## Optionen

| | Inhalt | Vorteil | Nachteil |
|---|---|---|---|
| **A** | Alles bleibt, wie es ist | kein Risiko | jede neue Regel macht das Werk unübersichtlicher |
| **B** | Schrittweise: Prinzip voran, Einzelregeln darunter als Anwendungsfälle, Doppeltes streichen, Herkunft in eine eigene Datei | Sinn bleibt, jeder Schritt einzeln prüfbar und umkehrbar | dauert mehrere Pull Requests |
| **C** | Regelwerk neu schreiben, nur Prinzipien | am kürzesten | hohes Risiko, dass mühsam geschlossene Lücken wieder aufgehen |

## Empfehlung: B

1. **Ein Abschnitt je Pull Request.** Start mit `output-contract.md` §4d, dort liegen die meisten Überschneidungen.
2. **Keine Bedeutung ändern.** Gewichte, Schwellen, Verdikte und Vetos bleiben. Was inhaltlich anders würde, bekommt eine eigene Entscheidung.
3. **Nummern bleiben gültig.** Andere Dateien und Golden Cases verweisen darauf. Entfällt eine Regel, steht an ihrer Nummer der Verweis auf das Prinzip.
4. **Vorher und nachher testen.** Die Golden Cases, die den Abschnitt berühren, laufen mit beiden Fassungen. Bei abweichendem Verdikt wird nicht gemergt, bis die Ursache klar ist.
5. **Herkunft bewahren** in `docs/PF_REGELHERKUNFT.md`, mit Nummer, Datum und Anlass.

Wird auch Punkt 5 oder 6 angenommen, sollten diese Änderungen zuerst kommen. Sonst wird derselbe Text zweimal umgebaut.
