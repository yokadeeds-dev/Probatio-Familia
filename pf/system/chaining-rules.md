# system/chaining-rules.md — Chaining-Regeln

**Version:** PF v1.1.0
Chaining = **sequenzieller Modulwechsel**. Nach jedem Modul-Durchlauf läuft ein Chaining-Check. Es ist **niemals** mehr als ein Modul gleichzeitig aktiv.

---

## 1. Grundregel

- **Sequenziell, nie parallel.** Modul A muss seinen Durchlauf (inkl. Verdikt) abschließen, bevor Modul B startet.
- **Ein Trigger → ein nächstes Modul.** Mehrere Trigger werden **nacheinander** abgearbeitet (A→B→C), nicht gebündelt. Abarbeiten heißt **ausführen**, nicht auflisten (§1a).
- **PT orchestriert.** PT kann Modulwechsel **empfehlen** und entscheidet nie das Sach-Verdikt. Als Direktmodus (`PT:CHECK`) und bei Typ „Zeit/Drift“ ist PT zulässiger Einstieg (Drift-Befund plus Verweis auf das Fachmodul).
- **Veto und Kette** *(Regellücke aus dem Testlauf 2026-11-30, DEC 38)*. Ein Veto in einem Glied bestimmt **dessen Verdikt** und dominiert die Gesamtausgabe (steht zuoberst). **Intern** (Provolution) endet die Kette dort. **Extern** (Standard) läuft sie weiter, alle ausgelösten Trigger werden als Glieder ausgeführt (`invariants.md` §2a, §1a Nr. 6); ein Veto in einem Glied ersetzt kein anderes Glied. Das Veto gilt für den Scope seines Glieds (Claim, Maßnahme, Argument) und wird bei jedem anderen Glied, das denselben Gegenstand berührt, genannt.

## 1a. Umfang und Reihenfolge der Kette *(Regellücke aus dem Testlauf 2026-11-28)*

1. **Alle ausgelösten Trigger laufen.** Ausnahme: begrenzte Modi (`modes.md` §4), dort läuft keiner. Jeder Trigger, der im Chaining-Check feuert, wird als eigenes Glied ausgeführt. „Trigger: …, nicht ausgeführt" oder eine Rückfrage „soll ich die Kette ausführen?" ersetzt das nicht. Kann ein Glied nicht laufen (Quelle nicht greifbar, Modul-VFP scheitert), steht es trotzdem im Bericht, mit VORLÄUFIG (`invariants.md` §3a Nr. 6) oder NICHT PRÜFBAR und Grund.
2. **Scope je Glied.** Der Trigger benennt, was das Glied prüft (isolierter Claim, Framing-Aspekt, Institution, Achse). Das Glied prüft nur diesen Scope, nicht das Prüfobjekt erneut.
3. **Reihenfolge.** Zuerst die Module mit Veto (**PS-U:JUSTICE, PV, PP**), damit ein Veto früh feststeht und oben im Bericht stehen kann (§1). Danach **PS-U:STANDARD** (falls Glied nach Nr. 7), dann die übrigen in der Reihenfolge der Trigger-Tabelle §2 (PD, PI, PN), **PT zuletzt**. Das ändert keine Verdikte; intern vermeidet es Arbeit nach einem Abbruch.
4. **Warteschlange.** Trigger, die ein Glied selbst auslöst, werden hinten angehängt und in derselben Reihenfolgeregel abgearbeitet. Die Kette endet nach §5 (Veto nur intern, keine Trigger mehr, Zyklus). Ein Zyklus ist ein bereits durchlaufenes Modul mit **gleichem Scope**.
5. **Quelle.** Jedes Glied nennt seine Quelle und den Lesestand im eigenen Abschnitt (`invariants.md` §3a gilt je Glied). Welche Quellen ein Glied braucht, regelt Nr. 8.
6. **Prüfkontext.** Intern endet die Kette nach einem Abbruch (`invariants.md` §2a). Extern läuft sie vollständig.
7. **PS-U ist das Score-Glied der Einzelmaßnahme** *(Regellücke aus dem Testlauf 2026-11-28)*. PS bewertet die Kaskade, die SEC-J-Score-Bewertung leistet PS-U (`ps.md`, Kopf). Ist das Prüfobjekt oder ein abgrenzbarer Teil davon eine Einzelmaßnahme (ST-3), läuft der in V4 bestimmte PS-U-Modus **einmal** als Glied mit dem Scope „Maßnahme als Ganzes":
   - Primär-Achse 1–9 oder „keine der 10 Achsen" (`dispatcher.md` §2a Nr. 6) → **PS-U:STANDARD** als Score-Glied. **PS-U:JUSTICE** läuft nur zusätzlich, wenn Achse 10 als Sekundär-Achse ernsthaft berührt ist (`dispatcher.md` §2a Nr. 3), dann mit dem Scope „Achse 10".
   - Primär-Achse 10 → **PS-U:JUSTICE** als Score-Glied. STANDARD läuft dann nicht zusätzlich.
   - **PS-U:JUSTICE als Zusatzglied hängt nicht am Score-Glied.** Es feuert nach §2a, wenn ein benennbarer, tragender Gegenstand Achse 10 ernsthaft berührt, und trägt dessen Scope („Achse 10: Regelung X"). Es kann deshalb auch laufen, wenn das Score-Glied entfällt (ST-1, Bündel ohne Kernhebel). Ohne benennbaren Gegenstand läuft es nicht, Achse 10 wird dann über E5 (R16) und E8 (R17) geprüft.
     **Werte im Zusatzglied** *(Regellücke aus dem Testlauf 2026-11-28)*: **J** wird immer neu und für den Scope des Zusatzglieds bewertet (`output-contract.md` §4b). **S, E, C** werden **vom Score-Glied übernommen**, wenn dessen Scope mit dem des Zusatzglieds **identisch** ist (beide „Maßnahme als Ganzes“). Der Bericht nennt dann „S/E/C übernommen aus <Glied>, Scope identisch“, nichts wird doppelt bewertet. Ist der Scope des Zusatzglieds **enger oder anders** (Teilregelung, Kernhebel, Regelung X) oder gibt es kein Score-Glied, werden S, E, C **für diesen Scope neu bewertet** nach §4b (Beleg, `?` statt Schätzung, zweifache Rechnung). Übernommene und neu bewertete Werte werden im Bericht gekennzeichnet, nie ungekennzeichnet gemischt. Der Score des Zusatzglieds nutzt die JUSTICE-Gewichte. Das J-Veto gilt für den Scope des Zusatzglieds und bleibt absolut (`psu-justice.md`).
     **Zusatzglied bei `?` in S/E** *(Testlauf 6, 2026-11-30)*: Fehlen S oder E (z. B. Teilregelung vor Inkrafttreten), meldet das Glied den **J-Befund** aus dem belegten J und das Score-Band nur, wenn es entscheidbar ist (`psu-justice.md`, Abschnitt „Zusatzglied bei `?` in S oder E“). Ein `?` löst kein J-Veto aus.
   - Welcher Typ vorliegt, bestimmt `dispatcher.md` §2b. Bei **ST-3** läuft das Score-Glied. Bei **ST-2** (und dem Maßnahmenanteil eines ST-4) läuft es nur für einen **Kernhebel**, der das Bündel trägt, mit Scope „Kernhebel". Bei **ST-1** und bei einem Bündel ohne Kernhebel entfällt es. Die übrigen Trigger laufen wie gewohnt.
   - **Streichtest für den Kernhebel** *(Regellücke aus Testlauf 9 und 13, 2026-12-01: derselbe Fall galt einmal mit, einmal ohne Kernhebel)*: Ein Hebel ist Kernhebel, wenn die übrigen Hebel ihren Gegenstand oder Zweck verlieren, sobald er gestrichen wird (sie setzen ihn voraus). Dass ein Hebel im Titel oder zuerst genannt ist, genügt nicht. Lässt sich jeder Hebel einzeln streichen, ohne dass ein anderer sinnlos wird, gibt es keinen Kernhebel, und das Score-Glied entfällt. Der Bericht nennt den Streichtest und den Beleg (z. B. ein einzeln gestrichener Artikel).
   - Es läuft **nach dem PS-Verdikt, auch nach FALSIFIZIERT**, wenn der Kontext extern ist. Intern entfällt es nach einem Abbruch (§1a Nr. 6). Ein Glied, das PS-U selbst nicht berechnen kann, steht mit NICHT PRÜFBAR und Grund da (Nr. 1).
8. **Quellen je Glied** *(Regellücke aus dem Testlauf 2026-11-28: PN scheiterte an der Mindestquellenzahl, obwohl Zweitquellen greifbar waren)*.
   - **Eigene Quellen.** Jedes Glied bestimmt seine Quellen aus dem Prüfobjekt **seines Moduls** und dessen Prüfpfad (PN: Diskursquellen nach Narrativ-Typ, PV: Belege zum Claim, PD: Verfahrensdokumente, PI: Organ- und Mandatsdokumente). Die Hauptquelle des PS-Laufs ist Eingang, kein Ersatz.
   - **Für PN sind Zweitquellen das Prüfobjekt.** Medien, Kommentare und Stellungnahmen sind dort das Material, das auf Rahmung geprüft wird. Für Tatsachenfragen bleiben sie nur Hinweis (`invariants.md` §3a Nr. 4), PN bewertet Framing, nicht Wahrheit.
   - **Beschaffen vor Blockieren.** Verlangt das Modul eine Mindestzahl (PN: mindestens 3, Ziel 5), beschafft das Glied die fehlenden Quellen selbst (`invariants.md` §3b Nr. 3): zuerst aus den im Lauf bereits gelesenen Zweitquellen, dann durch Suche. Es nennt Thema, Zeitraum, Quellenliste und Suchweg im Abschnitt.
   - **Teilweise genügt mit Hinweis.** Liegt die Zahl über dem Minimum, aber unter dem Ziel (PN: 3–4), läuft das Glied mit Einschränkungshinweis, das Profil gilt unter Vorbehalt.
   - **Erst dann NICHT PRÜFBAR.** Erreicht das Glied das Minimum auch nach der Suche nicht, steht es mit NICHT PRÜFBAR, „n = k von mind. m", den gefundenen Quellen und dem Suchweg da. Das ist der BLOCK der Modul-Spec, nicht ein stilles Weglassen.

---

## 2. Trigger-Tabelle (kanonische Modulkopplung)

**Routing/Entry (PS):**
| Im Modul … | Befund/Trigger | … weiter zu |
|---|---|---|
| PS | faktische Behauptung | **PV** |
| PS | politischer Beschluss/Prozess | **PD** |
| PS | Institution / Machtkonzentration (E8) | **PI** |
| PS | Diskurs/Framing | **PN** |
| PS | Wert-/Prinzipienkonflikt | **PP** |
| PS | Maßnahme Achse 1–9 / Achse 10 | **PS-U:STANDARD / PS-U:JUSTICE** |

**Drift-Kopplung → PT** (automatische Aktivierung auf Struktur-Flag):
| Im Modul … | Trigger | … weiter zu |
|---|---|---|
| PV | UNSUBSTANTIATED · CANON_CONFLICT · n=1+EG-1 | **PT** |
| PD | STRUKTURELLER WIDERSPRUCH | **PT** |
| PI | STRUKTURELLE INKONSISTENZ | **PT** |
| PN | STRUKTURELLE AUSBLENDUNG | **PT** |
| PP | KONTROVERS · INKOHÄRENT (etabliertes Argument) | **PT** |
| PT | Kanonrevisions-Empfehlung | **CANON** (nur mit manueller Bestätigung) |

**Normativ-Kopplung → PP:**
| Im Modul … | Trigger | … weiter zu |
|---|---|---|
| PV | V0 Typ B/C (philosophisch/normativ) | **PP** |
| PD | normative Begründung | **PP** |
| PI | Leitbild-Kohärenz | **PP** |
| PN | normatives Rahmenargument | **PP** |

**Weitere:** PV faktisch-aber-gerahmt → PN · PI Machtkonzentration → PS (E8) · PN gerahmte Tatsache → PV.

### 2a. Wann ein Trigger feuert (Feuerschwelle) *(Regellücke aus dem Testlauf 2026-11-28)*

Die Tabelle in §2 sagt, **wohin** ein Befund führt, nicht, **ab wann** er zählt. Ein Trigger feuert, wenn beides zutrifft:
1. **Benennbarer Gegenstand.** Das Material enthält einen konkreten Gegenstand, den das Glied prüfen kann (Claim, Framing-Begriff, Verfahrensschritt, Organ, Wertkonflikt). Ohne benennbaren Scope kein Glied (§1a Nr. 2).
2. **Tragend.** Der Gegenstand berührt die Tragfähigkeit: Er steht in Ziel, Kernbegründung oder Wirkbehauptung der Quelle, **oder** eine kritische Ebene (E1/E3/E6/E8) ist wegen ihm ⚠️ oder ❌. Beiläufige Randbemerkungen feuern nicht.

Je Modul:

| Modul | Feuert bei | Feuert nicht bei |
|---|---|---|
| **PV** | prüfbare Tatsachen- oder Kausalbehauptung mit Zahl oder Wirkversprechen, die tragend ist | Meinung, Wertung, nicht prüfbare Prognose (→ PP/PN) |
| **PD** | Auffälligkeit im Zustandekommen: Eil- oder Fristverkürzung, fehlende oder ausgeschlossene Beteiligung, abweichender Beschlussweg | Routineverfahren ohne Auffälligkeit |
| **PI** | neues Organ, Befugniserweiterung, fehlende Aufsicht, Zuständigkeitsfrage, ⚠️/❌ in E8 mit Machtbezug | Zuständigkeit klar und unverändert |
| **PN** | belegter Rahmungsbefund (siehe unten): Rahmung als Argument („alternativlos", Sprecherzuschreibung „sagen die Befürworter"), ⚠️/❌ in E3 durch Framing | bloße Berichterstattung über das Vorhaben ohne Rahmungsbefund |
| **PP** | belegter Normativbefund (siehe unten): zwei Güter im Konflikt, Rechtfertigungsformel, tragend | reine Sachfrage, nur ein Gut |
| **PS-U:JUSTICE** (Zusatz, §1a Nr. 7) | Verteilungs-, Zugangs- oder Gleichbehandlungswirkung einer benennbaren Regelung auf eine abgrenzbare Gruppe | bloße Betroffenheit ohne Verteilungswirkung |
| **PT** | Drift-Trigger der Tabelle in §2 | kein Drift-Befund |

**Auswahl bei PV:** Gibt es viele tragende Claims, läuft **ein PV-Glied je Claim, höchstens drei**, gereiht nach (a) trägt eine kritische Ebene, (b) steht in Titel, Ziel oder Begründung, (c) Reihenfolge der Quelle. Die übrigen stehen als Liste „nicht geprüft (Auswahl)" im Chaining-Abschnitt, nie stillschweigend weggelassen.

**PN-Rahmungsbefund** *(Regellücke aus dem Testlauf 2026-11-28: „Klimakomponente" als Leistungsname feuerte unklar)*. PN feuert nur bei einem **belegten Rahmungsbefund**: ein wörtliches Zitat mit Fundstelle, das alle drei Merkmale trägt:
1. **wertend oder deutend**, nicht beschreibend;
2. **als Argument oder Begründungsersatz gebraucht** („alternativlos", „unverzichtbar"): Es soll überzeugen, statt etwas zu belegen;
3. **Alternativen, Betroffene oder Kosten ausblendend**, oder die Entscheidung als gesetzt darstellend.

Kein Rahmungsbefund sind **amtliche Bezeichnungen, Rechtsbegriffe, beschreibende Eigennamen und Fachbegriffe** („Wohngeld-Plus", „Klimakomponente" als Name einer Leistungskomponente). Eine amtliche Bezeichnung mit Wertung („Gute-Kita-Gesetz") feuert nur, wenn die Quelle oder der Diskurs sie **ausdrücklich als Argument** benutzt. Im Zweifel feuert PN nicht, und die Chaining-Check-Tabelle nennt den Zweifel in der Spalte „Grund".

**PP-Normativbefund** *(Regellücke aus Testlauf 6 und 7, 2026-11-30: PP feuerte in Lauf 6 und feuerte in Lauf 7 „knapp nicht“, obwohl dieselbe Formulierung „unverzichtbar“ zugrunde lag)*. PP feuert nur bei einem **belegten Normativbefund**: ein wörtliches Zitat mit Fundstelle, das alle drei Merkmale trägt:
1. **Zwei benennbare Güter im Konflikt.** Die Quelle berührt ein Schutz- oder Grundgut (Datenschutz, Gleichbehandlung, Freiheit, Eigentum, Asylrecht usw.; erkennbar an einem E5/E8-Befund oder einer Schutzvorschrift in der Quelle selbst) und rechtfertigt den Eingriff mit einem anderen Gut (Effizienz, Sicherheit, Kosten).
2. **Rechtfertigungsformel.** Die Maßnahme wird als notwendige Folge dargestellt („unverzichtbar“, „erforderlich“, „alternativlos“, „es bleibt nichts anderes“), ohne die Abwägung auszuführen, oder die Abwägung steht als Behauptung da.
3. **Tragend.** Die Rechtfertigung steht in Ziel oder Kernbegründung oder trägt eine kritische Ebene.

**Abgrenzung zu PN.** Dasselbe Zitat kann **beide** Glieder auslösen, weil sie Verschiedenes prüfen: PN, **wie** das Vorhaben dargestellt wird (Rahmung), PP, **ob die Rechtfertigung als Argument trägt** (Struktur, Fehlschlüsse, Abwägung). Ein Glied „verbraucht“ das Zitat nicht. Fehlt Merkmal 1 (nur ein Gut, reine Sachfrage), feuert nur PN oder PV. Im Zweifel feuert PP nicht, und die Chaining-Check-Tabelle nennt den Zweifel und das fehlende Merkmal in der Spalte „Grund“.

**Der Chaining-Check ist sichtbar:** Der Fachreport enthält nach dem Verdikt eine Tabelle mit einer Zeile je Modul (PS-U, PV, PD, PI, PN, PP, PT): *feuert / feuert nicht, Grund, Scope*. So lässt sich nachvollziehen, warum ein Glied fehlt.

---

## 3. Modulwechsel-Format

Ein Chaining-Schritt wird im PF-Trace **angehängt**, nicht verschachtelt:

```
PF-Trace: <Eingang> → VFP-Dispatcher [Maßnahme, Achse 2] → PS-U:STANDARD → BEDINGT TRAGFÄHIG
          → Chaining[→PV]: <isolierter Claim> → UNCERTAIN
          → Chaining[→PN]: <Framing-Aspekt> → EINSEITIG
```

Im Fachreport bekommt jedes verkettete Modul einen **eigenen abgeschlossenen Abschnitt** mit eigenem Verdikt, der mit einem Klartext-Satz schließt. Keine Vermischung. Die Kurzfassung bei Ketten regelt `output-contract.md` §1.

---

## 4. PT-Verhalten (Tracking, nicht Entscheiden)

- PT ist das **orchestrierende Drift-Modul**. Es stellt fest, *ob* etwas über Zeit inkonsistent ist oder driftet, und **empfiehlt**, welches Fachmodul die Sachprüfung übernimmt.
- PT vergibt **kein** Sach-Verdikt (kein VERIFIED/TRAGFÄHIG/KONFORM/…). PT-Output ist immer eine **Empfehlung** plus Drift-Befund.
- `PT:CHECK` im Direktmodus: reine Drift-/Konsistenzanalyse; das Ergebnis verweist auf das zuständige Fachmodul, übernimmt dessen Urteil aber nicht.
- PT darf nie das letzte Glied einer Kette sein, wenn eine Sachprüfung aussteht — es reicht weiter.

---

## 5. Abbruch- und Endbedingungen

Die Kette endet, wenn:
1. ein **Veto** greift **und** der Kontext ist intern (Abbruch, Veto dominiert; extern läuft die Kette weiter, siehe §1), **oder**
2. **kein** weiterer Trigger feuert (alle Aspekte bedient), **oder**
3. ein **Zyklus** droht (ein bereits durchlaufenes Modul würde mit gleichem Scope erneut betreten) — dann Stopp mit Hinweis statt Schleife.

Jede beendete Kette schließt mit einem konsolidierten PF-Trace über alle Glieder.
