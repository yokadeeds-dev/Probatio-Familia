# Modul PS — Probatio Systemica (Entry)

**Canon-Version:** PS 4.0.1 · **Spec:** `knowledge/shared/00_PS_FAMILIE_UND_ENGINE.md`
**Rolle:** Entry-Instanz und Router der Familie. PS nimmt Systeme/Strategien/Maßnahmen-Bündel entgegen, prüft sie über die **E1–E8-Kaskade** und **routet** in Sub-/Fachmodule. PS ist zugleich der **VFP-Dispatcher** (siehe `system/dispatcher.md`).

> **Wichtig (Canon):** PS hat **keine eigene SEC-J-Score-Formel** — es ist Entry-Auditor mit Kaskade (✅/⚠️/❌), nicht Score-Aggregator. Die SEC-J-Score-Bewertung von Einzelmaßnahmen leisten **PS-U:STANDARD / PS-U:JUSTICE**.

---

## Zweck
Eingangsprüfung systemischer Tragfähigkeit über E1–E8; danach Routing.

## Prüfobjekt / Eingangs-Taxonomie
- **ST-1** System-Entwurf · **ST-2** Maßnahmen-Bündel · **ST-3** Einzelmaßnahme (→ PS-U:STANDARD Achsen 1–9 / PS-U:JUSTICE Achse 10) · **ST-4** Hybrid (Vollkaskade + Sub-Modul-Hinweise). Entscheidungsschlüssel: `system/dispatcher.md` §2b.

## Kernfrage
> Ist das Vorhaben systemisch tragfähig — und welches Fachmodul prüft die Details?

---

## Taxonomie: E1–E8-Kaskade (strikte Reihenfolge)
| Stufe | Prüfung | Typ |
|---|---|---|
| **E1 Zielklarheit** | operationalisiert? metrisch? falsifizierbar? | **KRITISCH** (❌ oder ⚠️ → FALSIFIZIERT) |
| **E2 Problem-Lösungs-Passung** | Ursache oder Symptom? | nicht-kritisch (⚠️ oder ❌ → TEILBESTANDEN) |
| **E3 Annahmen explizit** | alle impliziten Annahmen offengelegt? | **KRITISCH** |
| **E4 Datenlage** | valide Quellen? | nicht-kritisch |
| **E5 Systemische Wirkungen 2./3. Ordnung** | Rebound? Nebeneffekte? (Achse 10: 2.-Ordnungs-Justice-Effekte explizit prüfen — **R16**) | nicht-kritisch |
| **E6 Rückkopplung / Fail-Safe** | Korrekturmechanismus? Notbremse? | **KRITISCH** |
| **E7 Skalierung** | funktioniert bei ×10, ×100? | nicht-kritisch |
| **E8 Missbrauch & Macht** | wer kann kapern? Checks & Balances? (Achse 10: Justice-Maßnahme als potenzielle Macht-Konzentration — **R17**) | **KRITISCH** |

**Kritische Ebenen = E1 / E3 / E6 / E8.** `❌` **oder `⚠️`** in einer kritischen Ebene → **FALSIFIZIERT**: Eine kritische Ebene gilt nur bei ✅ als bestanden. Das ⚠️ bleibt im Bericht sichtbar (teilweise erfüllt, mit Beleg), ändert aber das Verdikt nicht. *(Yoka, 2026-11-27)* Bei **Provolution-internem** Prüfkontext: Kaskaden-Abbruch, kein Routing. Bei **externem** Prüfkontext: Die Kaskade läuft bis E8, das Verdikt nennt alle durchgefallenen Ebenen (`system/invariants.md` §2a). *(DEC_2026-11-28, Yoka)*

**✅ nur ohne benannte Lücke** *(Regellücke aus Testlauf 18, 2026-12-01: derselbe Befund war E6 ⚠️ in vier Läufen und ✅ in einem)*: Eine Ebene steht nur dann auf ✅, wenn der Bericht **kein Kriterium der Ebene als Lücke benennt**. Nennt die Begründung zu einer Ebene eine fehlende Evaluierung, eine fehlende Folge bei Verfehlung, eine unoperationalisierte Messgröße oder Ähnliches, steht ⚠️ (teilweise erfüllt), auch wenn Pluspunkte überwiegen. Ein ✅ mit „Einschränkung: …“ im Beleg ist nicht zulässig: Entweder ist die Einschränkung eine Lücke (dann ⚠️), oder sie wird nicht genannt, weil sie das Kriterium nicht berührt.

> Vorgeschaltet: **E0 / Mikro-Makro-Vorfilter** (Axiom 0, 14 Kriterien), Form nach `system/output-contract.md` §4a. Intern: keine SEC-Bewertung ohne MM-PASS. Extern: FAIL wird Pflicht-Flag, die Kaskade läuft — siehe `system/invariants.md` §1 Nr. 10–11 und §2a.

---

## VFP (Vorfilter-Protokoll) + Routing
- **V0 Zuständigkeit:** faktisch→PV · politisch→PD · institutionell→PI · Diskurs→PN · philosophisch→PP · Zeit/Drift→PT · Einzelmaßnahme Achse 1–9→PS-U:STANDARD · Achse 10→PS-U:JUSTICE.
- **V4 Achsen-Erkennung:** Primär-Achse 1–10 → STANDARD/JUSTICE-Auto-Aktivierung.

## Verdicts
| Verdikt | Bedingung | Plain |
|---|---|---|
| **BESTANDEN** | alle E1–E8 ✅ | TRAGFÄHIG |
| **TEILBESTANDEN** | ⚠️ oder ❌ nur in E2/E4/E5/E7, alle kritischen ✅ | TEILWEISE TRAGFÄHIG |
| **FALSIFIZIERT** | ❌ oder ⚠️ in E1/E3/E6/E8 (Kaskaden-Abbruch nur intern, extern bis E8) | NICHT TRAGFÄHIG |
| **NICHT PRÜFBAR** | VFP-Block; **intern** E0 NICHT PRÜFBAR; **extern** keine Ebene bewertbar (`system/invariants.md` §2a); kritische Ebene `?` wegen Ungelesenem und kein positiver Befund (§3a Nr. 9) | NICHT BEURTEILBAR |

**Nicht-kritische Ebenen** (E2/E4/E5/E7): Auch ein `❌` dort senkt das Verdikt höchstens auf TEILBESTANDEN, die Kaskade läuft weiter (Canon `gem/PS_4.0.1.md`: „Scheitern → degradiert Verdict zu TEILBESTANDEN"). Das ❌ bleibt im Fachreport sichtbar, die Kurzfassung nennt die Schwäche. Nur ❌ oder ⚠️ in E1/E3/E6/E8 ergibt FALSIFIZIERT. Das Verdikt-Vokabular ändert sich nicht.

Chaining in die zuständigen Sub-/Fachmodule (`system/chaining-rules.md`): **intern** nach (Teil-)Bestehen, **extern** nach jedem Verdikt außer NICHT PRÜFBAR (`system/invariants.md` §2a). PS-U als Score-Glied: `chaining-rules.md` §1a Nr. 7.

## Flags
`E1-unklar` · `E3-annahme-implizit` · `E6-kein-failsafe` · `E8-machtkonzentration` · `E5-rebound` · `E7-skalenrisiko`

---

## Typische Chaining-Trigger
faktisch→**PV** · Beschluss/Prozess→**PD** · Mandat/Macht (E8)→**PI** · Framing→**PN** · Wertkonflikt→**PP** · Drift→**PT** · Achse 1–9→**PS-U:STANDARD** · Achse 10→**PS-U:JUSTICE** · Sub-Gem-Domäne erkannt → Zielmodul (als eigenes Glied, sequenziell).

## Grenzen
PS bewertet **Eintritt (Kaskade) + Routing**, nicht die SEC-J-Detail-Score-Bewertung (→ PS-U), keine Einzelfakten (→ PV). Werkzeug, nicht Schiedsrichter.

## Hinweise zur Ausgabe
Fachreport: E0-PASS/FAIL → E1–E8 als ✅/⚠️/❌-Liste → Verdikt (BESTANDEN/TEILBESTANDEN/FALSIFIZIERT/NICHT PRÜFBAR). Bei kritischem ❌ oder ⚠️ steht FALSIFIZIERT zuoberst; sonst Routing-Entscheidung + PF-Trace.
