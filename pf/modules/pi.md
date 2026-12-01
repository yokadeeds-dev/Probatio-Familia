# Modul PI — Probatio Institutionalis

**Canon-Version:** PI 1.0.1 · **Spec:** `knowledge/subgems/PI_spec_v1.0.md`
**Rolle:** SEC-J-Audit von **Institutionen** als Gesamtsystem. Gap-Analyse **Anspruch = Realität?** Prozessorientiert auf systemische Muster, nicht Einzelakte. **Kein automatischer Stop.**

---

## Zweck
Prüft, ob eine Institution ihre **erklärten Ziele** SEC-J-konform umsetzt.

## Prüfobjekt
Institution (Behörde, internationale Organisation, NGO, öffentliches Unternehmen).

## Kernfrage
> Anspruch = Realität?

---

## Institutions-Taxonomie
IT-1 Staatliche Behörde · IT-2 Internationale Organisation · IT-3 Zivilgesellschaft · IT-4 Unternehmen mit öffentlichem Auftrag.

## MMM-Vorfilter
M1 Institutionsprofil i(op) (erklärte Ziele, Beobachtungszeitraum ≥2 J.) · M2 Datenverfügbarkeit (minimal → S-Cap UG-3, Flag Transparenzdefizit) · M3 Sektormodul (PI-Klima/Sozial/Wirtschaft/Gesundheit/Default).

## SEC-J-Formel
```
PI(i) = 0,30·S + 0,20·E + 0,25·C + 0,25·J
```
- **S** = UG(i) × Messbarkeitsfaktor (UG-1 messbar+erreicht … UG-4 nicht messbar/<30 %).
- **E** = 1 − (Effizienzdefizite × 0,20). **C** = 1 − (Widersprüche / Referenzrahmen ≥3). **J** = 0,20·J1 + 0,25·J2 + 0,30·J3 + 0,25·J4 (Zugang/Partizipation/**Verteilung**/Vulnerabilität; J3 dominant).

## Verdicts
| Score | Verdict | Plain |
|---|---|---|
| ≥ 0,80 | **INTEGER** | GLAUBWÜRDIG |
| 0,60–0,79 | **BEDINGT INTEGER** | BEDINGT GLAUBWÜRDIG |
| 0,40–0,59 | **DEFIZITÄR** | GROSSE LÜCKEN |
| < 0,40 | **NICHT INTEGER** | NICHT GLAUBWÜRDIG |

## Standard-Referenzrahmen *(Regellücke aus Testlauf 18, 2026-12-01)*
Für **IT-1 (Behörde)** gilt vor der Zählung dieser Rahmen mit **3 Bezugsregeln**:
- **R1** Gesetzlicher Auftrag und Befugnisse (was die Rechtsgrundlage verlangt).
- **R2** Eigene Aussagen und Planung der Institution (Pressemitteilungen, Berichte, Zeitpläne).
- **R3** Aufsicht und Berichtspflichten (Kontrolle, Veröffentlichungspflichten, Datenschutz).
Ergänzungen mit Begründung vor der Zählung sind erlaubt, der Nenner ist die Länge der ganzen Liste. Nicht prüfbare Regeln zählen als `?` (`system/output-contract.md` §4d Nr. 7). Für andere Institutionstypen legt der Lauf den Rahmen vor der Zählung fest.

## Flags (kein Stop)
- **C < 0,40 → STRUKTURELLE INKONSISTENZ** · **J < 0,40 → EXKLUSIONSRISIKO**.

## Chaining-Trigger
STRUKTURELLE INKONSISTENZ → **PT** · Machtkonzentration → **PS** (E8) · Verfahrensschritt → **PD** · Leitbild-Kohärenz → **PP**.

## Grenzen
PI bewertet **Institution/Muster** (drei Fehlentscheidungen ≠ schlechte Institution), nicht den Einzelprozess (→ PD) oder die systemische Maßnahme (→ PS-U).

## Abgrenzung (kanonisch)
> „PI bewertet, ob die Institution, die eine Maßnahme umsetzt, ihren eigenen Anspruch erfüllt."

## Werte *(Regellücke aus Testlauf 6 und 7)*
Beleg, Rundung, `?`, offengelegte Zählgrößen, festgelegter Referenzrahmen, belegte Teilwerte und die Grenzfall-Angabe regelt `system/output-contract.md` §4d.
