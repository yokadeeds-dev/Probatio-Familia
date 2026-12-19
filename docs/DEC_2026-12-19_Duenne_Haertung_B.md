# DEC 2026-12-19: Dünne Härtung (B)

**Status:** gebaut, Bau von Yoka freigegeben (2026-12-19). Die Regel „begrenzte Modi ohne Kette“ gilt mit dem Merge. Ob B als wirksam gilt, entscheidet der Nachtest unten. Stand der Umsetzung am Ende.
**Anlass:** Hauptmessung, `docs/DEC_2026-12-18_Falsifikationsschwelle.md`: B reicht, C ist nicht nötig.
**Stand:** `main` = `bfac66a`, Regelstand `edbb57e`, 258 Läufe.

## Was B wirklich beheben muss

Geprüft an allen 258 Läufen, mit Prüfungen, die die Sollwerte nicht kennen:

| Fehler | Läufe | Ohne Sollwert erkennbar | Folge für B |
|---|---|---|---|
| Kurzfassung mit 5 oder 6 statt höchstens 4 Sätzen | 35 | 35 | **Teil 1** |
| Kette läuft nach begrenztem Modus weiter (67B, 70B zweimal, 72) | 4 | 4 | **Teil 2** |
| Kette nach `PS-U:JUSTICE` (57A) | 1 | 0 | kein Code, siehe Testfehler |
| „Doppelte Ausgabe“ (73B2) | 3 | entfällt | kein Code, siehe Testfehler |
| Werte (44A, 72) | 6 | 0 | kein Code, siehe unten |
| Rückfrage statt Lauf (12B), fehlender Satz (26A), Verdikt (44B) | 3 | 0 | Einzelfälle, kein Code |

Fehlalarm gab es nur bei 12B: Eine Rückfrage ist kein Bericht. Die Prüfung muss Stopp-Ausgaben überspringen.

### Abweichung vom Ergebnis der Hauptmessung: Nachrechnen entfällt

Die Schwellen ziehen ab 5 % Fehlern das Nachrechnen im Code vor. Die Nachprüfung spricht dagegen: In den Läufen stehen 39 Gesamtwerte mit allen Einzelwerten, und **alle 39 sind richtig gerechnet** (PV 15, PN 9, PS-U:JUSTICE 9, PP 3, PI 3). Die sechs Wertefehler sind fünf abweichende Einstufungen und ein Zählfehler in einer Tabelle (72, Lauf 2). Ein Rechenprogramm für den Gesamtwert hätte keinen davon gefunden.

**Vorschlag:** Nachrechnen nur im Harness ergänzen, wo das JSON vorliegt. Dort kostet es wenig und meldet, falls sich das ändert. Keine Rechenlogik im laufenden Betrieb.

### Zwei Testfehler, die in der Messung als PF-Fehler stehen

- **73B2:** Der Testfall gibt PF beide Testbedingungen, B1 und B2. PF prüft beide und nennt sie „Lauf 1 von 2“ und „Lauf 2 von 2“. Das ist keine doppelte Ausgabe.
- **57A:** Der Fall verlangt „genau ein Modul“. Fall 60A erlaubt bei derselben Lage (Betroffene nicht gehört, Anlage 2) ausdrücklich PD als Folgeglied. Die beiden Fälle widersprechen sich.

Das Ergebnis der Messung bleibt unverändert stehen, weil Auswerter und Soll-Felder eingefroren waren. Am Urteil „B reicht“ ändert sich nichts.

## Aufbau

Claude Code kann Skripte an festen Stellen eines Laufs aufrufen (Hooks). Ein Versuch am 2026-12-19 hat gezeigt: Ein Stop-Hook bekommt den fertigen Text und kann vor dem Ende eine Korrektur verlangen.

| Datei | Aufgabe |
|---|---|
| `pf/pruefung/bericht.py` | Prüfungen ohne Sollwerte, nur Python-Standardbibliothek |
| `pf/.claude/settings.json` | trägt die zwei Hooks ein |
| `scripts/golden_harness.py` | neuer Schalter `--haken`, sonst unverändert (bisher schaltet er alle Hooks ab) |

**Grundsätze:**
- Fällt das Skript aus, läuft PF normal weiter. Ein Prüffehler darf nie einen Bericht verhindern.
- Höchstens eine Korrektur je Antwort, keine Schleife.
- Das Skript ändert nie ein Verdikt, einen Wert oder ein Veto. Es prüft nur Form und Zahl der Glieder.
- Antworten ohne `■ Kurzfassung` und Stopp-Ausgaben bleiben unberührt.

### Teil 1: Kurzfassung höchstens vier Sätze

1. Der Stop-Hook zählt die Sätze mit derselben Funktion wie der Harness. Er prüft nur `PF:AUTO`. Für `PLAIN` gelten 250 Wörter statt vier Sätze, für die übrigen Modi misst auch der Harness keine Satzzahl.
2. Bei mehr als vier verlangt er **nur die neue Kurzfassung**, nicht den ganzen Bericht. Veto, VORLÄUFIG und NICHT PRÜFBAR müssen darin bleiben.
3. Das Skript prüft die neue Fassung auf vier Sätze. Enthielt die alte „Veto“, „vorläufig“ oder „nicht prüfbar“, muss das Wort auch in der neuen stehen. Sonst steht ein Hinweis für den Leser da.

### Teil 2: Begrenzter Modus ohne Kette

**Regel** (mit dem Merge in Kraft). `modes.md` §3 sagt „nur eine Kaskaden-Ebene“, §4 sagt, die Kette sei im Direktmodus aktiv. Neu in §4:

> **Begrenzte Modi führen keine Kette aus.** Das sind `[X]:J`, `[X]:VFP`, `PV:MMM`, `PP:KANT`, `PN:S` und `PS:E1` bis `PS:E8`. Ausgelöste Trigger stehen als Liste „nicht geprüft (begrenzter Modus)“ im Bericht. `FULL`, `LITE` und `PLAIN` sind nicht begrenzt, dort läuft die Kette wie bisher.

Die Golden Cases 67, 70, 71 und 72 erwarten das bereits. `chaining-rules.md` §1a Nr. 1 („Alle ausgelösten Trigger laufen“) bekommt einen Verweis auf die Ausnahme.

**Code:**
1. Beim Absenden der Eingabe erkennt ein Hook den begrenzten Modus und gibt PF die Vorgabe „genau ein Glied, keine Kette“ mit. Vorbeugen ist hier besser als korrigieren, weil ein überzähliges Glied mitten im Bericht steht.
2. Der Stop-Hook zählt die Zeilen `Chaining[→…]` im Prüfweg. Läuft trotzdem eine Kette, bekommt der Leser einen Hinweis, welches Glied nicht dazugehört. In den vier betroffenen Läufen war jedes Folgeglied dort zu sehen.

## Reihenfolge

| Schritt | Inhalt | Fertig, wenn |
|---|---|---|
| 1 | Prüfskript und Selbsttest | alle 39 bekannten Fälle aus Teil 1 und 2 erkannt, kein Fehlalarm in den übrigen Läufen, Selbsttest in der CI |
| 2 | Hooks in `pf/`, Regel in `modes.md`, Versionen und CHANGELOG | je ein echter Lauf mit zu langer Kurzfassung und mit `PS:E6` endet richtig; abgeschaltetes Python stört PF nicht |
| 3 | Harness: `--haken`, Korrektur in den Bericht einsetzen, Nachrechnen; Fälle 57A und 73B2 berichtigen | `pruefen` meldet „golden harness ok“ |
| 4 | Gezielter Nachtest: Varianten mit Fehlern in Teil 1 und 2, je 3 Läufe | Erfolgsmaß unten |
| 5 | Ergebnis in eine Decision-Datei, erst dann gilt B | Yoka entscheidet |

Schritt 1 und 2 sind je ein Pull Request, Schritt 3 ein eigener. So bleibt sichtbar, was am Prüfer und was an PF geändert wurde.

## Erfolgsmaß (vor dem Nachtest festgelegt)

- **Kurzfassung:** höchstens 5 % der Läufe mit mehr als vier Sätzen.
- **Begrenzte Modi:** kein Lauf mit Folgeglied.
- **Keine Nebenwirkung:** In keinem korrigierten Lauf ändert sich ein Verdikt oder verschwindet ein Veto aus der Kurzfassung.

Der Nachtest nimmt absichtlich die schwierigen Fälle. Seine Fehlerrate ist deshalb nicht mit der Hauptmessung vergleichbar. Eine neue Gesamtzahl gäbe es nur mit weiteren 258 Läufen.

## Offen, vor Schritt 2 zu klären

- Der Befehlsname für Python ist unter Windows und macOS verschieden (`python`, `python3`).
- Der Modus muss auch erkannt werden, wenn Claude Code keine Sitzungsdatei schreibt, wie im Harness.

## Grenzen

- Hooks wirken nur, wenn PF mit Claude Code im Ordner `pf/` läuft. Im Chat, über die API oder in den Agenten `pf-real` und `mimama` greifen sie nicht.
- Wer das öffentliche Repo nutzt, führt mit den Hooks Code aus dem Repo aus. Das muss in `pf/README.md` stehen.
- Urteilsfehler (44A, 44B, 72) behebt B nicht.

## Verworfen

- **Renderer, der den Bericht aus JSON baut:** Nur zwei Läufe hatten echte Lücken bei den übrigen Pflichtblöcken (12B, 26A). Dafür wäre er zu viel Umbau.
- **Grenze auf sechs Sätze anheben:** Alle 35 Läufe wären bestanden, aber die Kurzfassung würde länger. Sie soll schnell lesbar sein.

## Umsetzung 2026-12-19

- Schritt 1 bis 3 sind in einem Pull Request gebaut statt in dreien, weil Prüfskript und Harness dieselben Lesefunktionen nutzen. Sie stehen jetzt nur noch in `pf/pruefung/bericht.py`.
- **An den 258 Läufen:** alle 35 zu langen Kurzfassungen und alle 4 Folgeglieder im begrenzten Modus erkannt, kein Fehlalarm. Die Zahlen der Hauptmessung sind mit dem umgebauten Harness unverändert.
- **Vier echte Läufe mit eingeschalteter Prüfung** (35A, 62A, 70B, 72): In 35A und 62A war die Kurzfassung zu lang und wurde auf höchstens vier Sätze gekürzt, Verdikt und VORLÄUFIG blieben stehen. 70B und 72 liefen ohne Folgeglied. Vier Läufe zeigen, dass der Weg funktioniert, nicht wie zuverlässig er ist.
- **Offene Punkte gelöst:** Der Aufruf versucht `python3`, dann `python`, und endet ohne beides still. Den Modus liest das Skript aus dem Bericht, nicht aus der Sitzungsdatei.
- **Nachrechnen im Harness ist nicht gebaut.** Alle 39 nachprüfbaren Gesamtwerte waren richtig, es gibt dafür keinen Anlass.
- **Testfälle 57A und 73B2 berichtigt.** Das ändert die Messung vom 2026-12-19 nicht.

## Ergebnis des Nachtests 2026-12-20

81 Läufe, 27 Varianten, Regelstand `eaff3df`, Zweig `nachtest-coautorin` (`53c353f`), alle technisch gültig.

| Erfolgsmaß | Ergebnis |
|---|---|
| Kurzfassung: höchstens 5 % mit mehr als vier Sätzen | erfüllt, 0 von 72 Läufen mit Kurzfassung in `PF:AUTO` (Hauptmessung, gleiche Varianten: 35 von 72) |
| Begrenzte Modi: kein Folgeglied | erfüllt, 0 von 9 (Hauptmessung, gleiche Varianten: 4 von 9) |
| Keine Nebenwirkung in korrigierten Läufen | nicht ganz erfüllt: 1 korrigierter Lauf (14B r1), Verdikt gleich, aber der Hinweis auf die offene Gerechtigkeitssperre verschwand |

Routing, Kette, Verdikt, Veto und Verbotenes ohne Fehler. Übrig bleiben 44A (S-Wert, auch in der Hauptmessung 3 von 3) und 26A r1 (Wortlaut „nach Eingabebeschreibung“).

**Was der Nachtest nicht zeigt:** Das Skript griff bei der Kurzfassung nur einmal ein, und das zu Unrecht. Die übrigen 71 Kurzfassungen waren von sich aus kurz genug. Der Rückgang von 35 auf 0 ist also nicht dem Skript zuzuschreiben, die Ursache ist offen. Die Läufe entstanden auf einem anderen Rechner. Eine Gegenprobe mit sechs Läufen auf dem Rechner der Hauptmessung: ohne Skript 2 von 4 zu lang, mit Skript 0 von 2, beide ohne Eingriff. Dass die Korrektur funktioniert, belegen nur die zwei Probeläufe vom 2026-12-19 (35A, 62A).

**Behoben:** In 14B r1 zählte das Skript die Nummern einer Liste als Sätze (8 statt 4) und verlangte deshalb eine neue Fassung. Beim Vergleich erkannte es das Wort „Gerechtigkeitssperre“ nicht. Beides ist korrigiert und im Selbsttest. An den 258 Läufen bleibt es bei 35 Funden.
