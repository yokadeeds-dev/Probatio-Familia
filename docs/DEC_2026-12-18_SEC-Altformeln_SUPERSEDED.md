# DEC_2026-12-18: Alte SEC-Gewichtungen als SUPERSEDED markiert

**Status:** ✅ ACCEPTED (Auftrag von Yoka, Pflegezug 2026-12-18, Punkt 8)
**Betrifft:** `gem/knowledge_base/shared/` (Bände 2, 3, 5), `gem/knowledge_base/shared/_consolidated/01a` und `01b`, `pf/knowledge/shared/01a` und `01b`, `pf/knowledge/README.md`

---

## Kontext

Im aktiven Wissensordner standen drei verschiedene „Standard“-Gewichtungen aus der Zeit vor SEC-J ohne Hinweis, dass sie für Prüfungen nicht mehr gelten:

| Stelle (Abschnitt) | Gewichtung S / E / C | Quelle |
|---|---|---|
| `01a`, Band 2 §4.1 und §4.2 | 1/3 / 1/3 / 1/3 | `02_probatio_systemica_entscheidungskarte.md` |
| `01a`, Band 3 §7.6 und Glossar „SEC-Score“ | 0,4 / 0,3 / 0,3 | `03_probatio_systemica_band3_scientific_core.md` |
| `01b`, Band 5 §1.2 (Tabelle) und §2.1 | 0,5 / 0,3 / 0,2 | `05_provolution_band5_steuerung_und_score.md` |

Gültig ist SEC-J nach `canon/06_framework_extensions_v2.0_SECJ.md`.

## Entscheidung

1. Vor jeder dieser sechs Stellen steht ein SUPERSEDED-Hinweis mit Verweis auf SEC-J. Der alte Text bleibt **unverändert**, gelöscht wird nichts.
2. Quelle, Konsolidat und PF-Spiegel bekommen denselben Wortlaut. Konsolidat und Spiegel bleiben byte-gleich.
3. Das weicht bewusst von der Regel in `pf/knowledge/README.md` ab, dort keine Notizen in die Dateien zu schreiben. Die README nennt die Ausnahme.

## Nicht geändert

- Gewichte, Schwellen und Rechenbeispiele, auch nicht die Rechenbeispiele in Band 5, die mit 0,5 / 0,3 / 0,2 arbeiten.
- `archive/legacy-baende/`: Archiv, nicht aktiv.
- Provolution-Repo (`canon/de/`): nicht angefasst. Bei einem Re-Sync von dort muss der Hinweis erhalten bleiben oder dort nachgezogen werden.
