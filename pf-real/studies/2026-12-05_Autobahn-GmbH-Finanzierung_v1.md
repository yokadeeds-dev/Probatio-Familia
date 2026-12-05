# PF:REAL — Änderung der Finanzierung der Autobahn GmbH (BT-Drs. 21/8868) · v1

**Lauf:** 2026-12-05 · Agent `pf-real` v0.5.2 · Vollmodus
**Status:** Baseline für spätere Re-Audits (`PF:REAL:PT`) nach Ausschussbericht und 2./3. Lesung
**Ergebnis:** PS-U:STANDARD 0,46 DEFIZITÄR · Grenzfall J = 0,475, gerundet 0,50, daher kein J-VETO · PD-Zweitlauf 0,56 DEFIZITÄR (vorläufig)
**Nachträge 2026-12-05:** (1) Abgleich mit dem geleakten PD-Gutachten (Spiegel, um den 22.11.2026), Verdikt unverändert; (2) Kosten vergleichbarer Gutachten und Beratungsaufträge. Siehe Ende der Datei
**Prüfunterlagen:** amtliche PDFs (Bundestag, Bundesrat, Anhörung), für den Lauf lokal als Text extrahiert, nicht im Repo. URLs stehen im Beitrag.

```
═══════════════════════════════════════════════════════════
PROBATIO · IM REALBETRIEB
═══════════════════════════════════════════════════════════

METADATEN
─────────
Maßnahme        : Entwurf eines Gesetzes zur Änderung der Finanzierung der
                  Infrastrukturgesellschaft für Autobahnen und andere
                  Bundesfernstraßen (Infrastrukturgesellschafts-Finanzierungs-
                  Änderungsgesetz), Regierungsentwurf
Zuständig       : Bundesregierung / Bundesministerium für Verkehr (BMV, federführend)
Status          : Parlamentarisch (überwiesen; Verkehrsausschuss federführend,
                  Haushaltsausschuss auch nach § 96 GO-BT; Anhörung am 23.11.2026;
                  BR-Stellungnahme und Gegenäußerung liegen vor; zustimmungs-
                  bedürftig: nein, laut DIP)
Datum           : 2026-12-05
Version         : v1
Modul           : PS-U:STANDARD (Hauptlauf) + PD (Zweitlauf, vorläufig)
Modul-Quelle    : Manuell. Begründung: Das Auto-Routing (Gesetzgebung) ergäbe PD.
                  PD prüft laut Kanon aber „Nicht ob das Ergebnis richtig ist –
                  sondern ob der Prozess ausreichend fundiert, effizient begründet,
                  widerspruchsfrei und gerechtigkeitssensibel war"
                  (canon/11_Probatio_Deliberativa_v1.0.md §0). Der Prozess ist offen
                  (Ausschussbericht sowie 2./3. Lesung stehen aus). Die Frage nach der
                  Tragfähigkeit des Inhalts gehört zu PS-U.
                  VFP-V4: Primär-Achse 6 · Mobilität (Cluster II) → PS-U:STANDARD
                  (Auto). Sekundär-Achse: 10 Gerechtigkeit (Generationen, Bund–Länder).
Trigger         : [✗] Offizielle PM: BMV-PM 093 nur aus einer Fußnote bei Beckers
                      bekannt, nicht gelesen [UNVERIFIZIERT]
                  [✓] Parlamentarische Befassung:
                      BT-Drs. 21/8868, https://dserver.bundestag.de/btd/21/088/2108868.pdf
                      BT-PlPr 21/106, S. 13444C–13453C (1. Beratung, Überweisung),
                      https://dserver.bundestag.de/btp/21/21106.pdf
                      BT-Drs. 21/9549, https://dserver.bundestag.de/btd/21/095/2109549.pdf
Tags            : Verkehrsinfrastruktur · Haushalt/Schuldenregel · Bund / Länder ·
                  BMV, Autobahn GmbH, BALM, Bundesrat, Verkehrs- und Haushaltsausschuss
Score-Schema    : v1.0

═══════════════════════════════════════════════════════════
BLOCK 1 · BEFUND
═══════════════════════════════════════════════════════════

Verfahren: BR-Drs. 592/26 vom 09.10.2026 („besonders eilbedürftig"),
BT-Drs. 21/8868 vom 02.11.2026, 1. Beratung am 06.11.2026 mit Überweisung,
BR-Stellungnahme am 20.11.2026 (1070. Sitzung), öffentliche Anhörung im
Verkehrsausschuss am 23.11.2026, Gegenäußerung (BT-Drs. 21/9549) am 02.12.2026.
Der Normtext von 21/8868 stimmt inhaltlich mit 592/26 überein. Die Abweichungen
sind redaktionell.

Ziel laut Vorblatt A: Der Koalitionsvertrag vereinbare, „dass zukünftig eine
überjährige, flexible und verlässliche Finanzierung der Autobahn GmbH garantiert
wird", in einem „Drei-Säulen-Modell aus Haushaltsmitteln, Nutzerfinanzierung und
privatem Kapital". Die Autobahn GmbH „soll begrenzt kreditfähig werden". Bisher
wird sie ausschließlich aus dem Bundeshaushalt finanziert (§ 7 Abs. 1 InfrGG).
Vorblatt C: „Es bestehen keine Alternativen zu den in diesem Entwurf getroffenen
Regelungen."

Normtext:
• Art. 1 (gilt ab dem Tag nach der Verkündung), § 7 InfrGG:
  – Die GmbH darf Kredite aufnehmen und Anleihen begeben.
  – Die Mittel dienen nur Investitionen „einschließlich der damit im
    Zusammenhang stehenden Planungsaufwendungen"; Kontokorrentkredite sind
    ausgenommen.
  – Kreditgeber dürfen sich nicht an der GmbH beteiligen.
  – Der Schuldendienst setzt erst mit Art. 2 ein.
  – „Der Bund übernimmt … weder unmittelbar noch mittelbar den Schuldendienst
    und übernimmt keine Sicherheiten … keine Bürgschaften, Garantien,
    Patronatserklärungen". Eine Belastung der Autobahnen ist ausgeschlossen.
• Art. 2 (ab 01.01.2028), InfrGG:
  – § 5a: öffentlich-rechtliches Nutzziehungsrecht, nur zur Mauterhebung;
    nicht übertragbar, nicht belastbar, befristet bis 31.12.2057, ohne Entgelt.
  – § 7 Abs. 1: Die Maut fließt zweckgebunden an die GmbH.
  – § 7 Abs. 1a: Der Bund „kann" Haushaltsmittel geben, nicht aber für den
    Schuldendienst.
  – § 8: Finanz- und Maßnahmenplan (FMP) über fünf Jahre mit Herkunft der Mittel
    und Zustimmung des BMV. Der Bundestag erhält ihn „zur Kenntnis". Der
    Zustimmungsvorbehalt der Haushalts- und Verkehrsausschüsse entfällt
    (Art. 2 Nr. 9).
• Art. 3, BFStrMG:
  – Die GmbH wird Mautgläubigerin des Infrastruktur-Teilsatzes auf Strecken in
    Bundesverwaltung, rund 37 % des Mautaufkommens. Das BALM erhebt weiter.
  – § 11 Abs. 4 neu: Zweckbindung des Bundesanteils „für die Bundesfernstraßen
    und für Maßnahmen im Bereich Mobilität, einschließlich Maßnahmen aus dem
    Bereich Schiene".
• Art. 4, FStrBAG: Die Aufsicht über Finanzierung und Finanzmanagement geht vom
  Fernstraßen-Bundesamt (FBA) auf das BMV über.

Begründung (Auswahl):
• „Die Gesellschaft privaten Rechts hat die Kreditaufnahme auf ein Maß zu
  begrenzen, das die Erbringung des Schuldendienstes ausschließlich aus den
  verfügbaren Mauteinnahmen gewährleistet." Dieser Satz steht nur in der
  Begründung, nicht im Normtext.
• Der Bund behält „die Aufgaben- und Gewährleistungsverantwortung, also die
  Gesamtverantwortung".
• Die Entscheidung über Fremdkapital liegt „allein bei der Gesellschaft".
• Nach ESVG bleibt die GmbH im Sektor Staat.
• Rund 14.000 Bauverträge gehen einzeln über.
• Evaluierung „bis Ende des Jahres 2050", bei Bedarf früher.

Finanzen (Vorblatt D–F, Mio. €; 2028 / 2029 / 2030):
  Epl. 12 Ausgabenminderung = Maut-Mindereinnahme : 4.585 / 4.383 / 4.371
  USt Mautschuldner                                :  13,29 / 12,77 / 12,72
  USt der GmbH                                     :  418 / 398 / 360
  Ertragsteuern                                    :  100 / 100 / 100
  Vorsteuerabzug der GmbH (Mindereinnahme)         :  1.505 / 1.454 / 1.369
  Erfüllungsaufwand Bund: einmalig 23,90, jährlich 6,36. Wirtschaft: ~2.
  Nicht vorsteuerabzugsberechtigte Mautschuldner: 13,29 Mehrkosten.
  Normenkontrollrat (NKR): BALM-Mehrbedarf (~7 VZÄ) „nicht hinreichend
  plausibilisiert"; „Frist von zwei Tagen" für Verbände; der Entwurf erreichte
  den NKR „einen Tag vor Kabinettsbefassung"; Evaluation „nach etwa fünf
  Jahren" angeregt.

Bundesrat (21/9549):
• 1b/1c: Länder und Kommunen finanzierten die Maßnahme „etwa hälftig" (rund
  eine halbe Milliarde € jährlich) „ohne … angemessene Kompensation". Der
  Bundesrat fordert vollständige Kompensation.
• 2e: Verschuldungsobergrenze, Tilgungsinstrumente, Wirtschaftlichkeitsprüfung
  und parlamentarische Kontrolle.
• 2g: Bundesstraßen in Auftragsverwaltung sind nicht erfasst.
• 2h: keine privaten Betreibermodelle.

Gegenäußerung (21/9549):
• Zu 1c abgelehnt: MPK-Beschluss vom 25.06.2026; „732 Mio. Euro zusätzlich für
  die Bundesstraßen" im Jahr 2027.
• Zu 2b: Die Zweckbindung „auch für den Bereich Schiene bleibt erhalten".
• Zu 2e abgelehnt: Verweis auf „den Hinweis" zur Kreditbegrenzung. Ziel sind
  „rund 25-30 Basispunkten Aufschlag auf klassische Bundesanleihen". Steuerung
  „über einen Kreditrahmen sowie festgelegte Ziele und Kennzahlen" in der
  Eigentümerrolle.

1. Beratung (BT-PlPr 21/106):
• Minister Bilger: „Der Bund bleibt … alleiniger Eigentümer"; „Die Maut wird
  weiterhin vom Bund festgelegt".
• Vöpel (SPD): Obergrenze fehlt; der Koalitionsvertrag sehe „umfassende
  parlamentarische Kontrolle der Mittel" vor.
• Stracke (CDU/CSU): „Auch unsere Zustimmung, also die des
  Verkehrsausschusses, muss notwendig sein. Darauf haben wir uns innerhalb der
  Koalition bereits geeinigt." Diese Änderung steht noch nicht im Text.

Anhörung (Bundestag-Bericht):
• Umgehung der Schuldenregel: Beckers und Hermes bejahen, Korioth verneint.
• BRH: „nicht zustimmungsfähig"; „Langfristig verursacht sie jedoch höhere
  Kosten, ohne zusätzliche Mittel bereitzustellen."
• HDB und Pro Mobilität: grundsätzlich positiv, fordern eine gesetzlich
  gesicherte Grundfinanzierung.
• ASFINAG: „Einstiegsmodell".
• Sigl-Glöckner: „teuerstmöglicher Ansatz".

Quellen:
- BT-Drs. 21/8868 (02.11.2026), https://dserver.bundestag.de/btd/21/088/2108868.pdf
- BT-Drs. 21/9549 (02.12.2026, Vorabfassung), https://dserver.bundestag.de/btd/21/095/2109549.pdf
- BR-Drs. 592/26 (09.10.2026), https://dserver.bundestag.de/brd/2026/0592-26.pdf
- BT-PlPr 21/106, S. 13444C–13453C, https://dserver.bundestag.de/btp/21/21106.pdf
- DIP-Vorgang 340174 (Stand 2026-12-05), https://dip.bundestag.de/vorgang/gesetz-zur-%C3%A4nderung-der-finanzierung-der-infrastrukturgesellschaft-f%C3%BCr-autobahnen-und/340174
- Bericht zur Anhörung am 23.11.2026, https://www.bundestag.de/dokumente/textarchiv/2026/kw48-pa-verkehr-1233478 (gleichlautend hib 964/2026)
- Ausschussdrs. 21(15)109-A bis -G (Pro Mobilität, HDB, Korioth, Beckers,
  Sigl-Glöckner, Hermes, Kasser/ASFINAG), https://www.bundestag.de/resource/blob/…
  (Blob-Pfade in den Prüfunterlagen)
- Archive-Snapshot: noch nicht angelegt

═══════════════════════════════════════════════════════════
SKALEN-KARTE (MiMaMa-Vorfilter)
═══════════════════════════════════════════════════════════

Nano  : Einzelne Lkw-Fahrt. Der Mautsatz bleibt beim Bund. Ab 2028 geht der
        Infrastruktur-Teilsatz an die GmbH als Mautgläubigerin. Nicht vorsteuer-
        abzugsberechtigte Mautschuldner tragen künftig Umsatzsteuer darauf
        (13,29 Mio. €/a gesamt). Für Pkw-Fahrende ist keine Maut vorgesehen.
Mikro : Bauunternehmen: rund 14.000 Bauverträge gehen einzeln per
        Schuldübernahme über. Laut HDB droht ohne Gesetz ein Ausschreibungsstopp
        2027. Kapitalgeber: Kredite ohne Bundesgarantie und ohne Sicherheit an
        den Autobahnen. Transportgewerbe: neuer Gläubiger, Erstattung über das
        BALM.
Meso  : Autobahn GmbH: Einnahmekompetenz, Kreditfähigkeit, FMP, Vorsteuerabzug.
        BALM: Mehrbedarf laut NKR nicht plausibilisiert. Länder: netto
        −457 / −443 / −422 Mio. € Steuer (eigene Saldierung, s. Block 2), keine
        Kompensation; Bundesstraßen in Auftragsverwaltung sind nicht erfasst.
        Kommunen: +23 / +24 / +25 Mio. €.
Makro : Bundeshaushalt: Epl. 12 sinkt um die Mautsumme. Die nicht-investiven
        Kosten der GmbH stehen „künftig vollständig nicht mehr im Einzelplan 12".
        Gesamtstaat: Steuersaldo −974 / −943 / −896 Mio. €. Die Schulden der GmbH
        zählen im ESVG zum Staat (Begründung). Die Einordnung unter die
        Schuldenregel ist umstritten.
Meta  : Die Steuerung wandert von der jährlichen parlamentarischen Bewilligung
        zur Kreditentscheidung „allein bei der Gesellschaft" mit BMV-Zustimmung
        zum FMP; der Bundestag erhält „zur Kenntnis". Die Lernschleife ist spät
        (Evaluation bis Ende 2050). Das Zielbild ist laut ASFINAG ein
        „Einstiegsmodell".

Abwärts : Jetzt (ab Verkündung, 2027): Kreditermächtigung; Haushaltsmittel 2027
          werden laut Funke und Sigl-Glöckner durch Kredit ersetzt ·
          mittelfristig (ab 01.01.2028): Maut direkt an die GmbH,
          Umsatzsteuerwirkung bei Bund, Ländern und Kommunen, Vertragsüberleitung,
          FMP · langfristig (bis 2057): Annuitäten, laut Beckers mit Ballung der
          Lasten in den 2040er/2050er Jahren, Evaluation 2050, Ende des
          Nutzziehungsrechts am 31.12.2057.
Aufwärts: Einzelne Kreditentscheidungen ohne Garantie, aber mit erwarteter
          Bundesstützung (Korioth, Sigl-Glöckner), summieren sich zum
          Zinsaufschlag. Wachsende Zahlen mautbegünstigter E-Lkw (Sattelzug-
          maschinen 72 → 1.779, Sigl-Glöckner nach KBA) mindern die Basis, die
          den Schuldendienst tragen soll. 14.000 Einzelübernahmen summieren sich
          zum Umstellungsaufwand.

Cross-Flow : FAIL.
             (1) Meso-Bruch: Rund 47 % der Netto-Steuermindereinnahmen tragen
             die Länder ohne Ausgleich.
             (2) Kompositionsfehler: Die Entlastung des Kernhaushalts ist keine
             Entlastung des Gesamtstaats. Im ESVG zählt die Schuld zum Staat; der
             Zinsaufschlag ist für den Gesamtstaat eine Mehrlast.
Eimer      : SKALIERBAR. Die systemweite Wirkung ist durch das Gesetz gegeben.
             PROVOLUTIONÄR RELEVANT scheitert am Cross-Flow-FAIL. Höherstufung
             möglich bei Länderausgleich und gesetzlicher Lastenbegrenzung
             (Block 3).

═══════════════════════════════════════════════════════════
BLOCK 2 · PROBATIO-LAUF
═══════════════════════════════════════════════════════════

HAUPTLAUF · PS-U:STANDARD
(Kanon: canon/06_framework_extensions_v2.0_SECJ.md §3; J-Veto nach PF:REAL
Regel 18, docs/DEC_2026-12-03_PF-REAL_J-Veto_Regel-16.md)

Rechnerischer Abgleich (eigene Saldierung der Steuertabellen 21/8868, S. 16–18;
keine Aussage der Drucksache), Mio. €, 2028 / 2029 / 2030:
  Bund (nur Steuern)  : −540 / −524 / −499
  Länder              : −457 / −443 / −422   (≈ 47 % des Saldos)
  Kommunen            :  +23 /  +24 /  +25
  Gesamt              : −974 / −943 / −896
Die Epl.-12-Entlastung und die Maut-Mindereinnahme heben sich beim Bund auf.
Der Bundesrat nennt „etwa eine halbe Milliarde"; die eigene Saldierung für
Länder und Kommunen zusammen ergibt −434 / −419 / −397.

SCORES:
  S = 0,50  ·  Ableitung: Fünf Zielelemente aus Vorblatt A/B, Stand 2,5 von 5.
               (a) überjährig ✓ (Maut direkt, Kredit)
               (b) flexibel ✓ (Kredit, FMP)
               (c) verlässlich ✗ (Haushaltssäule nur „kann", § 7 Abs. 1a;
                   Haushalt 2027 ersetzt Mittel durch Kredit, Funke)
               (d) Investitionsbedarf decken ½ (BRH: „möglicherweise kurz- und
                   mittelfristig Investitionslücken schließen"; langfristig keine
                   zusätzlichen Mittel)
               (e) Schuldendienst allein aus Maut ✗ (BRH: weitere
                   Einnahmequellen nötig; Sigl-Glöckner: Mautrest 2,0–2,5 Mrd. €
                   nach Betrieb, Kreditbedarf 3,9–4,2 Mrd. €/a, „Für Tilgung
                   bliebe nichts")
               Zwischen (d) und (e) besteht ein Zielkonflikt: Hält die GmbH die
               Begrenzung aus der Begründung ein, bleibt eine Lücke beim Bedarf;
               deckt sie den Bedarf, trägt die Maut den Schuldendienst nicht.
  E = 0,40  ·  Ableitung: Die Mehrkosten gegenüber Bundesfinanzierung sind
               mehrfach belegt:
               – Zielwert der Bundesregierung 25–30 Basispunkte (21/9549 zu 2e);
               – DB-Referenz ~0,51 Prozentpunkte, knapp 900 Mio. € bis 2036 bei
                 40 Mrd. € Kredit (Sigl-Glöckner);
               – Barwert 913–4.952 Mio. € bei 0,6–1,4 % Aufschlag (Beckers,
                 Tab. 18);
               – BRH: „höhere Kosten".
               Auch ASFINAG fragt, warum nicht „direkt und günstiger über den
               Bund" finanziert wird. Der Vorsteuervorteil (1.505 / 1.454 /
               1.369 Mio. €) verschiebt Geld zwischen öffentlichen Kassen und ist
               kein Effizienzgewinn. Umstellung: Bund einmalig 23,90 Mio. €,
               jährlich 6,36 Mio. €; 14.000 Verträge.
               Gegengewicht: Überjährigkeit senkt Stop-and-go-Kosten (Kasser),
               und die GmbH spart jährlich 0,68 Mio. € (Vorblatt E.3). Für
               Deutschland ist das nicht beziffert.
  C = 0,45  ·  Ableitung: Sieben Kohärenzprüfungen, 3 von 7 erfüllt
               (0,43, gerundet 0,45):
               K1 „begrenzt kreditfähig" gegen Normtext ✗ (die Grenze steht nur
                  in der Begründung; die Gegenäußerung nennt sie selbst „Hinweis")
               K2 Trennungsprinzip gegen „Gesamtverantwortung" des Bundes ✗ (es
                  wird ein Aufschlag gezahlt, ohne dass das Risiko vollständig
                  übergeht; Korioth: Investoren erwarten Stützung)
               K3 Schuldenregel und ESVG ½ (umstritten; die ESVG-Zuordnung legt
                  die Begründung offen)
               K4 Eigentum und Privatisierungsschranke (Art. 90 GG) ✓
               K5 Zweckbindung, Kontokorrent-Ausnahme, Frist bis 2057 ✓
               K6 Steuerung ½ (FMP ✓; Zustimmungsvorbehalt gestrichen,
                  Evaluation 2050 ✗)
               K7 Skalen-Invarianz ✗ (Cross-Flow FAIL)
               Symmetrie: Provolution selbst sieht in E13 G03 eine „automatische
               Kreditermächtigung" vor, aber regelgebunden.
  J = 0,50  ·  Ableitung: Vier Teilaspekte, gleich gewichtet, 1,90 / 4 = 0,475
               (gerundet 0,50):
               a) Generationen 0,45 — Kredit nur für Investitionen, aber
                  einschließlich Ersatz verschlissener Substanz (Sigl-Glöckner);
                  vermeidbarer Aufschlag; keine gesetzliche Tilgungspflicht (die
                  Gegenäußerung verweist auf die „Wirtschaftsplanung"); Ballung
                  der Lasten (Beckers). Gegengewicht: Auch unterlassene Sanierung
                  ist „strukturelle Generationenungerechtigkeit" (E12).
               b) Bund–Länder 0,40 — ≈ 47 % des Steuersaldos bei den Ländern;
                  Kompensation abgelehnt; +732 Mio. € 2027 kommen aus dem
                  Haushalt, nicht aus dem Gesetz.
               c) Nutzer und direkt Betroffene 0,70 — nur der Lkw-Teilsatz;
                  Mautsätze bleiben beim Bund; 13,29 Mio. € für nicht
                  abzugsberechtigte Mautschuldner; keine Pkw-Maut; keine
                  vulnerable Gruppe direkt belastet.
               d) Verfügung über künftige Lasten 0,35 — Zustimmungsvorbehalt
                  gestrichen, Bundestag „zur Kenntnis", Kredit „allein bei der
                  Gesellschaft", keine gesetzliche Obergrenze, Evaluation 2050.

  J-Natur    = 0,30 (Pfad A: 0,30 / Pfad B: 0,03)
               Die Natur ist mittelbar berührt: Kredite können Neu- und Ausbau
               finanzieren (USt „Neu- und Ausbaumaßnahmen", Vorblatt D). Über
               Eingriffe entscheiden Bedarfsplan und Planfeststellung, nicht
               dieses Gesetz.
               Pfad A = max(V 0,20; K 0,20; U 0,30). U ist der Ungewissheits-
               Floor, weil kein FMP und keine Projektliste vorliegen.
               Pfad B = L 0,50 × max(S_excess 0,10; T_deprivation 0,20) ×
               Ve 0,30. Die Vermeidbarkeit liegt auf Projektebene.
               Das Naturanwalt-Standing setzt erst auf Projektebene an.
               (Kanon: j-nature/J_NATURE.md)
  J_wirksam  = min(J_Mensch, 1 − J_Natur) = min(0,50; 0,70) = 0,50

AGGREGATION: 0,30·0,50 + 0,25·0,40 + 0,30·0,45 + 0,15·0,50 = 0,46
SCORE: 0,46
VERDICT: DEFIZITÄR (überjährig und flexibel, aber nicht verlässlich; teurer als
         nötig; Lastenbegrenzung und parlamentarische Steuerung nicht im Normtext)
FLAGS: keine.
       – J-VETO HARD STOP (J < 0,50, Regel 18): nicht ausgelöst.
       – Flag SOZIALE INKONSISTENZ (J < 0,40): nicht aktiv.
       – Flag INEFFIZIENT (E < 0,40): nicht aktiv.
Grenzfall J: Ungerundet 0,475, gerundet 0,50 (Rundung auf 0,05, Mitte nach
       oben; Schwelle am gerundeten Wert). Diese Konvention stammt aus
       docs/DEC_2026-11-28_PF_Quellen-Bindung_Befehls-Stopp_E0.md Nr. 43, 57–59
       und ist hier sinngemäß übernommen. Ohne Teilaspekt d läge J bei 0,52,
       gerundet ebenfalls 0,50. Bei J = 0,45 griffe der J-VETO HARD STOP:
       Verdict J-VETO, Score 0,45. Weicht ein unabhängiger Lauf hier ab, ist
       das Streuung an der Bandgrenze (DEC Nr. 60), kein Regelanlass.
Grenzfall E: E = 0,40 liegt auf der Flag-Schwelle. Bei 0,35 griffe die Flag
       INEFFIZIENT; der Score wäre 0,45, das Verdict unverändert.

ZWEITLAUF · PD (prozessual, vorläufig: Ausschussberatung steht aus)
(Kanon: canon/11_Probatio_Deliberativa_v1.0.md §§ 4–5; Typ DE-1;
Politikfeldmodul PD-Default; Dokumentationslage: teilweise)

  S = 0,75  ·  DG-1 (mehrere Gutachten + Anhörung + Folgenabschätzung),
               Bandmitte 0,93 × Vollständigkeitsfaktor 0,80 = 0,744.
               Vertreten: BMV, Länder (Bundesrat), BRH, NKR, Staatsrecht
               (Hermes, Korioth), Ökonomie (Beckers, Sigl-Glöckner),
               Bauwirtschaft (HDB), Straßennutzer-Verbände (Pro Mobilität),
               Betreiberpraxis (ASFINAG), Beschäftigte (ver.di als
               Auftraggeberin der Beckers-Studie).
               Nicht belegt: das direkt belastete Transportgewerbe als
               Mautschuldner. Die Verbändebeteiligung mit Zwei-Tage-Frist ist
               nur über den NKR belegt; wer beteiligt war, ist offen.
  E = 0,40  ·  1 − 3 × 0,20. Verzerrungen:
               (1) Widerspruch ohne Begründung: „Es bestehen keine
                   Alternativen", obwohl Bund-Darlehen, gesicherte Kredite und
                   ein Fonds im Verfahren vorliegen.
               (2) Überinterpretation: „begrenzt kreditfähig" ohne Grenze im
                   Normtext.
               (3) Zeitverzug: Evaluation „bis Ende des Jahres 2050"; der NKR
                   regt etwa fünf Jahre an.
               Selektive Zitierung (Maßgabebeschluss vom 17.12.2025) ist nicht
               auswertbar: `?`.
  C = 0,50  ·  1 − 3 / 6. Referenzrahmen:
               – Art. 109/115 GG ½
               – Art. 90 GG ✓
               – BHO § 7 ✗ (kein Wirtschaftlichkeitsvergleich des
                 Finanzierungswegs; BR 2e abgelehnt; Hermes, Beckers)
               – EU (ESVG, Wegekostenrichtlinie) ✓
               – Koalitionsvertrag ✗ („verlässlich" gegen „kann";
                 „parlamentarische Kontrolle" gegen gestrichenen
                 Zustimmungsvorbehalt)
               – fachlicher Befund „Kredit schafft keine zusätzlichen
                 Einnahmen" (Kasser, BRH, Sigl-Glöckner) ½ (das Drei-Säulen-
                 Bild gegen „ergänzendes Fremdkapital" in der Gegenäußerung)
  J = 0,50  ·  0,20·0,60 (J1) + 0,30·0,50 (J2) + 0,25·0,40 (J3) +
               0,25·0,60 (J4) = 0,52, gerundet 0,50.
               J1: kein persönlicher Interessenkonflikt belegt; institutionelles
                   Eigeninteresse an der Entlastung des Kernhaushalts.
               J2: Zwei-Tage-Frist, NKR einen Tag vor Kabinett, „besonders
                   eilbedürftig"; aber BR-Stellungnahme und öffentliche Anhörung.
               J3: Länderlast ohne Ausgleich.
               J4: keine direkt belastete vulnerable Gruppe; künftige
                   Generationen ohne Stimme, teilweise geschützt durch die
                   Investitionsbindung.
  PD-AGGREGATION: 0,30·0,75 + 0,20·0,40 + 0,25·0,50 + 0,25·0,50 = 0,56
  PD-VERDICT: DEFIZITÄR (vorläufig). Keine PD-Flags (C und J ≥ 0,40). PD kennt
              keinen Stopp (Kanon §1).
  Grenzfall: Mit Vollständigkeitsfaktor 0,60 wäre S = 0,55 und PD = 0,50; das
             Verdict bliebe unverändert.

═══════════════════════════════════════════════════════════
BLOCK 3 · WIE WÜRDEN WIR ES MACHEN
═══════════════════════════════════════════════════════════

ZU ERHALTEN (tragende Elemente, Symmetrie-Pflicht):
  • Direkte Maut-Einnahmekompetenz und fünfjähriger FMP mit Herkunft der Mittel.
    Das ist der Kern der Überjährigkeit (S a/b).
  • Zweckbindung des Fremdkapitals an Investitionen und Kontokorrent-Ausnahme
    nur zur Liquidität (C K5).
  • Eigentumsschutz: Nutzziehungsrecht nicht übertragbar, nicht belastbar und
    befristet bis 2057; keine Beteiligung von Kreditgebern; keine Belastung der
    Autobahnen (C K4).
  • Offenlegung der ESVG-Zuordnung und der eigenen Steuerausfälle je
    Gebietskörperschaft in der Begründung. Diese Transparenz ermöglicht jede
    Korrektur.
  • Zweckbindung des Bundesanteils einschließlich Schiene (§ 11 Abs. 4 BFStrMG-E).

GEGENENTWURF:
  1 · Gesetzliche Lastengrenze statt Begründungssatz
    Mechanismus  : Den Maß-Satz der Begründung in den Normtext übernehmen. Dazu
                   eine Schuldendienstquote (höchster Anteil der GmbH-Mauteinnahmen
                   für Zins und Tilgung) und ein jährlicher Kreditrahmen im
                   Haushaltsgesetz. Die Höhe der Quote setzt der Gesetzgeber;
                   dieser Lauf setzt keine Zahl.
    Umsetzungsort: § 7 Abs. 1b InfrGG-E + Haushaltsgesetz.
                   (Korioth, Sigl-Glöckner, HDB, Pro Mobilität, BR 2e)
  2 · Parlamentarische Zustimmung erhalten
    Mechanismus  : Den FMP bindet die Zustimmung der Haushalts- und
                   Verkehrsausschüsse, nicht nur „zur Kenntnis". Die Koalition
                   hat das laut Stracke vereinbart; es fehlt noch im Text.
    Umsetzungsort: § 8 Abs. 1 InfrGG-E; Art. 2 Nr. 9 streichen.
  3 · Finanzierungskosten senken
    Mechanismus  : Entweder ein Bund-Darlehen über die Finanzagentur
                   (finanzielle Transaktion) oder eine entgeltliche, betraglich
                   gedeckelte Bundesgarantie. Die Garantie ist nach Hermes für
                   die Schuldenregel unerheblich.
    Umsetzungsort: § 7 Abs. 1b InfrGG-E (Sicherheitenverbot öffnen) +
                   Gewährleistungsermächtigung im Haushaltsgesetz.
  4 · Tilgungspflicht
    Mechanismus  : Annuitätische Tilgung je Kredit, vollständig bis spätestens
                   zum Ende des Nutzziehungsrechts (31.12.2057).
    Umsetzungsort: § 7 Abs. 1b InfrGG-E.
  5 · Verlässliche Grundfinanzierung
    Mechanismus  : „kann" wird zu einer Pflicht mit indexiertem Mindestbetrag
                   (Baupreise), dazu eine mehrjährige Finanzierungs- und
                   Leistungsvereinbarung (HDB, Pro Mobilität, ASFINAG-Governance).
    Umsetzungsort: § 7 Abs. 1a InfrGG-E + Bundeshaushalt.
  6 · Fail-Safe bei Überschreitung
    Mechanismus  : Überschreitet der Schuldendienst die Quote, stoppt neue
                   Kreditaufnahme automatisch; Bericht an den Bundestag;
                   Rücklage aus Maut-Überschüssen. Vorbilder: Notfallregel nach
                   Schweizer NAF (laut Sigl-Glöckner) und E13 G03.
    Umsetzungsort: § 7 InfrGG-E + Berichtspflicht § 8 Abs. 2 InfrGG-E.
  7 · Länderausgleich
    Mechanismus  : Die saldierten Steuermindereinnahmen der Länder
                   (−457 / −443 / −422 Mio. €) werden jährlich nach Ist-Werten
                   ausgeglichen, solange der Vorsteuerüberhang besteht.
    Umsetzungsort: Finanzausgleichsgesetz (Umsatzsteuerverteilung; Norm im Lauf
                   nicht geprüft) oder Artikel im Gesetz selbst.
  8 · Frühe, extern ausgelöste Evaluation
    Mechanismus  : Erste Evaluation nach fünf Jahren (NKR) mit Kipp-Indikatoren:
                   Aufschlag gegenüber Bundesanleihen über dem Zielwert von 30
                   Basispunkten, Schuldendienstquote, Investitionsvolumen,
                   Netzzustand. Die Revision ist Pflicht und wird nicht vom
                   Ressort selbst ausgelöst.
    Umsetzungsort: Evaluationsklausel im Gesetz statt „bis Ende des Jahres 2050".
  9 · Generationen-Bilanz und echte Alternativenprüfung
    Mechanismus  : Der FMP weist den Barwert künftiger Schuldendienste und den
                   Mehrkostenbarwert gegenüber Bundesfinanzierung aus. Vorblatt C
                   vergleicht quantifizierte Varianten (Bund-Darlehen, gesicherte
                   Kredite, Fonds) mit Wirtschaftlichkeitsuntersuchung.
    Umsetzungsort: § 8 InfrGG-E + Verwaltungspraxis der Gesetzesvorbereitung
                   (§ 7 BHO).

  Provolution-Anker:
    gem/knowledge_base/shared/10_extension_e13_governance_reform_v1.0.md:
      G03 „WENN Rücklage < Sanierungskosten: DANN automatische
      Kreditermächtigung" (→ 1, 4, 6: Kredit ja, aber regelgebunden);
      G05 „Generationen-Bilanz: Wer trägt die Kosten?", „Alternative mit
      geringerer Zukunftsbelastung" (→ 9); G01/G02 Transparenz und
      Lebenszyklus (→ 9).
    gem/knowledge_base/shared/09_extension_e12_urbane_transformation_v1.0.md:
      „Bauen und Vergessen" als „strukturelle Generationenungerechtigkeit"
      (→ 5, Symmetrie: Das Ziel der Maßnahme ist berechtigt).
    vollwerk-anker/ROBUSTHEIT_STRESSTEST.md: Fail-Safe-Prinzip (Profil b) (→ 6);
      Typ 3 „J-Veto (J<0,50) fängt instabile Maßnahmen vorab ab" (→ 2, 7).
    vollwerk-anker/BEWERTUNGSMACHT_SICHERUNG.md, Sicherung 5 „Sunset extern
      getriggert" (sinngemäß → 8).
    06_CANON/ANTIFRAGILITY_PRINCIPLE.md: [UNVERIFIZIERT], nicht im Familia-Repo.

  Erwartete Wirkung bei Umsetzung (Richtwert, kein Messwert): J deutlich über
  0,50 (b und d steigen), C über 0,60 (K1, K6, K7), E über 0,50 bei 3,
  Cross-Flow PASS durch 7.

═══════════════════════════════════════════════════════════
EINSCHRÄNKUNGEN + AUDIT-LOG
═══════════════════════════════════════════════════════════

Einschränkungen :
  • Die Beckers-Studie (90 S.) ist nur teilweise gelesen (s. Lesestand).
    Tabelle 18 sind nach eigener Aussage „holzschnittartige" Grob-Kalkulationen,
    „mit sehr großer Vorsicht zu ‚genießen'".
  • Die schriftliche BRH-Stellungnahme war nicht verfügbar. Die BRH-Position
    stammt nur aus dem Anhörungsbericht.
  • HDB und Pro Mobilität beziehen sich teils auf den Referentenentwurf:
    § 10 Vertragsüberleitung, „bis zu bis zu", früher 2 Mrd. € feste
    Haushaltsmittel. 21/8868 streicht § 10 und setzt auf einzelne
    Schuldübernahmen. Funkes Lob der „Überleitung bestehender Verträge" trifft
    den Text daher nur eingeschränkt.
  • Die Höhe des Zinsaufschlags ist offen: Ziel 25–30 Basispunkte, Gutachter
    0,51–1,4 Prozentpunkte. Belastbar wird das erst mit der ersten Emission.
  • Der Haushalt 2027 (Kürzung, +732 Mio. €) und Mautprognosen nach 2030 sind
    nicht im gelesenen Material.
  • Die Begründung von 592/26 ist nur stichprobenartig abgeglichen. 21/8868
    enthält Satzfehler („Fehler! Keine Dokumentvariable verfügbar.", Textauszug
    Z. 1753, 1757).
  • Die Extraktion des Plenarprotokolls ist teils in der Reihenfolge verschoben
    (Rede Henze).
  • Die J-Nature-Teilwerte sind Urteil ohne Projektliste.
  • Die Teilgewichte von J (gleich gewichtet) sind Urteil; davon hängt der
    Grenzfall ab.
  • Keine Online-Validierung möglich. URLs stammen aus den Prüfunterlagen.
    Archive-Snapshot fehlt.
  • Vor Publikation: Ausschussbericht und Änderungsanträge abwarten (Re-Audit
    PF:REAL:PT, Baseline = dieser v1); BRH-Stellungnahme beschaffen; Beckers
    vollständig lesen; Koalitionsvertrag im Wortlaut prüfen.

Audit-Log       :
  1. Trigger-Gate: BT-Drs. 21/8868 mit URL, 1. Beratung, BT-Drs. 21/9549
     (Regel 17 erfüllt). Regel 16 geprüft: keine Selbstwiderspruchs-Begriffe zur
     Maßnahme.
  2. Glob in pf-real/studies/ ergab keinen Vorlauf → v1, kein Banner.
  3. VFP-V4: Achse 6 → STANDARD. PD als Zweitlauf (Repo-Konvention wie PNOG).
  4. MiMaMa: Cross-Flow FAIL (Meso-Bruch Länder; Kompositionsfehler
     Kernhaushalt/Gesamtstaat) → Schwerpunkte C und J.
  5. Steuersaldo aus den Drucksachen-Tabellen neu gerechnet (Summenprobe
     −974 = −540 − 457 + 23).
  6. S, C und PD-C als Listen vor der Zählung. J aus vier Teilaspekten:
     Grenzfall an der Veto-Schwelle, beide Werte ausgewiesen.
  7. J-Nature mittelbar, kein Natur-Veto.
  8. Ergebnisse: PS-U 0,46 DEFIZITÄR; PD 0,56 DEFIZITÄR (vorläufig).
  9. Sensitivität (kein Verdict): PS-U:JUSTICE ergäbe 0,25·0,50 + 0,15·0,40 +
     0,20·0,45 + 0,40·0,50 = 0,48, DEFIZITÄR mit Flag JUSTICE-MARGINAL.
  10. Block 3 als Gegenentwurf plus tragende Elemente.

HERKUNFT        :
  Verankert       : Alle Normtext-, Vorblatt- und Begründungsangaben in Block 1
                    aus BT-Drs. 21/8868, darunter:
                    – Maß-Satz (Textauszug Z. 579–580)
                    – „keine Alternativen" (Z. 62)
                    – Zustimmungsvorbehalt (Z. 661, 1707–1709)
                    – Gesamtverantwortung (Z. 1451–1454, 1693–1695)
                    – „allein bei der Gesellschaft" (Z. 1700)
                    – „zur Kenntnis" (Z. 1704–1705)
                    – 37 % (Z. 833, 1830); 14.000 Verträge (Z. 948)
                    – Evaluation 2050 (Z. 1340–1345)
                    – Steuertabellen (Z. 722–817)
                    – NKR (Z. 1965–1973, 2067–2071)
                    BT-Drs. 21/9549: BR 1b–2h; Gegenäußerung inklusive 25–30
                    Basispunkte, „Hinweis", Kreditrahmen, 732 Mio. €.
                    BT-PlPr 21/106: Bilger, Vöpel, Stracke, Henze, Bosch.
                    DIP 340174. Anhörungsbericht kw48 (BRH, Funke, Müller,
                    Kasser, Sigl-Glöckner).
                    Stellungnahmen 21(15)109-A bis -G (Sigl-Glöckner S. 4–5;
                    Beckers Z. 19, 1108–1150; Kasser 5.2).
                    Kanon:
                    – canon/06_framework_extensions_v2.0_SECJ.md §§ 3–5
                    – canon/11_Probatio_Deliberativa_v1.0.md §§ 0–5
                    – canon/00_PS_Familie_Uebersicht.md (Veto-Transparenz)
                    – mimama/spec/MMM_spec_v1.0.md
                    – j-nature/J_NATURE.md
                    – vollwerk-anker/SCORE_MODELL.md, ROBUSTHEIT_STRESSTEST.md,
                      BEWERTUNGSMACHT_SICHERUNG.md
                    – E12/E13 (gem/knowledge_base/shared/)
                    – docs/DEC_2026-12-03_PF-REAL_J-Veto_Regel-16.md
                    – docs/DEC_2026-11-28_PF_Quellen-Bindung_Befehls-Stopp_E0.md
                      Nr. 43, 56–60
  [UNVERIFIZIERT] : – BMV-PM 093 (URL nur aus Beckers-Fußnote)
                    – Wortlaut des Koalitionsvertrags (nur über 21/8868 und die
                      Rede Vöpel)
                    – bisheriger § 11 Abs. 3 BFStrMG („hälftig … ganz
                      überwiegend" Schiene, nur laut BR)
                    – Inhalt des Maßgabebeschlusses vom 17.12.2025
                      (Ausschussdrs. 21/3392)
                    – MPK-Beschluss vom 25.06.2026
                    – schriftliche BRH-Stellungnahme; Aussage „auf 30 Seiten"
                      (Wiehle)
                    – Zinsangaben aus Reden (Bund ~3,2–3,45 %, GmbH „4,5 Prozent
                      und mehr")
                    – Eigenberechnungen Sigl-Glöckner (2,0–2,5 Mrd. €,
                      3,9–4,2 Mrd. €, 0,51 Prozentpunkte, ~900 Mio. €, 40 Mrd. €)
                    – Beckers: Rechenannahmen und „inoffizielle" Kreditplanung;
                      Lastenballung 2040er/2050er
                    – E-Lkw 72 → 1.779 (KBA via Sigl-Glöckner)
                    – ASFINAG-Kennzahlen (Selbstauskunft)
                    – Pro Mobilität (Lücke 2,5 Mrd. €/a; 11,26 → 10,61 Mrd. €);
                      HDB (2 Mrd. € fehlen)
                    – Kürzung im Haushalt 2027 (~2 Mrd. €)
                    – WD 4-3000-124/19 (via Hermes)
                    – Schweizer NAF und österreichische Vorbelastungsregeln (via
                      Sigl-Glöckner)
                    – Ausgleichsnorm im FAG (Block 3)
                    – Ort der Provolution-Dateien ANTIFRAGILITY_PRINCIPLE,
                      HEBEL_KATALOG, Strategie-Notiz, Vollwerk-Kapitel Mobilität
                      (nicht im Familia-Repo)
  Abgeleitet      : – Steuersaldo je Ebene (−540 / −457 / +23 Mio. € usw.),
                      Länderanteil ≈ 47 %, Länder und Kommunen −434 / −419 / −397
                    – Prüflisten-Quoten S 2,5/5, C 3/7, PD-C 3/6
                    – J-Mittel 0,475; PD-J 0,52
                    – J-Nature-Teilwerte
                    – Sensitivitätswerte (eigene Rechnung, keine Aussage der
                      Quellen)
  [REKONSTRUIERT] : — (v1, kein Re-Audit)

─────────────────────────────────────────────────────────
Probatio · Im Realbetrieb · PF:REAL v0.5 · Provolution.org
Methodik: provolution.org/methodik
─────────────────────────────────────────────────────────
```

## Lesestand des Laufs

- Ganz gelesen: 2108868.txt (BT-Drs. 21/8868, Z. 1–2081), 2109549.txt, DIP-Vorgang 340174, Plenarprotokoll 21/106 TOP 29, Anhörungsbericht kw48, Stellungnahmen Hermes, Korioth, Sigl-Glöckner, Kasser, HDB, Pro Mobilität.
- Teilweise gelesen: 0592-26.txt (Z. 1–580 und gezielte Suchen; Begründung nicht vollständig abgeglichen); Stellungnahme Beckers (Z. 1–260, 441–700, 1108–1167, 1510–1559, dazu Suchtreffer Z. 19, 937–1031, 1483).

## Prüfvermerk der aufrufenden Session (2026-12-05)

Stichproben gegen die extrahierten Quelltexte, alle bestätigt:

| Prüfpunkt | Fundstelle |
|---|---|
| Maß-Satz nur in der Begründung | 21/8868, Textauszug Z. 579–580 |
| „Es bestehen keine Alternativen" | 21/8868, Vorblatt C |
| Zustimmungsvorbehalt gestrichen, FMP „zur Kenntnis", Kredit „allein bei der Gesellschaft" | 21/8868, Begründung zu Art. 2 Nr. 9 und § 8 |
| Evaluation bis Ende 2050 | 21/8868, Textauszug Z. 1340, 1934, 2067 |
| 25–30 Basispunkte, „Hinweis", 732 Mio. € | 21/9549, Gegenäußerung |
| Stracke: Zustimmung des Verkehrsausschusses vereinbart | BT-PlPr 21/106 |
| Steuersaldo 2028: Bund −540, Länder −457, Kommunen +23, gesamt −974 Mio. € | 21/8868, Steuertabellen S. 16–18, nachgerechnet |
| Aggregation 0,46 und PD 0,555 → 0,56 | nachgerechnet |
| Rundung J 0,475 → 0,50, Veto-Schwelle am gerundeten Wert | `pf/system/output-contract.md` §4d Nr. 10 und 13 (Runtime-Regel, in PF:REAL sinngemäß angewandt) |
| Flags INEFFIZIENT und JUSTICE-MARGINAL | `canon/06_framework_extensions_v2.0_SECJ.md` Z. 53, 99 |

Nicht geprüft: Skalen-Karte, Teilwerte von S, C, J und J-Nature (Urteil des Laufs), Lesestand der Beckers-Studie.

## Nachtrag 2026-12-05: Abgleich mit dem geleakten PD-Gutachten

**Gegenstand:** ein als Verschlusssache eingestuftes Gutachten der bundeseigenen Beratungsgesellschaft PD im Auftrag des Bundesverkehrsministeriums. Der Spiegel berichtete um den 22.11.2026 darüber, einen Tag vor der Anhörung im Verkehrsausschuss. Das Gutachten liegt nicht vor. Der Spiegel-Artikel steht hinter einer Bezahlschranke und ist nicht gelesen. Alle Angaben unten stammen aus Folgeberichten und gelten als **[UNVERIFIZIERT]**. Erstellungsdatum des Gutachtens: unbekannt.

**Kein neuer Lauf:** Ein Leak erfüllt das Trigger-Gate nicht (Regel 1). Der Abgleich ändert keine Werte dieser v1. Er hält fest, was ein Re-Audit nach dem Ausschussbericht prüfen soll.

| Punkt | PD-Gutachten (laut Berichten) | Diese Studie v1 | Verhältnis |
|---|---|---|---|
| Bewertung des Bilger-Entwurfs | 65,8 %; zum Vergleich: bisherige Haushaltsfinanzierung 56,6 %, ganze Lkw-Maut 77,4 %, Lkw- plus Pkw-Maut 79,9 % (Maß: volkswirtschaftlicher Gesamtnutzen bis 2056) | PS-U 0,46 DEFIZITÄR | Gleiche Richtung: besser als die bisherige Haushaltsfinanzierung, aber nicht ausreichend. Die Skalen sind nicht vergleichbar |
| Reicht die Maut für den Schuldendienst? | Nein, langfristig nicht. Neue Einnahmen werden spätestens Anfang 2034 nötig, selbst bei bis zu 20 Mrd. € Schulden | S Teilziel (e) ✗ | Deckt sich; das Gutachten nennt das Jahr |
| Grenze für die Schulden | Bis zu 20 Mrd. € als Annahme im Modell | K1 ✗: Grenze nur in der Begründung; Gegenentwurf 1 | Stützt K1: Das Gutachten des eigenen Ministeriums rechnet mit einer Grenze, die im Normtext fehlt |
| Alternativen | Vier Modelle verglichen | Vorblatt C „keine Alternativen“; PD-E Verzerrung (1); Gegenentwurf 9 | Stützt PD-E (1), falls das Gutachten vor dem Kabinettsbeschluss vorlag |
| Transparenz | Verschlusssache; der Bundestag berät ohne das Gutachten | nicht erfasst | Neu für das Re-Audit: würde PD-J2 (Verfahren) eher senken |
| Lösungsweg | Mehr Nutzereinnahmen: ganze Lkw-Maut oder zusätzlich eine streckenabhängige Pkw-Maut | Günstigere Kredite über den Bund, Grundfinanzierung aus dem Haushalt, Grenze, Tilgung, Zustimmung des Parlaments | Abweichung: Das Gutachten sucht neue Einnahmen, die Studie senkt Kosten und sichert die Kontrolle |
| Pkw-Fahrende | Pkw-Maut ohne Steuerausgleich, auch für Fahrzeuge aus dem Ausland; die Gutachter sehen ein hohes Klagerisiko | J Teilaspekt c = 0,70, gestützt auf „keine Pkw-Maut“ | Das bestbewertete Modell des Gutachtens würde J (Teilaspekt c) und C belasten; eigene Prüfung nötig |
| Ganze Lkw-Maut | Was „ganz“ umfasst, beschreiben die Berichte nicht | Zweckbindung des Bundesanteils einschließlich Schiene als tragendes Element (Block 3) | Möglicher Konflikt mit der Schienen-Zweckbindung; offen |
| Sondervermögen | Läuft 2037 aus (eine Quelle: Ende 2036) | nicht erfasst | Lücke dieser v1 |
| Zinsaufschlag, Schuldenbremse, Ausgleich für die Länder | In den gelesenen Berichten nicht erwähnt | E 0,40; Länder tragen ≈ 47 % des Steuersaldos | nicht vergleichbar |

Die in Berichten genannten 4.400 € pro Jahr für Pendler sind eine Modellrechnung des Münchner Merkur (10 Cent pro km, 100 km je Strecke), keine Angabe des Gutachtens. Einen Kilometersatz nennen die Berichte nicht.

**Reaktionen laut Berichten:** Das Ministerium erklärte, im Koalitionsvertrag gebe es keinen Auftrag, eine Pkw-Maut vorzubereiten; eine Prüfung finde derzeit nicht statt. Minister Bilger ließ offen, ob eine Pkw-Maut nach der laufenden Wahlperiode infrage kommt.

**Für das Re-Audit (`PF:REAL:PT`, Baseline = diese v1):**
- Gutachten oder Spiegel-Original beschaffen, Erstellungsdatum klären (vor oder nach dem Kabinettsbeschluss).
- Finanzierungslücke ab 2034 und das Auslaufen des Sondervermögens in S einbeziehen.
- Prüfen, ob der Bundestag das Gutachten erhalten hat (PD-J2).

**Quellen des Nachtrags** (gelesen am 2026-12-05):
- leinetal24, 22.11.2026: https://www.leinetal24.de/welt/pkw-maut-auf-autobahnen-geheimes-regierungs-gutachten-zr-94602565.html
- apollo-news, 22.11.2026: https://apollo-news.net/gutachten-im-verkehrsministerium-empfiehlt-pkw-maut-auf-deutschen-autobahnen/
- mobiflip, 23.11.2026: https://www.mobiflip.de/?p=495863
- web.de (übernommen von auto motor und sport), 23.11.2026: https://web.de/magazine/auto/geheimes-gutachten-pkw-maut-plaene-deutschland-42975252
- Berliner Kurier, 29.11.2026, teils hinter Bezahlschranke: https://www.berliner-kurier.de/article/ratgeberautopkw-maut-autobahn-kosten-pendler-4400-euro-10639614
- Nicht gelesen: Spiegel-Original (Bezahlschranke), https://www.spiegel.de/wirtschaft/autobahnen-vertrauliches-gutachten-empfiehlt-pkw-maut-zur-finanzierung-a-e105dfef-32ed-4421-9a26-b935f697e8f9; Tagesspiegel Background (HTTP 403)

## Nachtrag 2026-12-05 (2): Kosten vergleichbarer Gutachten und Beratungsaufträge

**Anlass:** Die Kosten des PD-Gutachtens sind nicht öffentlich. Frage 11 der Kleinen Anfrage BT-Drs. 21/8991 (05.11.2026) lautet: „Welche Kosten sind bislang für den Bundeshaushalt im Rahmen der einzelnen Beratungs- und Gutachtenaufträge zur Reform der Finanzierung der Autobahn GmbH angefallen?“ Die Antwort, BT-Drs. 21/9580 vom 03.12.2026, ist im DIP gelistet. Das PDF lag am 2026-12-05 noch nicht vor („PDF liegt (noch) nicht vor“).

**Vergleichswerte aus früheren Antworten der Bundesregierung** (Verkehrsressort):

| Auftrag | Kosten | Quelle |
|---|---|---|
| Rechtsgutachten zu Haftungsansprüchen gegen Bundesminister a. D. Scheuer wegen der Pkw-Maut-Entschädigung (Kanzlei Müller-Wrede, beauftragt 26.07.2023) | 101.745 € | BT-Drs. 20/10227, Antwort zu Frage 6 |
| Externe Beratung zur Errichtung der Autobahn GmbH bzw. Reform der Bundesfernstraßenverwaltung, Mittelabflüsse 01.01.2018–31.12.2020 | 38.279.397 € inkl. USt (Summe aller Verträge) | BT-Drs. 19/26680, Antwort zu Fragen 3 und 3a |
| Externe Beratung zur Infrastrukturabgabe (Pkw-Maut) seit dem EuGH-Urteil vom 18.06.2019, bis 31.12.2020 | 7.568.972 € inkl. USt | BT-Drs. 19/26680, zu Frage 3c |
| Rechtsbeistände zur Infrastrukturabgabe seit dem EuGH-Urteil | 5.539.662 € inkl. USt | BT-Drs. 19/26680, zu Frage 6 |
| Übrige Verträge des BMVI mit externen Dienstleistern, 2018–2020 | 17.840.194 € inkl. USt | BT-Drs. 19/26680, zu Fragen 1 und 2 |

**Befund zur Offenlegung:** In den öffentlichen Anlagen von BT-Drs. 19/26680 steht in der Kostenspalte jedes Einzelvertrags nur „*“. Die Einzelbeträge stehen in einer als „VS – Vertraulich“ eingestuften Anlage, die in der Geheimschutzstelle des Bundestags hinterlegt ist. Bei mehreren Verträgen fehlt auch der Name des Auftragnehmers („Keine Zustimmung zur Namensnennung“). Ein Beispiel aus Anlage 3: „Erweiterung der Wirtschaftlichkeitsbetrachtung der geplanten Verschmelzung DEGES auf die Autobahn GmbH“ (Afries Consult GmbH, 11/2019–01/2020, Festpreis), Betrag nicht öffentlich.

**Einordnung:** Die Werte sind Vergleichsgrößen, keine Schätzung der Kosten des PD-Gutachtens. Ob die Antwort zu Frage 11 Einzelbeträge, eine Summe oder nur eine vertrauliche Anlage nennt, ist offen. Die Praxis in 19/26680 spricht für Summen mit vertraulichen Einzelwerten (Folgerung, kein Beleg).

**Für das Re-Audit:** Die Antworten zu den Fragen 4, 5, 8, 10 und 11 aus BT-Drs. 21/9580 auswerten. Werden Gutachten und Kosten dem Bundestag nur vertraulich oder gar nicht zugänglich gemacht, betrifft das PD-J2 (Verfahren).

**Quellen des Nachtrags** (gelesen am 2026-12-05):
- BT-Drs. 21/8991, https://dserver.bundestag.de/btd/21/089/2108991.pdf
- BT-Drs. 21/9580 im DIP (PDF noch nicht veröffentlicht), https://dip.bundestag.de/suche?term=%22Kreditf%C3%A4higkeit%20der%20Autobahn%20GmbH%22&f.wahlperiode=21
- BT-Drs. 20/10227, https://dserver.bundestag.de/btd/20/102/2010227.pdf
- BT-Drs. 19/26680, https://dserver.bundestag.de/btd/19/266/1926680.pdf
