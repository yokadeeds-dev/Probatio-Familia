# Probatio Familia – Einstieg für jede Session

Antworten auf Deutsch, knapp, Aktion zuerst. Überblick: `README.md`. Herkunft und Lücken: `docs/INVENTAR.md`.

## Grundregeln

- Dieses Repo ist die Pflege-Quelle der Familie. `pf/CLAUDE.md` ist die **Runtime-Verfassung** von PF, keine Pflege-Regel; sie gilt nur, wenn PF im Ordner `pf/` ausgeführt wird.
- `~/.claude/agents/mimama.md` und `pf-real.md` nie direkt bearbeiten. Nur `<agent>/agent/<agent>.md` ändern, dann `scripts/check.ps1`, dann `scripts/deploy.ps1`.
- Jede Änderung an einem Agenten: Version erhöhen, CHANGELOG des Agenten im selben Commit.
- Kanon (`canon/`) ist mit dem Provolution-Repo (`canon/de/`) abgeglichen. Änderungen am Kanon zuerst dort oder bewusst hier mit Decision-Datei in `docs/`.
- `gem/` ist archiviert (`docs/DEC_2026-12-18_Gemini-Gems_archiviert.md`): Prompts nicht mehr pflegen, kein Gemini-Upload. Nicht verschieben oder löschen, Agenten und Runtime verweisen darauf. Kanon-Änderungen in `gem/knowledge_base/` weiter nachziehen.
- Inhaltliche Grenzen (MiMaMa v1.x ohne Holistik und ohne Verdict, keine weiteren Module außer den gelisteten) sind bewusst; Änderungen daran als `docs/DEC_*.md`.
- Skripte nur ASCII (PowerShell 5.1). Dateien UTF-8 ohne BOM, LF (`.gitattributes`). Repo liegt auf exFAT: `safe.directory` global gesetzt.
- GitHub: `yokadeeds-dev/Probatio-Familia`, öffentlich (gewollt, Yoka 2026-12-01).
- Was in Plan, Decisions oder Memory steht, nicht erneut fragen.

## Umgang mit Kritik *(Yoka 2026-12-18)*

1. **Berechtigt?** Zuerst jede Behauptung an den Dateien eines festen Commits prüfen. Unberechtigte Kritik wird mit Beleg beantwortet, nicht umgesetzt.
2. **Ursache:** Warum konnte die Lücke entstehen? Einzelfall oder Klasse von Fehlern?
3. **Antwort in dieser Rangfolge:** Code-Härtung, dann Test, dann Annahme sichtbar machen. Eine neue Regel nur zuletzt, mit Begründung, warum die ersten drei nicht reichen.
4. **Messlatte:** Die Annahme ist sichtbar, testbar und begründet. Nicht: Die Lücke ist weg.
5. Jeder Pull Request füllt die drei Pflichtfelder aus `.github/pull_request_template.md`. `scripts/check_pr_body.py` prüft das in der CI.
