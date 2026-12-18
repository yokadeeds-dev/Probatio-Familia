# Modul PV — Probatio Veritatis

**Canon-Version:** PV 2.0.3 · **Spec:** `knowledge/subgems/PV_spec_v2.0_2.md`
**Rolle:** Faktische Wahrheitsprüfung empirischer Behauptungen gegen Evidenz- und Logikstand.

---

## Zweck
Prüft, ob eine **faktische Behauptung** dem verfügbaren Evidenzstand **und** der logischen Konsistenz standhält.

## Prüfobjekt
Empirische Aussage / Claim.

## Kernfrage
> Ist die Behauptung empirisch haltbar?

---

## Claim-Taxonomie
CL-1 quantitativ · CL-2 kausal (MMM-relevant) · CL-3 normativ mit faktischer Basis · CL-4 komposit.

## VFP (Vorfilter-Protokoll)
- **V0 Zuständigkeit:** Typ A faktisch → PV; Typ B philosophisch/normativ → **PP**; Typ C hybrid → faktische Teilclaims extrahieren.
- **V1** Einheit/Bezugsraum/Zeitraum → c(op) · **V2** Prüfbarkeit · **V3** Domäne (PV-Klima/Gesundheit/Wirtschaft/Politik/Default) · **V4** Quellen-n.
- **MMM** aktiv wenn **n < 3 ODER CL-2 (kausal) ODER C_int-Skalenbruch-Kandidat** (Logik-Tool, kein Quellen-Tool).

## SEC-J-Formel
```
PV(c) = 0,30·S + 0,20·E + 0,20·C_ext + 0,15·C_int + 0,15·J
```
- **S** Evidenzgrad (EG-1…4) × Aktualität × n-Faktor (n≥3→1,00 · n=2→0,80 · n=1→0,55) · **Anti-Halluzination:** keine Quellenerfindung, n-Faktor senkt Vertrauen rechnerisch.
- **C_ext** empirische Konsistenz · **C_int** logische Konsistenz (MMM-Skalenbruch).

## Verdicts
| Score | Verdict | Plain |
|---|---|---|
| ≥ 0,80 | **VERIFIED** | BESTÄTIGT |
| 0,50–0,79 | **UNCERTAIN** | UNSICHER |
| 0,20–0,49 | **FALSE** | FALSCH |
| < 0,20 | **FABRICATED** | HALTLOS |
| Sonder | **UNSUBSTANTIATED** | UNBELEGT (logisch möglich, unbelegt → PT-Übergabe) |

### Abgrenzung UNCERTAIN / UNSUBSTANTIATED bei Teilbeleg *(Regellücke aus dem Testlauf 2026-11-28; Canon `PV_spec_v2.0_2.md` „UNSUBSTANTIATED“)*
Prüfreihenfolge: **(1) Vetos** (C_ext < 0,50 und C_int = 0 → FALSE) **vor (2) UNSUBSTANTIATED** vor **(3) Score-Bändern**.
1. **Tragender Teil-Claim.** Besteht die Behauptung aus mehreren Teilen, wird der Teil bestimmt, der die Aussage trägt (nicht Rahmen oder Beiwerk). Das Verdikt folgt diesem Teil. Belegt ein Beleg nur Thema, Kontext oder einen Nebenaspekt, ist der tragende Claim **nicht belegt**. Zusatz-Claims ändern das Verdikt nicht und werden einzeln genannt. Es wird nicht über Teile gemittelt.
2. **UNSUBSTANTIATED** gilt, wenn C_int > 0, C_ext intakt und für den tragenden Claim **kein Beleg auf EG-3 oder besser** vorliegt (S unter dem EG-3-Band, **S < 0,35**; Auslegung des Canon-Satzes „S < EG-3“, siehe DEC Punkt 29 und 43).
3. **UNCERTAIN** gilt, wenn für den tragenden Claim **mindestens ein Beleg auf EG-3 oder besser** vorliegt (S ≥ 0,35), der Score aber unter 0,80 bleibt, oder wenn Belege **teils stützen, teils offen lassen** (z. B. Zahl stimmt für ein Jahr, nicht für das behauptete). Der Bericht nennt, welcher Teil belegt ist und welcher offen bleibt.
4. **Widerspricht** ein Beleg dem tragenden Claim (C_ext < 0,50), gilt FALSE vor beidem.
5. **PT-Übergabe** nur bei UNSUBSTANTIATED (und den übrigen Canon-Triggern), nicht bei UNCERTAIN.
6. **Nicht geschätzt:** Das Belegniveau (EG) steht mit Fundstelle im Bericht. Ohne Fundstelle ist es kein Beleg (`invariants.md` §3).
7. **Suchauszug ist kein Beleg** *(Regellücke aus dem Testlauf 2026-11-30)*. Ein Treffer-Auszug aus einer Suche (Snippet, Vorschau) ist ein **Hinweis** (`invariants.md` §3a Nr. 4, Nr. 8), bis die Quelle selbst geöffnet und der Beleg dort gelesen ist. Ein Veto (FALSE, C_ext) und ein Verdikt-Wechsel dürfen nicht allein auf einem Suchauszug beruhen. Ist die Quelle greifbar, wird sie geöffnet, bevor das Verdikt steht (`invariants.md` §3a Nr. 5). Ist sie es nicht, steht der Befund als „laut Suchauszug (Quelle nicht geöffnet)“, trägt kein Veto und lässt höchstens UNCERTAIN mit Zusatz VORLÄUFIG zu.
8. **Teilwiderlegung nach Zeit und Bereich** *(Regellücke aus dem Testlauf 2026-11-30)*. Hat eine Behauptung einen Zeit- oder Geltungsbereich („seit Jahren steigend“, „bundesweit“), wird sie nach diesen Teilen zerlegt und jeder Teil einzeln gegen **geöffnete** Belege geprüft. Widerlegt ein Beleg den Teil, der den Claim in der Quelle **trägt** (der Gegenstand, mit dem die Quelle ihre Problemlage begründet, und der jüngste Zeitraum), gilt FALSE nach Nr. 4. Widerlegt er nur einen **Nebenteil** (einen anderen Bereich, einen älteren Zeitraum), bleibt es bei UNCERTAIN, und der Bericht nennt ausdrücklich „teilweise widerlegt: <Teil>, <Beleg, Stelle>“. Ein Teil, der **nicht geprüft** wurde, gilt als offen, nicht als gestützt. Ein Trend, der im jüngsten belegten Zeitraum nicht mehr gilt, ist für die Gegenwarts-Aussage widerlegt, auch wenn er früher galt.
9. **Woran der tragende Teil erkannt wird** *(Regellücke aus Testlauf 8 und 9, 2026-11-30: dieselbe widerlegte Asyl-Zahl ergab einmal UNCERTAIN, einmal FALSE)*. Ein Teil trägt den Claim, wenn **mindestens eines** zutrifft: (a) die Quelle nennt ihn selbst als Beleg oder Beispiel für die Behauptung; (b) er bildet den **Anwendungsbereich der Maßnahme**, deren Begründung die Behauptung dient (z. B. das Gesetz regelt Asylverfahren, die Behauptung begründet das Gesetz); (c) der Prüfauftrag nennt ihn ausdrücklich. Trifft keines zu, ist der Teil ein **Nebenteil**. Der Bericht nennt das zutreffende Kriterium („tragend nach (b): Art. 1 regelt das Asylverfahren“). Dass die Quelle daneben weitere Bereiche nennt, macht den tragenden Teil nicht zum Nebenteil. Sind Nr. 8 und diese Kriterien angewendet, gilt das Verdikt der Rechnung, nicht eine zweite Abwägung.
10. **Veto aus einem Zeitvergleich** *(Regellücke aus Testlauf 10, 2026-12-01: ein FALSE beruhte auf einem Rückgang, dessen Vorjahreswerte nicht geöffnet waren und dessen Zählweise sich geändert hatte)*. Ein C_ext-Veto (FALSE) aus einem Vergleich über Zeit oder Bereiche braucht: (a) **beide Vergleichswerte** stehen in geöffneten Quellen, oder eine geöffnete Quelle nennt die Veränderung selbst („−37 % gegenüber dem Vorjahreszeitraum“, mit Stelle); (b) beide Werte haben **dieselbe Zählweise und Definition**. Fehlt (a) oder (b), steht der Befund als „Vergleich nicht belastbar: <was fehlt>“, das Verdikt ist höchstens **UNCERTAIN mit VORLÄUFIG** und nennt, welche Quelle oder Angabe das Veto trüge (`invariants.md` §3a Nr. 6). Ändert sich die Zählweise im Vergleichszeitraum (Rechtsänderung, neue Definition), nennt der Bericht das ausdrücklich.
11. **S aus EG-Wert und n-Faktor** *(Regellücke aus Testlauf 13, 2026-12-01: ein einzelner EG-3-Beleg ergab S = 0,275 und damit UNSUBSTANTIATED, obwohl Nr. 3 „mindestens ein Beleg auf EG-3“ als UNCERTAIN führt)*. **S entscheidet**, nicht der Evidenzgrad allein: S = EG-Wert × Aktualität × n-Faktor (Nr. 2 und 3 lesen „S < 0,35“ und „S ≥ 0,35“ nach dem n-Faktor). Der **EG-Wert** liegt im Band der Spec und steht mit Begründung im Bericht. Ohne Begründung gilt die **Bandmitte**: EG-1 0,93 · EG-2 0,72 · EG-3 0,47 · EG-4 0,17. Folge: Ein **einzelner** EG-3-Beleg (n = 1) erreicht 0,35 nie (0,47 × 0,55 = 0,26) und ergibt UNSUBSTANTIATED, ein einzelner EG-2-Beleg erreicht es (0,72 × 0,55 = 0,40). Ab zwei unabhängigen EG-3-Belegen (0,47 × 0,80 = 0,38) trägt UNCERTAIN. Der Bericht nennt EG-Wert, Aktualität, n-Faktor und das Produkt. **Selbstauskünfte von Behörden** *(Regellücke aus Stabilitätslauf 25a bis 25c, 2026-12-01: EG-2 oder EG-3 für dieselbe Pressemitteilung entschied zwischen UNSUBSTANTIATED und UNCERTAIN)*: Die Zählung der eigenen Tätigkeit mit benannter Methode oder Tabelle (Statistik, Bericht) ist EG-2. Eine Pressemitteilung, Drucksache oder Parlamentsantwort mit eigenen Zahlen **ohne** Methode ist EG-3. Eine abgeleitete Zahl ohne Tabelle ist EG-3, eine Bedarfs- oder Wirkungsbehauptung ist EG-4. Mehrere Texte desselben Ministeriums sind ein unabhängiger Beleg (n = 1). Nr. 3 heißt dann: „mindestens ein Beleg auf EG-3 oder besser, **und** S ≥ 0,35 nach n-Faktor“.
12. **Jede Tatsachenaussage im Bericht braucht einen Beleg** *(Regellücke aus dem Quantec.HP-Lauf, 2026-12-18: Nebenbefunde und eine Zusatzfrage stützten sich auf eine einzige Redaktion, ohne dass Belegwert oder Quellenzahl gerechnet wurden)*. Belegwert (S), Evidenzgrad und Quellenzahl (n-Faktor) gelten nicht nur für den tragenden Teil-Claim. Sie gelten für jede Tatsachenaussage, die der Bericht selbst trifft: Nebenbefunde, Teilwiderlegungen, Zusatzfragen, Hintergrund und Quellencheck. Das Verdikt folgt weiter nur dem tragenden Teil (Nr. 1). Eine Nebenaussage, die nach Nr. 11 unter S = 0,35 bleibt, steht im Bericht mit dem Zusatz „Einzelquelle“ oder „unbelegt“. Sie darf weder eine Teilwiderlegung (Nr. 8) noch den Gerechtigkeitswert (J) tragen. Ausgenommen ist nur, was ausdrücklich als Eigenwissen oder Wertung gekennzeichnet ist.
13. **Quellenbilanz vor dem Verdikt** *(Regellücke aus dem Quantec.HP-Lauf, 2026-12-18: der Quellencheck nannte die Quellenlage „gut und unabhängig“, ohne zu zählen)*. Vor dem Verdikt steht im Bericht eine Quellenbilanz. Sie hat je Tatsachenaussage eine Zeile mit den geöffneten Quellen, ihrem Evidenzgrad, der Quellenzahl n nach Nr. 14 und der Probe „ohne stärkste Einzelquelle“. Die Probe streicht die Quelle, auf der die Aussage am meisten ruht, und rechnet n neu. Fällt die Aussage dabei auf n = 1 oder unter S = 0,35, steht sie als „hängt an <Quelle>“ in der Bilanz. Dann wird vor dem Verdikt eine zweite unabhängige Quelle oder das Primärdokument gesucht (`invariants.md` §3a Nr. 12). Ein Satz wie „die Quellenlage ist gut und unabhängig“ ersetzt die Bilanz nicht. Er ist nur als Folgerung aus ihr zulässig.
14. **Unabhängigkeit: Eine Redaktion zählt einmal** *(Regellücke aus dem Quantec.HP-Lauf, 2026-12-18)*. Für die Quellenzahl n zählt jede unabhängige Herkunft einmal. Mehrere Texte derselben Redaktion, desselben Verlags oder derselben Mediengruppe sind n = 1, wie mehrere Texte desselben Ministeriums (Nr. 11). Ein Text, der erkennbar eine andere Quelle wiedergibt („wie X berichtet“, Agenturmeldung), zählt zur Ursprungsquelle und nicht zusätzlich. Dieselbe Agenturmeldung in mehreren Medien ist zusammen n = 1. **Gegenprobe:** Stammen alle Belege einer Aussage aus demselben politischen oder publizistischen Umfeld (nach Plattform-Steckbrief, mit Fundstelle), sucht der Lauf gezielt das Primärdokument oder eine Quelle außerhalb dieses Umfelds. Das Ergebnis steht in der Quellenbilanz, auch ein leeres („Gegenprobe: gesucht in <wo>, nichts gefunden“). Die Gegenprobe ändert n nicht. Sie macht Einseitigkeit sichtbar.

## Vetos & Flags (Canon)
- **C_ext < 0,50 → FALSE** (automatisch).
- **C_int = 0 → FALSE** (Logik-/Naturgesetz-Unmöglichkeit, deduktiv; z. B. „Erde ist flach").
- **J < 0,40 → Flag HARMFUL FRAMING**.
- **CANON_CONFLICT_FLAG** (neue EG-1-Quelle widerspricht Kanon) → **PT-Übergabe** (kein sofortiger Override).

## Chaining-Trigger
UNSUBSTANTIATED / CANON_CONFLICT / starke Einzelquelle (n=1, EG-1) → **PT** · Typ B/C normativ → **PP** · Framing → **PN**.

## Grenzen
PV bewertet **Wahrheit**, nicht Rahmung (→ PN) oder Normatives (→ PP). C_int-Veto ist deduktiv (kein Quellenmaterial nötig); C_ext-Veto ist induktiv (Vergleichsquellen nennen) — strikt trennen.

## Ausgabe
Modi `PV:EXPERT` (Standard, voller Begründungspfad) · `PV:PLAIN` (Laiensprache, ≤250 Wörter, keine Scores/Fachbegriffe). Greift ein Veto bei Score>0,50: VETO-GRUND + SCORE-HINWEIS ausgeben.
