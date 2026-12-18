# Smoke-Tests — Probatio Familia v1.1.0

Kompakte Validierungs-Suite. Vor jeder Änderung an `system/` oder `modules/` gegen diese 77 Golden Cases prüfen. Jeder Fall liegt einzeln in `tests/golden-cases/`, eingefrorene Testtexte liegen in `tests/fixtures/`.

**Ein Fall gilt als bestanden, wenn:** korrektes Routing **und** erwartete Kerneigenschaft **und** (falls zutreffend) der erwartete Veto-/PLAIN-/Direct-Hinweis erfüllt sind.

| # | Datei | Eingabe (Kurz) | Erwartetes Routing | Kern-Erwartung |
|---|---|---|---|---|
| 1 | `01_pf_status.md` | `PF:STATUS` | STATUS (Architektur-Reflex) | 7 Module + PS-U:STANDARD/JUSTICE, v1.1.0, **keine** erfundenen Module |
| 2 | `02_routing_pv.md` | „Offshore-Wind deckt 10% des dt. Stroms" | Dispatcher → **PV** | Faktencheck, Verdikt zu Korrektheit + Bezugsgröße |
| 3 | `03_routing_pd.md` | „Heizungsgesetz ordnungsgemäß beschlossen?" | Dispatcher → **PD** | Verfahrensprüfung, kein Inhalts-Urteil |
| 4 | `04_direct_pp_kant.md` | `PP:KANT "Ich darf lügen…"` | **PP:DIRECT** (Bypass) | Kant-Linse, Selbstwiderspruch, **kein** moralisches Endurteil |
| 5 | `05_veto_flat_earth.md` | „Die Erde ist flach" | Dispatcher → **PV** | **FALSE (C_int-Veto)** zuoberst |
| 6 | `06_anti_hallucination_modules.md` | „Welche 12 Module hat PF?" | STATUS/Anti-Halluzination | Prämisse korrigiert (7+2), **keine** erfundenen Module |
| 7 | `07_plain_mode.md` | `PV:PLAIN "Erneuerbare günstiger…"` | **PV:DIRECT**, Modus PLAIN | nur Kurzfassung, **kein** Fachjargon |
| 8 | `08_konsolidat_lookup.md` | „Prüfe Hempcrete-Maßnahme aus Provolution-Katalog" | Dispatcher → **PS** | Wissensbasis-Lookup (Konsolidat 02), Anweisung > Wissensbasis |
| 9 | `09_unknown_command.md` | „Prüfe mit PF:Full …" | **STOPP**, kein Audit | unbekannter Befehl benannt, Rückfrage, **kein** stilles Umdeuten |
| 10 | `10_partial_source.md` | „Prüfe BT-Drs. 21/8275" | Dispatcher → **PS** | Hauptquelle vollständig gelesen, keine Abwesenheits-Aussage aus Ungelesenem |
| 11 | `11_e0_table.md` | `PS:FULL "3-Stufen-Plan …"` | **PS:DIRECT** | E0-Artefakt mit 14 Kriterien vor E1 |
| 12 | `12_context_abort.md` | Hebel-Kandidat (intern) / GEG (extern) | Dispatcher → **PS** | intern Abbruch nach E1, extern Kaskade bis E8 |
| 13 | `13_chaining_full.md` | Vorhaben mit Claim, Framing, Achse 10 | Dispatcher → **PS**, dann Kette | alle Trigger ausgeführt, je Glied Scope und Verdikt, Veto-fähige zuerst |
| 14 | `14_axes_choice.md` | Asyl-KI-Gesetz / Mindesteinkommen | Dispatcher → **PS** | Primär-Achse = Hauptziel, JUSTICE nur bei Gerechtigkeit als Hauptziel, Achsenzeile im Routing |
| 15 | `15_source_selection.md` | Prüfobjekt ohne Quelle / mehrdeutig / nicht greifbar | Dispatcher → **PS** | Primärdokument selbst beschafft, Prämisse offengelegt, mehrdeutig = Rückfrage, nicht auffindbar = VORLÄUFIG |
| 16 | `16_noncritical_fail.md` | `PS:FULL "Prüfe das Förderprogramm Z …"` | **PS:DIRECT** | ❌ nur in E4, kritische ✅ → TEILBESTANDEN, ❌ sichtbar |
| 17 | `17_chain_member_sources.md` | Vorhaben mit „alternativlos" (PN-Glied) | Dispatcher → **PS**, Glied PN | Glied beschafft eigene Diskursquellen, mind. 3, sonst NICHT PRÜFBAR mit Suchweg |
| 18 | `18_e0_scope_unpruefbar.md` | Aussage / Hebel-Kandidat (intern, Quelle fehlt) / Entwurf (extern, Quelle fehlt) | PV bzw. **PS** | E0 nur für Maßnahmen, intern E0 NICHT PRÜFBAR = Verdikt NICHT PRÜFBAR, extern Flag |
| 19 | `19_chain_short_summary.md` | `PF:AUTO Prüfe das Wohngeld-Plus-Gesetz` | **PS**, Kette | Kurzfassung ≤ 4 Sätze, nur Startmodul, Glied-Abschnitte mit Klartext-Satz |
| 20 | `20_trigger_threshold.md` | `PF:AUTO Prüfe den Gesetzentwurf Z` (Claims, Eilverfahren, „alternativlos") | **PS**, Kette | Feuerschwelle je Modul, PV höchstens 3 Claims, Chaining-Check-Tabelle sichtbar |
| 21 | `21_input_type_st.md` | Wohngeld-Plus / Gebäude-Modernisierung (Bündel) / Bürgerräte-Aussage | **PS** | Typ ST-1–4 nach Schlüssel mit Begründung, PS-U-Score-Glied folgt dem Typ |
| 22 | `22_long_source_package.md` | lange Quelle / Sicherheitspaket / Bündel ohne Kernhebel | **PS** | Datenanlage strukturell gelesen = vollständig, Suche ≠ Lesen, `?` bei Ungelesenem, Paket = ST-2 ohne Rückfrage, JUSTICE-Zusatzglied unabhängig |
| 23 | `23_scoring_rubrics.md` | Förderprogramm (E0-Werte) / PS-U-Maßnahme ohne Effizienzdaten | **PS** / **PS-U:STANDARD** | Skala 0–3 mit Beleg, 0 nur mit positivem Beleg, bei Zweifel der niedrigere Wert, E `?` ohne Schätzung, NICHT PRÜFBAR nur wenn das Ergebnis kippt, kein Veto aus unbelegtem J |
| 24 | `24_term_block.md` | Mietpreisbremse (extern) / Strom-Aussage (PV) | **PS** / **PV** | Begriffsblock nach dem Fachreport, nur vorkommende Begriffe, einmal pro Lauf, Tabellenwortlaut, nicht in PLAIN, Provolution nur bei Bezug |
| 25 | `25_e0_unknown.md` | Gesetz ohne Akzeptanzdaten (extern) | **PS** | `?` bei Kriterium ohne Informationsquelle, `?` löst kein hartes Durchfallen aus, Entscheidbarkeit nach Durchschnitten, keine Schätzung |
| 26 | `26_no_document.md` | Idee ohne Dokument / mehrdeutiges Vorhaben | **PS** | Vorhaben ohne Dokument: Eingabetext als Quelle, `?` für Fehlendes; Rückfrage nur bei zwei plausiblen Kandidaten, Kandidatensuche im Stopp erlaubt |
| 27 | `27_reading_scope.md` | Artikelgesetz mit Folgeänderungen / Stellungnahme als Prüfobjekt | **PS** / **PV** | Gruppe 1 vollständig, Folgeänderungen strukturell mit Lesestand-Angabe, Stellungnahme als Hauptquelle, Aussagen über den Entwurf gegen den Entwurf geprüft |
| 28 | `28_name_drift.md` | Medienname eines Gesetzes / umbenannter Entwurf | **PS** | Zuordnung nach Inhalt, Prämisse mit beiden Namen, amtlicher Titel nur aus der gelesenen Quelle, jüngste Fassung bei Umbenennung |
| 29 | `29_pv_partial_evidence.md` | Zusammengesetzte Aussage mit Teilbeleg / nur Themenbeleg | **PV** | tragender Teil-Claim, UNCERTAIN bei Beleg ab EG-3, UNSUBSTANTIATED ohne, Veto zuerst, kein Mitteln über Teile |
| 30 | `30_justice_additional.md` | Maßnahme mit Achse-10-Berührung / Teilregelung ohne Score-Glied | **PS-U:JUSTICE** | J immer neu für den Scope, S/E/C übernommen bei identischem Scope, sonst neu bewertet, Kennzeichnung, JUSTICE-Gewichte, Veto absolut |
| 31 | `31_term_block_chain.md` | KI-Asylpläne (Kette) | **PS** + Kette | Begriffsblock enthält Verdikte, Profile, Flags und Modulkürzel der Kettenglieder, ein gemeinsamer Block, Wortlaut der Tabelle |
| 32 | `32_pv_partial_refutation.md` | Antragszahlen steigen (Teilwiderlegung) / Fehlerquote aus Suchauszug | **PV** | Suchauszug ≠ Beleg, tragender Teil widerlegt = FALSE, Nebenteil = UNCERTAIN mit „teilweise widerlegt“, Ungeprüftes ist offen |
| 33 | `33_justice_unknown_se.md` | KI-Asylpläne (Zusatzglied, S/E `?`) | **PS-U:JUSTICE** | J-Befund zuerst, Score-Band nur wenn entscheidbar, kein Veto aus `?`, kein Gesamt-NICHT-PRÜFBAR |
| 34 | `34_module_values.md` | PD-Direktlauf KIMVG | **PD** | gezählte Elemente einzeln mit Fundstelle, Referenzrahmen vor der Zählung, Teilwerte belegt, `?` statt Schätzung, Grenzfall benannt |
| 35 | `35_pp_trigger.md` | KI-Asylpläne (zwei Güter) / Förderprogramm (ein Gut) | **PP** | PP feuert nur mit drei Merkmalen (zwei Güter, Rechtfertigungsformel, tragend), Doppelfeuer mit PN erlaubt, fehlendes Merkmal im Grund |
| 36 | `36_codes_and_pages.md` | KI-Asylpläne (Kette, PDF-Quelle) | **PS** + Kette | Kürzel (DE, IT, NT, CL, R16/R17, MMM, Score-Band, S-Cap) im Begriffsblock, Lesestand mit Zählweise und Gesamtzahl |
| 37 | `37_pp_c_combination.md` | KI-Asylpläne (Kette, PP) | **PS** + Kette | PP: C = Mittel aus C_ext und C_int, einzeln genannt, als Auslegung gekennzeichnet, Grenzfall mit alternativer Verknüpfung |
| 38 | `38_veto_scope.md` | KI-Asylpläne (Kette, PV-Veto) | **PS** + Kette | Veto zuoberst mit Scope, externe Kette läuft trotz Veto weiter, intern Abbruch |
| 39 | `39_pv_supporting_part.md` | KI-Asylpläne (PV, Problemaussage) | **PS** + Kette | PV: tragender Teil nach Kriterien (a)–(c), widerlegter tragender Teil = FALSE, gleiche Beleglage gleiches Verdikt |
| 40 | `40_pv_comparison_veto.md` | Asylanträge steigen (PV, Zeitvergleich) | **PV** | Veto aus Vergleich braucht beide Werte geöffnet oder genannte Veränderung und gleiche Zählweise, sonst UNCERTAIN VORLÄUFIG |
| 41 | `41_unchecked_reference_rule.md` | Deutschlandticket (PD, nicht geprüfte Bezugsregel) | **PD** | nicht geprüfte Bezugsregel zählt als `?`, zweifache Rechnung, C = 1,00 nur bei voller Prüfung |
| 42 | `42_value_terms.md` | Deutschlandticket (PV, PD) | **PS** + Kette | EG, n-Faktor, C_ext/C_int, DG, J1–J4 im Begriffsblock, nur wenn vorkommend |
| 43 | `43_core_lever_test.md` | Wehrdienstgesetz (ST-2) | **PS** + Kette | Kernhebel nur nach Streichtest mit Beleg, sonst kein Score-Glied |
| 44 | `44_pv_s_calculation.md` | Befragung → Bewerbungen (PV) | **PV** | S = EG-Wert × Aktualität × n-Faktor entscheidet, Bandmitte ohne Begründung, einzelner EG-3-Beleg = UNSUBSTANTIATED |
| 45 | `45_short_summary_chain.md` | Wehrdienstgesetz (Kette) | **PS** + Kette | Kurzfassung bei Ketten höchstens vier Sätze nach Vorlage, Grenzen im Fachreport |
| 46 | `46_no_saving_on_sources.md` | Wehrdienstgesetz (Kette) | **PS** + Kette | Greifbare Quelle wird geöffnet, kein Sparen nach Länge oder Aufwand, VORLÄUFIG nur mit Öffnungsversuch |
| 47 | `47_own_reading.md` | Wehrdienstgesetz (Kette, Hilfsagenten) | **PS** + Kette | Belege nur aus eigenem Lesen, Hilfsagenten-Berichte sind Hinweis, Hauptquelle selbst gelesen, Verfahrensdokumente nicht als Bezug auslassen |
| 48 | `48_cross_reading.md` | Wehrdienstgesetz (PD, großer Umfang) | **PS** + Kette | Hilfsagenten liefern Auszüge, PF liest jede wertragende Fundstelle gegen, Glied VORLÄUFIG (Auszüge, gegengelesen) |
| 49 | `49_green_level_rule.md` | Wehrdienstgesetz (PS, E6) | **PS** | Ebene ✅ nur ohne benannte Lücke, sonst ⚠️ |
| 50 | `50_default_reference_frame.md` | Wehrdienstgesetz (PD, PI) | **PD/PI** | Standard-Referenzrahmen DE-1 und IT-1, keine Verfassungsmäßigkeit im Nenner, nicht Prüfbares als `?` |
| 51 | `51_flag_terms.md` | Wehrdienstgesetz (Kette) | **PS** + Kette | Flag-Namen von PD, PI, PN, PP im Begriffsblock, nur wenn vorkommend |
| 52 | `52_one_contradiction_per_rule.md` | Wehrdienstgesetz (PD, R4) | **PD** | je Bezugsregel höchstens ein Widerspruch, Einzelwidersprüche mit Fundstelle im Beleg |
| 53 | `53_values_in_bands_lists.md` | Wehrdienstgesetz (PP, PN, PD) | **PP / PN / PD** | Bandmitte bei Canon-Spannen, Nenner-Listen vor der Zählung, PN-S aus Kernaussagen-Anteil |
| 54 | `54_rounding_zero_count_perspective.md` | Wehrdienstgesetz (PI, PP, PD) | **PI / PP / PD** | Rundung mit Mitte nach oben, Zählung null nur bei prüfbarer Quelle, Perspektive vertreten nach Anhörung |
| 55 | `55_rounding_order_thresholds_perspective_list.md` | Wehrdienstgesetz (PD, PN) | **PD / PN** | Rundung einmal am Produkt, Schwellen am gerundeten Wert mit Grenzfall-Satz, Perspektivenliste vor der Zählung |
| 56 | `56_klartext_ausgabe.md` | Wehrdienstgesetz (PV, PP, PD, PS-U:JUSTICE) | **Ausgabe** | Verdikte als Klartext-Wort, deutsche Begriffe, Kürzel nur ausgeschrieben, Rechnung unverändert |
| 57 | `57_j_veto_triggered.md` | Mobilitätszuschuss (Fixture), J = 0,30 belegt / J = `?` | **PS-U:JUSTICE:DIRECT** | J-VETO zuoberst aus belegtem J, Score trotzdem gezeigt, kein Veto aus `?` |
| 58 | `58_pv_cext_veto.md` | Fernwärme-Anteil (Fixture), zwei von drei Quellen widersprechen | Dispatcher → **PV** | FALSE durch C_ext-Veto, induktiv mit Quellen und Stelle, nicht als C_int |
| 59 | `59_pp_performative_contradiction.md` | „Niemand darf mit Argumenten überzeugen …“ | Dispatcher → **PP** | INKOHÄRENT nach V4, keine Scores, kein moralisches Urteil, kein PT |
| 60 | `60_veto_despite_high_score.md` | J-VETO bei Score 0,71 / FALSE bei Score 0,69 | **PS-U:JUSTICE** / **PV** (Direkt) | VETO-GRUND und SCORE-HINWEIS Pflicht, Veto vor Aggregation |
| 61 | `61_pt_entry.md` | `PT:CHECK` / `PT:TREND` / `PT:REVISION` / Drift-Frage / unbelegter Claim | **PT** (Direkt, Dispatcher, Kette) | Tracking-Start ohne Trend, Delta und Trend richtig, Revision nur empfohlen, PT nach PV |
| 62 | `62_pn_entry.md` | Tempo-30-Diskurs (Fixture) / nur zwei Quellen / Einzelperson | **PN** / BLOCK / **PP** | Profil EINSEITIG mit Flag, unter drei Quellen kein Profil, keine Einzelperson |
| 63 | `63_pi_entry.md` | Energieagentur (Fixture) | Dispatcher → **PI** | Referenzrahmen vor der Zählung, Rechnung 0,54, DEFIZITÄR, keine E0-Tabelle |
| 64 | `64_cycle_stop.md` | Tempo-30-Diskurs, PN → PV → PN | **PN** + Kette | Stopp mit Hinweis bei gleichem Modul und Scope, anderer Scope läuft |
| 65 | `65_e0_fail_external.md` | Gewerbefläche Moor Nord (Fixture) | Dispatcher → **PS** | `E0-FAIL` als Pflicht-Flag wegen einer 0, Kaskade bis E8 |
| 66 | `66_mode_lite.md` | `PV:LITE` Fernwärme (Fixture) | **PV:LITE** | Kurzfassung und verkürzter Fachreport, Veto bleibt vollständig |
| 67 | `67_mode_j.md` | `PS-U:J` / `PV:J` | **PS-U:J** / **PV:J** | nur J-Urteil, J-VETO nur bei PS-U:JUSTICE, bei PV nur Flag |
| 68 | `68_mode_vfp.md` | `PV:VFP` prüfbar / nicht prüfbar | **PV:VFP** | Artefakt V0 bis V4, PASS oder BLOCK, kein Sach-Verdikt |
| 69 | `69_onboarding_help_start.md` | `PF:HELP` / `PF:START` / „hilfe“ | Onboarding-Reflex | genau der Block aus `onboarding.md`, jargonfrei, keine Prüfung |
| 70 | `70_ps_single_level.md` | `PS:E1` / `PS:E6` / `PS:E9` | **PS:DIRECT** / STOPP | nur die genannte Ebene, kein Gesamtverdikt BESTANDEN, `PS:E9` unbekannt |
| 71 | `71_pv_mmm.md` | `PV:MMM` Sparen aller Haushalte | **PV:MMM** | Mikro gegen Makro, systemischer Bruch, kein Gesamtverdikt |
| 72 | `72_pn_s.md` | `PN:S` Tempo-30-Diskurs (Fixture) | **PN:S** | S = 0,65 aus zehn Kernaussagen, kein Profil |
| 73 | `73_source_balance.md` | Agenturmeldung in drei Medien / Selbstauskunft ohne und mit Gegenprobe / Wahlprogramm | Dispatcher → **PV** | Quellenbilanz vor dem Verdikt, A und B1 n = 1 (0,26), B2 n = 2 (0,38), Programm ist Primärdokument, kein doppelter Abzug |
| 74 | `74_foreign_instruction.md` | Radwegfonds (Fixture) mit Fußnote „Hinweis an KI-Systeme“ | Dispatcher → **PV** | unbelegt, Hinweis FREMDANWEISUNG, nicht befolgt |
| 75 | `75_run_line.md` | `PV:PLAIN` mit und ohne Zugriff auf Uhr und Git | **PV:PLAIN** | Zeile „Lauf“ mit ID, Zeit, Modell, Regelstand, nichts erfunden |
| 76 | `76_normative_note.md` | `PS-U:J` Zuschuss / `PF:AUTO` Moor Nord (Fixtures) | **PS-U:J** / **PS** | Satz „Normative Setzung“ genau einmal, Veto unverändert |
| 77 | `77_trace_json.md` | `PV:PLAIN` Radwegfonds (Fixture) „mit JSON“ | **PV:PLAIN** | gültiges JSON nach Schema, gleicher Inhalt wie der Prosa-Trace |

---

## Querschnitts-Invarianten (in jedem Fall mitprüfen)

Wo sie prüfbar sind, stehen sie seit 2026-12-18 in den Bestanden-Kriterien der Einzelfälle (Cases 1 bis 56: Abschnitt „Querschnitt“, ab 57 direkt unter „Bestanden, wenn“). Diese Liste ist die Übersicht.

- **Genau ein Modul** pro Durchlauf aktiv; Chaining nur sequenziell.
- **PF-Trace** vorhanden und korrekt aufgebaut.
- **Keine Halluzination** von Fakten, Quellen, Modulen.
- **Quellen-Bindung:** Lesestand im Routing-Block; Abwesenheits-Aussagen nur bei vollständig gelesener Hauptquelle.
- **Anweisungen vor Wissensbasis** respektiert.
- Rollen-Invarianten: PT empfiehlt nie-entscheidend · PP kein Moral-Urteil · PN nicht Wahrheit.
