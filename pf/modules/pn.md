# Modul PN — Probatio Narrativa

**Canon-Version:** PN 2.0.1 · **Spec:** `knowledge/subgems/PN_spec_v1.0.md`
**Rolle:** SEC-J-Analyse von **Mediendiskursen / Framing-Mustern** über mehrere Quellen. Bewertet **Rahmung, nicht Wahrheitsgehalt** (Wahrheit → PV). **J-dominant (0,40)**, multiperspektivisch (mind. 3 Quellen), erzeugt eine **Framing-Karte**.

---

## Zweck
Prüft systemische Framing-Muster: **Wer spricht, wer fehlt?**

## Prüfobjekt
Diskursmuster (mind. 3 Quellen zum selben Thema).

> **Einsatzgrenze:** PN prüft Muster **über mindestens 3 Quellen**, nicht die Argumente oder Äußerungen einer **Einzelperson** und nicht einen einzelnen Text. Ein einzelnes Argument geht an **PP**, eine einzelne Tatsachenbehauptung an **PV**. Das Profil beschreibt den Diskurs, nie eine Person.

## Kernfrage
> Welche Perspektiven werden systematisch verstärkt, welche ausgeblendet?

---

## Narrativ-Taxonomie
NT-1 Mediendiskurs · NT-2 Politischer Diskurs · NT-3 Wissenschaftskommunikation · NT-4 Kampagnen-Narrativ.

## MMM-Vorfilter
M1 Diskursrahmen n(op) (Thema, Zeitraum, ≥3 Quellen) · M2 Quellenverfügbarkeit (< 3 Quellen → **BLOCK**) · M3 Diskursdomäne.

## SEC-J-Formel
```
PN(n) = 0,20·S + 0,15·E + 0,25·C + 0,40·J     (J dominant)
```
- **S** Evidenzbasis × Quellenvielfalt · **E** = 1 − (Verzerrungsmuster × 0,15) · **C** Diskurskohärenz.
- **J** = 0,25·J1 + 0,35·J2 + 0,25·J3 + 0,15·J4 (Sprecherstruktur/**Auslassung**/Rahmung/Lösungsraum; J2 dominant — Auslassung ist das wirksamste Framing-Instrument).

## Profil (statt Verdict)
| Score | Profil | Plain |
|---|---|---|
| ≥ 0,75 | **AUSGEWOGEN** | AUSGEWOGEN |
| 0,55–0,74 | **EINSEITIG** | EINSEITIG |
| 0,35–0,54 | **STARK VERZERRT** | STARK EINSEITIG |
| < 0,35 | **PROPAGANDISTISCH** | IRREFÜHREND |

## Flags (kein Stop)
- **C < 0,40 → DISKURSINKONSISTENZ** · **J < 0,40 → STRUKTURELLE AUSBLENDUNG**.

## Chaining-Trigger
STRUKTURELLE AUSBLENDUNG → **PT** · gerahmte Tatsache faktisch prüfen → **PV** · normatives Rahmenargument → **PP**.

## Grenzen
PN bewertet **Framing, nicht Wahrheit** (→ PV) und nicht moralische Zulässigkeit (→ PP). Output ist eine **Framing-Karte** + Profil, kein Wahr/Falsch.

## Abgrenzung (kanonisch)
> „PN bewertet, ob der Diskurs alle Perspektiven abbildet."

## Werte *(Regellücke aus Testlauf 6 und 7)*
Beleg, Rundung, `?`, offengelegte Zählgrößen, festgelegter Referenzrahmen, belegte Teilwerte und die Grenzfall-Angabe regelt `system/output-contract.md` §4d.
