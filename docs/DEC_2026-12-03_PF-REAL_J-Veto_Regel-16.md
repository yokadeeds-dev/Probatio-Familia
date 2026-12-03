# DEC_2026-12-03: PF:REAL — J-Veto in jedem Modus, Regel 16 „angenommen"

**Status:** ✅ ACCEPTED (13A von Yoka im Systemaudit 2026-12-01; Regel 16 nach Empfehlung, Yoka ohne Einwand). Umgesetzt in `pf-real` v0.5.0.
**Erstellt:** 2026-12-03, Paket P3 des Systemaudits (`Systemtools/AUDIT_Claude-System_2026-12-01.md`, Befund A7)
**Betrifft:** `pf-real/agent/pf-real.md` (Kopf, Workflow Schritt 2, Verhaltensregeln 16 und 18, Fußzeile), `pf-real/CHANGELOG.md`

---

## Kontext

Befund A7 des Systemaudits nennt zwei Widersprüche in `pf-real` v0.4.1:

1. **J-Schwelle.** Regel 18 behandelte `J < 0,40` in PS-U:STANDARD nur als Flag SOZIALE INKONSISTENZ, das J-Veto (`J < 0,50`) galt nur in PS-U:JUSTICE. Der Provolution-Kanon (`main:canon/de/06_…`, laut Audit Z. 60) setzt das J<0,50-Veto für operative Audits. PF:REAL prüft reale, beschlossene oder parlamentarisch befasste Maßnahmen und ist damit ein operatives Audit.
2. **Regel 16.** Die Wortliste der Trigger-Konsistenz enthielt „angenommen". Im Parlamentsdeutsch heißt „angenommen" „beschlossen". Ein korrekter Lauf über ein vom Bundestag angenommenes Gesetz konnte deshalb einen falschen STOPP auslösen.

## Entscheidung

1. **13A (Yoka):** „J < 0,50 ist auch in PF:REAL ein Veto." In PF:REAL ist `J < 0,50` in jedem PS-U-Modus J-VETO HARD STOP. In STANDARD wird bei `J < 0,40` zusätzlich die Flag SOZIALE INKONSISTENZ genannt, damit die Information aus dem Standard-Raster erhalten bleibt. Begriffsdisziplin bleibt: Veto heißt „J-VETO HARD STOP", Flags heißen „Flag …".
2. **Regel 16 (nach Empfehlung):** „angenommen" löst den STOPP nur im Sinn von „unterstellt" aus („angenommen, der Entwurf käme …", „angenommene Befassung"). „Angenommen" im Sinn von „beschlossen" beschreibt die Befassung selbst und löst keinen STOPP aus. „unterstellt" steht neu in der Wortliste.

## Nicht geändert

- Kanon-Dateien unter `canon/`: Sie beschreiben PS-U allgemein; die Verschärfung gilt nur für PF:REAL.
- PS-U:JUSTICE-Flag JUSTICE-MARGINAL (`J 0,50–0,59`): steht im Kanon, PF:REAL verweist darauf (Regel 11).
- Die übrigen Widersprüche aus A7 (`mimama:235`, `pf-real` L74/L80/L114, `mimama:13`) sind nicht Teil dieser Entscheidung.

## Abnahme

- `scripts/check.ps1` ohne Fehler, danach `scripts/deploy.ps1 -Agent pf-real` und erneut `check.ps1` mit „deployed copy identical" (Audit K6).
