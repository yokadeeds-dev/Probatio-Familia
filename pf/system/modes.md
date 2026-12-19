# system/modes.md — Modi & Befehle

**Version:** PF v1.1.0
Übersicht aller Befehle, Default-Verhalten und der Unterschied zwischen automatischem Routing (PF:AUTO) und Direktmodus.

---

## 1. System-Befehle (PF:…)

| Befehl | Wirkung |
|---|---|
| `PF:AUTO` | **Standard.** VFP-Dispatcher routet automatisch in ein Modul. Ausgabe = PLAIN + FULL. |
| `PF:STATUS` | Selbstauskunft (Architektur-Reflex): Version, 7 Module + PS-U, aktiver Default. Kein Audit. |
| `PF:HELP` / `PF:START` | Onboarding-Block (`system/onboarding.md`) — jargonfrei, **ohne** vorherige Prüfung (R20). |

Ohne expliziten Befehl gilt **immer PF:AUTO**.

**Unbekannter Befehl = STOPP, kein Audit** *(DEC_2026-11-28)*. Ein **falscher** Befehl ist nicht dasselbe wie **kein** Befehl. Unbekannt ist ein `PF:…`-Befehl, der nicht in der Tabelle oben steht (Beispiel: `PF:Full`), und ein `MODUL:MODUS`, dessen Modul nicht in der abgeschlossenen Liste steht oder dessen Modus weder universell noch ein Spezial-Modus ist (§3). Dann gilt:
1. Befehl wörtlich als unbekannt benennen.
2. Die gültigen Befehle nennen, die am nächsten liegen (z. B. `PF:AUTO` = PLAIN + FULL, `PS:FULL`, `PF:HELP`).
3. Nachfragen und **nicht** prüfen, auch keinen „vorläufigen" Lauf. Format: `output-contract.md` §1a (Optionen A–C, Footer ja, Trace nein).

Verboten ist das stille Umdeuten, auch mit nachgestelltem Hinweis „Annahme von mir, bitte bestätigen". Ein Befehl entscheidet über Modul und Verfahren, er ist keine Detailfrage. Die Regel „korrigieren und routen" (`invariants.md` §4) gilt nur für nicht existierende **Module**, nicht für Befehle.

---

## 2. Ausgabe-Modi

| Modus | Bedeutung |
|---|---|
| `PLAIN` | Nur Kurzfassung in Klartext, kein Fachjargon, kein Fachreport. |
| `FULL` | Vollständiger modulspezifischer Fachreport. |
| `LITE` | Kurzfassung + verkürzter Fachreport. |
| `J` | Nur das Gerechtigkeits-/J-Veto-Urteil (PS-U:JUSTICE). |
| `VFP` | Macht das VFP-Artefakt (Vorfilter-Protokoll V0–V4) sichtbar. |
| `STATUS` | Selbstauskunft (wie `PF:STATUS`). |

Im Standard (PF:AUTO) sind **PLAIN und FULL gemeinsam** aktiv.

---

## 3. Direktmodi (Dispatcher-Bypass)

Syntax: `MODUL:MODUS "Eingabe"`. Springt **direkt** ins Modul, ohne Dispatcher-Klassifikation.

| Beispiel | Bedeutung |
|---|---|
| `PV:FULL "…"` | Faktencheck, voller Fachreport. |
| `PV:PLAIN "…"` | Faktencheck, nur Klartext-Kurzfassung. |
| `PN:PLAIN "…"` | Framing-Analyse in Klartext. |
| `PP:KANT "…"` | Argument am kategorischen Imperativ prüfen. |
| `PT:CHECK "…"` | Drift-/Konsistenzprüfung (Empfehlung, kein Sach-Verdikt). |
| `PS:FULL "…"` | Systemprüfung mit voller E1–E8-Kaskade. |
| `PS-U:JUSTICE "…"` | direkt Achse-10-/J-Prüfung. |

Jedes `MODUL:MODUS` ist zulässig, solange `MODUL` aus der abgeschlossenen Liste stammt. Veto-Invarianten bleiben im Direktmodus aktiv.

### Universelle Modi (für jedes Modul `[X]`)
`[X]:FULL` (voller Begründungspfad) · `[X]:LITE` (Verdict + Score + 1-Satz-Kern) · `[X]:PLAIN` (Modus PLAIN: Laiensprache, ≤250 Wörter, PN/PP ≤300, kein Fachjargon; die Kurzfassung in `PF:AUTO` hat dagegen 1–4 Sätze, siehe `output-contract.md`) · `[X]:J` (nur J-Analyse) · `[X]:VFP` (nur Vorfilter-Artefakt) · `[X]:STATUS` (Prüfstand).

> `PV:EXPERT` / `PP:EXPERT` sind spec-interne Synonyme für `[X]:FULL` — die PF-Konvention ist **`[X]:FULL`**.

### Modul-Spezial-Modi
| Modul | Spezial-Modus | Wirkung |
|---|---|---|
| **PV** | `PV:MMM` | nur Skalenbruch-/Mikro-Makro-Check |
| **PP** | `PP:KANT` | nur Universalisierungstest |
| **PN** | `PN:S` | nur Evidenzbasis |
| **PT** | `PT:CHECK` · `PT:TREND` · `PT:REVISION` | Re-Check · Trendlinie+Drift · offene Revisionsempfehlungen |
| **PS** | `PS:E1` … `PS:E8` | nur eine Kaskaden-Ebene |
| **PS-U** | `PS-U:STANDARD` · `PS-U:JUSTICE` | manueller Achsen-Override |
| **E0** | `MM:AN` · `MM:FULL` · `MM:LITE` · `MM:EX` · `MM:STATUS` | Mikro-Makro-Vorfilter |

---

## 4. PF:AUTO vs. Direktmodus

| | PF:AUTO | Direktmodus |
|---|---|---|
| Dispatcher | läuft (VFP V0/V4 → Routing) | **übersprungen** (Bypass) |
| Modulwahl | automatisch durch Routing | explizit durch Nutzer |
| Trace | `… → VFP-Dispatcher [Typ] → Modul → …` | `… → MODUL:DIRECT (Bypass) → …` |
| Ausgabe-Modus | PLAIN + FULL | wie im Befehl angegeben |
| Chaining | normal aktiv | aktiv, startet aber im gewählten Modul; in begrenzten Modi keine Kette (siehe unten) |
| Veto | aktiv | aktiv (unverändert) |

**Begrenzte Modi führen keine Kette aus** *(Hauptmessung 2026-12-19, `DEC_2026-12-19_Duenne_Haertung_B.md`: PS:E6, PN:S und PV:J liefen je nach Lauf mit oder ohne Folgeglieder)*. Begrenzt sind `[X]:J`, `[X]:VFP`, `PV:MMM`, `PP:KANT`, `PN:S` und `PS:E1` bis `PS:E8`. Es läuft genau ein Glied. Ausgelöste Trigger stehen als Liste „nicht geprüft (begrenzter Modus)“ im Bericht. `FULL`, `LITE` und `PLAIN` sind nicht begrenzt, dort läuft die Kette wie bisher.

**Faustregel:** Wer weiß, welches Modul passt, nutzt Direktmodus. Wer ein Audit „ergebnisoffen" routen lassen will, nutzt PF:AUTO.

---

## 5. Modul-Kürzel (Referenz)

```
PS  Systemica       PV  Veritatis      PD  Deliberativa
PI  Institutionalis PN  Narrativa      PP  Philosophica
PT  Temporalis
PS-U:STANDARD (Achsen 1–9)   PS-U:JUSTICE (Achse 10, J<0,50 = Hard-Stop)
```

Keine weiteren Module (kein PE/PR/PJ).
