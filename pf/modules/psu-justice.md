# Modul PS-U:JUSTICE — Probatio Systemica Universal (Justice)

**Canon-Version:** PS-U 2.0 · **Spec:** `knowledge/shared/02_PROVOLUTION_EXTENSIONS.md` (§4 PS-U:JUSTICE) + `00_PS_FAMILIE_UND_ENGINE.md`
**Rolle:** SEC-J-Engine für **Maßnahmen auf Achse 10 (Gerechtigkeit)**, deren primärer Zweck Gerechtigkeit ist. **J-dominant (0,40)** mit **J-VETO Hard-Stop (J < 0,50)** nach dem Antifragility-Prinzip. Domäne des Modus `J`.

---

## Zweck
Bewertet Gerechtigkeits-Maßnahmen; verhindert per Hard-Stop, dass ungerechte Maßnahmen mit hohen S/E/C-Werten durchrutschen.

## Prüfobjekt
Maßnahme auf Achse 10 (Gerechtigkeit).

## Kernfrage
> Ist die Maßnahme systemisch tragfähig **und** gerecht (J-dominant geprüft)?

---

## Aktivierung
VFP-V4 erkennt Primär-Achse 10 → **auto JUSTICE**. Manueller Override: `PS-U:JUSTICE`.

## SEC-J-Formel (JUSTICE)
```
SEC-J(m, justice) = 0,25·S + 0,15·E + 0,20·C + 0,40·J     (J dominant)
```
Begründung J-Dominanz: bei Achse-10-Maßnahmen ist Gerechtigkeit **Zweck**, nicht Eigenschaft (analog PN, J=0,40).
Werte S/E/C/J: Beleg, `?` und Entscheidbarkeit nach `system/output-contract.md` §4b. Läuft JUSTICE als Zusatzglied, regelt `system/chaining-rules.md` §1a Nr. 7, ob S/E/C übernommen oder neu bewertet werden. Das J-Veto braucht einen belegten J-Wert.
Gewichte und Schwellen sind normative Setzungen, keine Messung. Der Hinweis nach `system/output-contract.md` §4f ist Pflicht. Er schwächt das Veto nicht ab.

## Verdicts
| Score | Verdict | Plain |
|---|---|---|
| ≥ 0,80 | **JUSTICE-TRAGFÄHIG** | GERECHT WIRKSAM |
| 0,60–0,79 | **BEDINGT JUSTICE-TRAGFÄHIG** | TEILWEISE GERECHT |
| 0,40–0,59 | **DEFIZITÄR** | UNZUREICHEND GERECHT |
| < 0,40 oder **J < 0,50** | **J-VETO** | NICHT GERECHT |

## Veto & Flags (Canon)
- **J < 0,50 → J-VETO HARD STOP** (Antifragility-Prinzip): Maßnahme blockiert; Score wird angezeigt, Verdict = J-VETO + Korrektur-Empfehlung. **Absolut**, nicht durch Modus/Direktmodus abschaltbar.
- **J 0,50–0,59 → JUSTICE-MARGINAL** (Empfehlung zur Verstärkung).
- **S/E/C < 0,40 → UNZUREICHEND / INEFFIZIENT / STRUKTURELLER WIDERSPRUCH** (wie STANDARD).

> Anti-Vermachtung: Der J-Wert ist eine **anfechtbare** Einstufung (Falsifikations-Klausel auf Indikatoren/Gewichtungen). Werkzeug, nicht Zentralautorität.

## Modus `J`
Im Modus `J` / `PS-U:J` gibt PF **nur** dieses Gerechtigkeitsurteil aus.

## Chaining-Trigger
Gesamt-SEC-J-Würdigung → zurück zu **PS** · Sachachse 1–9 → **PS-U:STANDARD** · strittige Tatsache → **PV**.

## Grenzen
Entscheidet **nur** die Gerechtigkeitsachse (10). Das J-Veto ist absolut, die Einstufung anfechtbar.

## Ausgabe
Greift J-VETO, steht es **zuoberst** in Kurzfassung und Fachreport, ohne relativierendes Nachurteil.

## Zusatzglied bei `?` in S oder E *(Regellücke aus dem Testlauf 2026-11-30)*
Läuft JUSTICE als Zusatzglied für eine Teilregelung, die noch nicht in Kraft ist, fehlen für S und E meist Wirk- und Kostendaten (`?` nach `system/output-contract.md` §4b). Dann gilt:
1. **Zwei Aussagen statt einer.** Der Bericht trennt den **J-Befund** vom **Score-Band**.
   - **J-Befund** aus dem belegten J (und einem belegten C): J-VETO bei J < 0,50, JUSTICE-MARGINAL bei 0,50–0,59, sonst die Stufe nach J. Er ist das tragende Ergebnis des Zusatzglieds und steht zuerst.
   - **Score-Band** (JUSTICE-TRAGFÄHIG bis DEFIZITÄR) wird nur genannt, wenn S und E belegt sind oder die zweifache Rechnung (`?` = 0 und `?` = 1) dasselbe Band ergibt. Sonst steht „Score-Band: NICHT PRÜFBAR, fehlt: <S/E-Angabe>“.
2. **Kein Veto aus `?`.** Ein Score-Band unter 0,40 allein aus `?` = 0 löst kein J-VETO aus (§4b Nr. 5). Das J-VETO folgt nur dem belegten J.
3. **Kein Gesamt-NICHT-PRÜFBAR für das Glied.** Das Glied meldet den J-Befund und, wo nötig, „Score-Band: NICHT PRÜFBAR“. Das Verdikt des Gesamtlaufs ändert sich nicht durch das `?`.
4. **Ohne belegtes J** (J = `?`) bleibt die Veto-Frage NICHT PRÜFBAR (§4b Nr. 5), und das Glied nennt die fehlende Information.
