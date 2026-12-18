# DEC_2026-12-18: Gemini-Gems archiviert

**Status:** ✅ ACCEPTED (Yoka, 2026-12-18). Umgesetzt am selben Tag.
**Betrifft:** `gem/`, `README.md`, `CLAUDE.md`, `docs/INVENTAR.md`

## Kontext

Yoka nutzt die Gems nicht mehr und möchte auf Gemini verzichten. Nach Yokas Angabe gibt es Gems in Gemini nicht mehr, dort müssten die Prompts in Skills umgewandelt werden. (Angabe von Yoka, nicht eigens nachgeprüft.)

## Entscheidung

1. **Die Prompts in `gem/` sind archiviert.** Sie werden nicht mehr gepflegt und nicht mehr in Gemini hochgeladen. Maßgeblich sind die PF-Runtime (`pf/`) und die Subagenten (`mimama/agent/`, `pf-real/agent/`).
2. **Nichts wird gelöscht oder verschoben.** Die Agenten und die Runtime verweisen auf Pfade in `gem/`: `mimama/agent/mimama.md` auf `gem/README.md`, `pf-real/agent/pf-real.md` auf `gem/knowledge_base/`, `pf/modules/ps.md` und `pf/system/dispatcher.md` auf `gem/PS_4.0.1.md`. Ein Umzug würde beide Agenten ändern, ohne Nutzen.
3. **`gem/knowledge_base/` bleibt Nachschlagequelle** für PF:REAL. Eine Kanon-Änderung wird dort weiter nachgezogen, damit PF:REAL keinen alten Stand liest.

## Folgen

- Der Upload der Dateien aus PR 64 entfällt.
- Eine neue Version von MiMaMa oder PF:REAL braucht keine Gem-Fassung mehr.
- Hinweise auf Gemini in datierten Einträgen und in den Wissensdateien bleiben als Geschichte stehen.
