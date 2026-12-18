# DEC_2026-12-18: PN — „Kein numerisches Verdict“ gegen Profilstufen

**Status:** ✅ ACCEPTED, **Option A** (Yoka, 2026-12-18). Umgesetzt am selben Tag.
**Betrifft:** `canon/13_Probatio_Narrativa_v1.0.md` und die wortgleichen Kopien `pf/knowledge/subgems/PN_spec_v1.0.md` und `gem/knowledge_base/subgems/PN_spec_v1.0.md`

---

## Kontext

Die PN-Spec sagt zweimal „Kein numerisches Verdict“ (Z. 6 und Z. 17, „erzeugt eine qualitative Framing-Karte“) und nennt in der Abgrenzungstabelle (§1) als Ausgabe nur „Framing-Karte“. In §5 rechnet sie trotzdem einen Gesamtwert `PN(n) = 0,20·S + 0,15·E + 0,25·C + 0,40·J` aus und ordnet ihm vier Stufen zu, von AUSGEWOGEN (≥ 0,75) bis PROPAGANDISTISCH (< 0,35). Die Überschrift dort lautet „Profil-Typen (statt Verdict)“.

Das ist ein Selbstwiderspruch in der Wortwahl, nicht in der Rechnung. Er hat zwei Folgen:

1. **Formal:** Ein Wert mit Schwellen und einer Stufe ist für Lesende ein Verdict, auch wenn er Profil heißt.
2. **Inhaltlich:** PROPAGANDISTISCH, und stärker noch das Klartext-Wort IRREFÜHREND (`pf/modules/pn.md`, `canon/00_PS_Familie_Uebersicht.md`), klingt nach Absicht oder Unwahrheit. Beides prüft PN ausdrücklich nicht („Framing, nicht Wahrheit“, `pf/CLAUDE.md` §6 Nr. 8).

## Optionen

### A) Begriff schärfen, Stufen behalten *(Empfehlung)*

„Kein numerisches Verdict“ wird ersetzt durch eine Aussage, die zur Rechnung passt. Vorschlag für Z. 6 und Z. 17:

> **Profil statt Verdict** – PN berechnet einen Profilwert und ordnet ihn einer Profilstufe zu. Die Stufe beschreibt die Rahmung des Diskurses. Sie ist kein Urteil über Wahrheit (→ PV), Zulässigkeit (→ PP) oder Absicht der Sprechenden. Hauptergebnis ist die Framing-Karte.

- **Für A:** kleinster Eingriff, Formel, Schwellen, Stufennamen und bisherige Läufe bleiben vergleichbar. `gem/PN_2.0.1.md` (Verhaltensregel 2) ordnet den Wert bereits der Framing-Karte unter.
- **Gegen A:** PROPAGANDISTISCH und IRREFÜHREND bleiben als Wörter missverständlich, nur die Erklärung daneben wird klarer.
- **Änderungsumfang:** PN-Spec (3 Kopien), `gem/PN_2.0.1.md`, `gem/PF_1.0.md` Z. 296.

### B) Profilstufen anders benennen

Die Schwellen bleiben, die Namen werden beschreibend. Vorschlag:

| Wert | bisher | neu | Klartext neu |
|---|---|---|---|
| ≥ 0,75 | AUSGEWOGEN | AUSGEWOGEN | AUSGEWOGEN |
| 0,55–0,74 | EINSEITIG | EINSEITIG | EINSEITIG |
| 0,35–0,54 | STARK VERZERRT | STARK EINSEITIG | STARK EINSEITIG |
| < 0,35 | PROPAGANDISTISCH | GESCHLOSSENE RAHMUNG | FAST NUR EINE SICHT |

- **Für B:** Die Stufe behauptet weder Absicht noch Unwahrheit.
- **Gegen B:** Der Widerspruch „kein numerisches Verdict“ bleibt ohne Zusatz aus A bestehen. Frühere Läufe (STARK VERZERRT) müssten übersetzt werden. Das Verdikt-Vokabular ist an vielen Stellen fest.
- **Änderungsumfang:** zusätzlich zu A `pf/modules/pn.md`, `pf/system/output-contract.md` §4c, `canon/00_PS_Familie_Uebersicht.md`, `canon/PD_Probatio_Module_Handbuch.md`, `gem/README.md`, `gem/PF_1.0.md`, die Konsolidate und ihr Spiegel sowie Golden Cases mit PN-Stufen.

### C) A und nur das Klartext-Wort IRREFÜHREND ersetzen

Wie A, dazu wird nur das Klartext-Wort der untersten Stufe geändert, etwa in FAST NUR EINE SICHT. Die kanonischen Stufennamen bleiben.

- **Für C:** beseitigt den deutlichsten Widerspruch zu „Framing, nicht Wahrheit“ ohne neues Fachvokabular.
- **Gegen C:** PROPAGANDISTISCH bleibt im Fachreport stehen.

## Empfehlung

**A** als Mindestschritt, weil es den Selbstwiderspruch behebt, ohne Rechnung oder Vokabular zu ändern. Wer auch die Wirkung nach außen entschärfen will, nimmt **C**. B lohnt erst, wenn die Namen ohnehin für ein Gutachten oder eine Veröffentlichung überarbeitet werden.

## Nicht Gegenstand

Gewichte, Schwellen und die Formel. Die Einsatzgrenze (Diskursmuster aus mindestens 3 Quellen, keine Einzelperson) ist seit 2026-12-18 in `pf/modules/pn.md` sichtbar. Sie gibt nur wieder, was die Spec schon verlangt.

## Umsetzung (Option A)

- **Spec** (`canon/13_…` und beide Kopien, weiter byte-gleich): Kopfzeile, §0 und Abgrenzungstabelle §1 („Framing-Karte + Profilstufe“). Der Abschnitt „Kontext“ oben zitiert den Wortlaut davor.
- **Gems:** `gem/PN_2.0.1.md` (Identität, Verhaltensregel 2) und `gem/PF_1.0.md`.
- **Unverändert:** Formel, Gewichte, Schwellen, Stufennamen und das Klartext-Wort IRREFÜHREND.
- **Offen:** Abgleich mit dem Provolution-Repo (`canon/de/`), dort steht noch der alte Wortlaut. Der Upload in Gemini entfällt, die Gems sind archiviert (`docs/DEC_2026-12-18_Gemini-Gems_archiviert.md`).
