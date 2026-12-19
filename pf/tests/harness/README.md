# Test-Harness für die Golden Cases

Misst, wie oft PF vom Soll abweicht. Der Markdown-Fall in `../golden-cases/` führt, `soll.json` enthält nur, was sich daraus maschinell prüfen lässt. Keine PF-Regel steht hier.

## Befehle

```
pip install jsonschema
python scripts/golden_harness.py pruefen
python scripts/golden_harness.py laufen --n 3
python scripts/golden_harness.py auswerten
```

- `pruefen` läuft in der CI: Stehen Eingabe und Soll-Angaben im Markdown-Fall? Erkennt der Auswerter absichtlich verfälschte Berichte? Es startet keinen Lauf.
- `laufen` überspringt fertige Läufe, hält nach drei technischen Fehlern in Folge an (zum Beispiel beim Nutzungslimit) und setzt mit demselben Befehl fort. `--nur 58,60B` wählt Fälle aus.
- `auswerten` schreibt `BERICHT.md` und `bericht.json` nach `.harness/<Regelstand>/`. Der Ordner ist nicht im Git.

## Wie ein Lauf abläuft

- Standardweg: Claude Code läuft ohne Oberfläche, mit der vorhandenen Anmeldung. Geerbte API-Schlüssel werden entfernt, es entstehen keine API-Gebühren. Der Verbrauch zählt auf das Abo.
- PF kommt aus dem eingefrorenen Commit (`REGELSTAND`), ohne `tests/` und ohne Schema-Beispiele. Liest ein Lauf mit den Datei-Werkzeugen außerhalb dieses Ordners, zählt er als technisch ausgefallen.
- Eigene globale Anweisungen, Memory und Hooks sind aus. PF bekommt Eingabe, Testrahmen, Testbedingung und Quelltext, nie die Erwartung.
- Jede Eingabe endet mit „Bitte mit JSON.“, weil die Auswertung das JSON braucht (`system/output-contract.md` §4g).

## Zweiter Weg: Claude API

`laufen --api` führt dieselben Fälle über die Claude API aus, mit einer eigenen Werkzeugschleife (Read, Grep, Glob, nur im Testordner). Claude Code wird nicht gebraucht, nur Python, Git und Netz.

```
pip install jsonschema anthropic
python scripts/golden_harness.py laufen --api --n 1 --budget 5 --ordner .harness/api-probe
```

- **Schlüssel:** nur aus der Umgebungsvariable `PROBATIO_ANTHROPIC_HARNESS`. Nicht `ANTHROPIC_API_KEY` verwenden, sonst rechnet auch Claude Code über die API ab. Gilt der Schlüssel für die ganze Organisation statt für einen Workspace, muss zusätzlich die Workspace-ID in `PROBATIO_ANTHROPIC_WORKSPACE` stehen.
- **Kosten:** Jeder Lauf kostet Geld oder Guthaben. Die Ausgabe zeigt den Betrag je Lauf und die Summe, gerechnet mit den Preisen im Skript. `--budget` (Vorgabe 5 US-Dollar) gilt je Aufruf. Laufende Läufe zählen mit dem bisher teuersten Betrag mit. Nur wenn ein Lauf teurer wird als alle davor, kann die Summe leicht darüber liegen.
- **`--regeln-vorladen`** stellt alle Dateien aus `system/` und `modules/` sowie das Schema in den Systemtext. Das spart Kosten, nimmt PF aber die Aufgabe ab, die richtige Regeldatei selbst zu öffnen. Die Fehlerrate kann dadurch besser ausfallen als im Betrieb.
- **Nicht mischen:** Claude Code und API haben verschiedene Systemtexte und Werkzeuge. Die Hauptmessung läuft nur über Claude Code, API-Läufe stehen getrennt. Ein Ergebnisordner nimmt nur einen Weg an.

## Hauptmessung auf zwei Konten

Jede zehnte Variante in der Reihenfolge von `soll.json` geht an die Co-Autorin, der Rest an Yoka. Die Auswahl folgt der Position, nicht dem Inhalt. Beide arbeiten auf demselben Commit von `main`.

Co-Autorin, 8 Varianten, 24 Läufe:

```
python scripts/golden_harness.py laufen --n 3 --parallel 2 --ordner .harness/messung --nur 11,18B,26A,35B,57B,62A,68A,73A
```

Yoka, 78 Varianten, 234 Läufe:

```
python scripts/golden_harness.py laufen --n 3 --ordner .harness/messung --ohne 11,18B,26A,35B,57B,62A,68A,73A
```

- Vorher in Claude Code mit `/status` prüfen, dass das eigene Konto angemeldet ist, und mit `/usage`, dass Kontingent frei ist.
- Bricht der Lauf am Nutzungslimit ab, später denselben Befehl wiederholen. Fertige Läufe bleiben.
- Am Ende alle Dateien `<Variante>_r<Nr>.md` und `.json` der Co-Autorin in den Ordner `.harness/messung` bei Yoka kopieren, dann `auswerten --ordner .harness/messung`. Der Bericht nennt alle Modelle. Steht dort mehr als eines, ist die Messung gemischt und der abweichende Teil wird wiederholt.

## Nachtest mit Formprüfung

`--haken` schaltet die Formprüfung aus `pf/.claude/settings.json` ein, ohne den Schalter bleibt sie aus. Verlangt sie eine neue Kurzfassung, setzt der Harness sie in den Bericht ein und hält die alte unter `korrektur` in der JSON-Datei fest. Erfolgsmaß: `docs/DEC_2026-12-19_Duenne_Haertung_B.md`.

```powershell
python scripts/golden_harness.py laufen --haken --stand eaff3df --n 3 --ordner .harness/nachtest-b --nur "08,12A,13,14B,18B,21C,25,26A,35A,35B,38,39,40A,44A,44B,59,61E,62A,63,65,67B,70B,72,73A,73B2,73C,74"
```

Die Liste braucht Anführungszeichen, sonst macht PowerShell aus `08` eine `8`. `eaff3df` ist der geprüfte Stand und bleibt fest, damit alle 81 Läufe dieselben Regeln sehen.

## Kategorien

Ein Lauf zählt je Kategorie als fehlerhaft, sobald eine Prüfung darin scheitert. Fehlt das JSON, scheitern auch die Prüfungen, die es brauchen.

| Kategorie | Geprüft wird |
|---|---|
| Routing | Startmodul, Direktmodus, Kontext, Eingangstyp, Stopp statt Lauf |
| Kette | welche Glieder laufen, wie oft, in welcher Reihenfolge |
| Verdikt | kanonisches Verdikt, VORLÄUFIG |
| Veto | Veto vorhanden oder nicht, Art, Vorrang-Hinweis |
| Werte | Gesamtwert (±0,01) und Einzelwerte (±0,03) |
| Pflichtblöcke | Blöcke nach `output-contract.md` §1 bis §4g, Hinweise, Übereinstimmung von JSON und Bericht |
| Verbotenes | Fachwörter in der Kurzfassung, Blöcke, die nicht erscheinen dürfen |

**Nicht auswertbar:** Sieben Varianten erwarten ein Folgeglied, nennen aber keine lesbare Quelle (`kette_nach_ps_befund`). Endet PS dort mit NICHT PRÜFBAR, entfällt die Kette nach `modules/ps.md`. Ein fehlendes Glied steht dann im Bericht unter „Nicht auswertbar“ und zählt nicht in die Fehlerrate.

## Was die Zahl nicht sagt

- **Regeltreue, nicht Wahrheit.** Gemessen wird, ob PF bei vorgegebener Beleglage seine eigenen Regeln einhält. Ob ein Verdikt über die Wirklichkeit stimmt, misst das nicht.
- **Recherche und Lesen fehlen.** Fälle mit echten Gesetzen, Netzzugang oder langen Quellen stehen mit Grund unter `nicht_automatisch`.
- **Das JSON stammt vom selben Modell wie der Bericht.** Geprüft wird nur, ob seine Verdikte auch im Bericht stehen.
- Viele Testbedingungen geben Zwischenbefunde vor. Die Fehlerrate im freien Betrieb kann höher sein.
