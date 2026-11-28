# DEC_2026-11-28: PF-Runtime — Befehls-Stopp, Quellen-Bindung, E0-Artefakt, Gesetz-Routing, Abbruch nach Prüfkontext

**Status:** ✅ ACCEPTED (2026-11-28, Yoka; gemergt mit PR 1, Version PF v1.1.0). ID 5 von Yoka am 2026-11-28 entschieden.
**Erstellt:** 2026-11-28, Analyse des KIMVG-Laufs vom 2026-11-27
**Betrifft:** `pf/CLAUDE.md`, `pf/system/{modes,invariants,output-contract,core-runtime,dispatcher}.md`, `pf/modules/ps.md`, `pf/tests/`

---

## Kontext

Eingabe am 2026-11-27: „Prüfe mit PF:Full die KI Asylpläne der Regierung". Der Lauf (Scratch-Ordner, Runtime aus `pf/` gelesen) ergab **PS: FALSIFIZIERT (E1-unklar)**. Nach vollständigem Lesen der Drucksache 21/8275 fielen E1, E3 und E6 von ❌ auf ⚠️. Zwei Tatsachenaussagen waren falsch („sieht keine Evaluierung vor"; Presse-Hinweis auf Fünf-Jahres-Prüfung als „unbelegt").

Belege aus dem Verlauf der Session (Selbstauskunft auf Nachfrage):

| Befund | Beleg |
|---|---|
| Drucksache mit `Read pages: "1-12"` gelesen, obwohl 20 Seiten pro Aufruf möglich waren. Keine Werkzeuggrenze, keine Kürzung. | Read-Ergebnis „12 page(s)", keine Kürzungsmeldung |
| Lesestand „bis S. 12" stand viermal im Verlauf, mit der Bedingung, unter der E1 kippt. Gelesen wurde erst nach „Erneute Prüfung". | Erstlauf, Folgeläufe, Antwort auf „warum abgebrochen?" |
| `PF:Full` als PF:AUTO ausgelegt; die Bedeutung („PS-Eingang mit Chaining") stand vor dem Lesen von `ps.md` fest. | erste Ausgabezeile; Grep `PF:Full` im Repo ohne Treffer |
| E0 als PASS gemeldet, ohne ein einziges der 14 Kriterien zu bewerten. | Erstlauf „E0 … PASS. Das Prüfobjekt ist klar abgegrenzt" |
| `mimama` und `pf-real` waren verfügbar, wurden nicht aufgerufen. Die Runtime verweist nicht auf sie. | Agent-Liste der Session |

## Root-Cause

Der Lauf war **regelkonform und trotzdem falsch**. Die Runtime ließ jeden der Fehler zu:

1. **Weiterlaufen statt anhalten.** `modes.md`: „Ohne expliziten Befehl gilt immer PF:AUTO." `invariants.md` §4: nicht existierendes Modul → „korrigiert PF und routet". Für einen **falschen** Befehl gab es keine Regel, die Analogie führte zum stillen Umdeuten.
2. **Keine Quellen-Bindung.** `invariants.md` §3 verlangte nur „unbelegt markieren". Genau das geschah. MMM ist ausdrücklich „kein Quellen-Tool". Die C_ext-Schranke aus MiMaMa 1.1 (Schritt 0.5) lag außerhalb der Runtime.
3. **E0 ohne Form.** `core-runtime.md` §3.3 definiert 14 Kriterien, der Ausgabevertrag verlangte sie aber nirgends. `modules/ps.md` Z. 35 verweist für E0 auf `invariants.md`, dort stand nichts zu E0.
4. **Kurzfassung härter als Fachreport.** Der Fachreport sagte „im gelesenen Gesetzestext nicht gefunden", die Kurzfassung „sieht keine Evaluierung vor". Keine Regel verband beide.
5. **Folgeläufe bestätigen statt prüfen.** Lauf A legte vorab fest „Erstverdikt bleibt bestehen" und arbeitete mit demselben Lesestand.
6. **Abbruch auch bei externer Frage.** Das KIMVG ist ein reales Gesetz, keine Provolution-interne Maßnahme. Die Kaskade brach trotzdem nach E1 ab. E2–E8 kamen erst als „informativer Nachlauf". Die Unterscheidung „intern bricht ab, extern läuft voll" steckte nur implizit im System: E0-FAIL heißt „ABGELEHNT" auf dem Weg „Aufnahme ins Framework" (`knowledge/shared/01a_BAENDE_THEORIE.md` §2.0.6), während PF:REAL festhält: „MiMaMa ist Vorfilter, kein Verdict … ersetzt ihn nicht" (`pf-real/agent/pf-real.md` Regel 9). In der Runtime stand sie nicht.

Verstärkend: Die Session lief nicht in `pf/`, `pf/CLAUDE.md` und `core-runtime.md` wurden nicht gelesen, `00_PS_FAMILIE_UND_ENGINE.md` nur per Grep-Ausschnitt.

## Entscheidung (angenommen)

| ID | Änderung | Ort | schließt |
|---|---|---|---|
| **1 · Befehls-Stopp** | Unbekannter `PF:`-Befehl oder ungültiges `MODUL:MODUS` → STOPP, nächstliegende gültige Befehle nennen, Rückfrage. Kein stilles Umdeuten, auch nicht mit „Annahme von mir". „Korrigieren und routen" bleibt auf Module beschränkt. | `modes.md` §1, `invariants.md` §1 Nr. 8, `core-runtime.md` §2 Nr. 10, `pf/CLAUDE.md` §6 Nr. 11 | Ursache 1 |
| **2 · Quellen-Bindung** | Neuer `invariants.md` §3a mit 7 Regeln: Hauptquelle vollständig lesen; Abwesenheit nur bei vollem Lesestand; kein Hard-Stop auf Abwesenheit im Ungelesenen; Hinweis heißt weiterlesen; Benennen ersetzt Lesen nicht; nicht greifbar = Zusatz VORLÄUFIG; Folgeläufe erben kein Verdikt ungeprüft. Routing-Block bekommt die Zeile „Quelle / Lesestand". Kurzfassung übernimmt die Einschränkungen. | `invariants.md` §1 Nr. 9, §3a, §6; `output-contract.md` §1, §3; `core-runtime.md` §2 Nr. 9; `pf/CLAUDE.md` §6 Nr. 12 | Ursachen 2, 4, 5 |
| **3 · E0-Artefakt** | E0 nur mit sichtbarer 14-Kriterien-Tabelle (Wert 0–3 oder `?` mit Beleg, Durchschnitte, Status). Ohne Tabelle gilt E0 als nicht ausgeführt. Hängt das Ergebnis an einem `?` → NICHT PRÜFBAR. | `output-contract.md` §4a, `invariants.md` §1 Nr. 10, `core-runtime.md` §3.3, `pf/CLAUDE.md` §6 Nr. 13 | Ursache 3 |
| **4 · Kanon-Ort + Gesetz-Routing** | Siehe unten. | `dispatcher.md` §1 | Routing-Unschärfe |
| **5 · Abbruch nach Prüfkontext** *(Yoka, 2026-11-28)* | Der Dispatcher bestimmt den Kontext. **Intern** (Katalog, Hebel, Vollwerk, Kandidaten): Vorfilter-FAIL und ❌ in kritischer Ebene beenden den Lauf, wie bisher. **Extern** (reale Gesetze, Behauptungen, fremde Vorhaben, allgemeine Fragen): Das Scheitern wird Pflicht-Flag, die Prüfung läuft voll, die PS-Kaskade bis E8, danach der Chaining-Check. Das Verdikt-Vokabular bleibt. Unklarer Kontext → Rückfrage. | `dispatcher.md` §1, `invariants.md` §1 Nr. 10–11 und §2a, `output-contract.md` §1, §3, §4a, `modules/ps.md`, `core-runtime.md` §2 Nr. 11, `pf/CLAUDE.md` §6 Nr. 14 | Ursache 6 |

**VORLÄUFIG ist kein neues Verdikt**, sondern ein Pflichtzusatz. Das Verdikt-Vokabular der Module (`invariants.md` §6) bleibt unverändert.

### Zu 4 · Welcher Kanon gilt

Aus dem Repo selbst beantwortet, keine neue Entscheidung nötig:
- `CLAUDE.md` (Repo-Wurzel): „Dieses Repo ist die Pflege-Quelle der Familie."
- `docs/INVENTAR.md`: Der Worktree `Provolution-main/sleepy-diffie-fd8f69` ist **verwaist**. `gem/PF_1.0.md` wurde von dort übernommen.

Eine Claude-Memory (Account mit Projekt `F--Provulotion`) verwies noch auf den verwaisten Worktree als Kanon-Ort. Sie ist am 2026-11-28 auf `F:\Yoka\Workspace\Probatio-Familia` korrigiert worden.

Der zweite KIMVG-Lauf aus dieser Memory (→ PD, Score 0,48) widerspricht dem PS-Routing nicht im Kanon, sondern zeigt eine Unschärfe: In `dispatcher.md` steht „Gesetz" unter **PS** und „Gesetzgebung" unter **PD**. Neu: Die Prüffrage entscheidet (Inhalt → PS, Zustandekommen → PD, ohne Prüffrage → PS).

## Offen (nicht in diesem Branch)

1. **⚠️ in kritischer Ebene.** Yoka hat am 2026-11-27 entschieden: ⚠️ in E1/E3/E6/E8 gilt als nicht bestanden (→ FALSIFIZIERT). *(2026-11-28: in der Runtime umgesetzt, `modules/ps.md` und `system/invariants.md` §2, §2a, Golden Case 10. Der Testlauf hatte die Lücke gezeigt: `ps.md` kannte dort nur ✅/❌.)* **Noch offen:** `canon/` und `pf/knowledge/shared/00_PS_FAMILIE_UND_ENGINE.md` nennen weiter nur ❌ (Zeilen „kritische Ebenen … bei ❌ sofort FALSIFIZIERT"). Die Runtime weicht damit bewusst vom Kanon ab, bis die Regel im Provolution-Repo (`canon/de/`) steht und hierher abgeglichen ist (Runtime hat Vorrang, `pf/CLAUDE.md` §3.5).
2. **Version.** *(erledigt 2026-11-28)* PF v1.0.1 → **v1.1.0** in `pf/`-Verfassung, `pf/system/`, README (Wurzel und `pf/`), START, Smoke-Tests, Golden Case 01 und Beispielen. Nicht geändert: Modul-Canon-Versionen, `gem/` und `pf/runs/` (historische Läufe).
3. **MiMaMa/PF:REAL-Anbindung.** Ob die Runtime für reale Gesetze auf `pf-real` verweisen soll, ist nicht entschieden. Mit §3a ist die Quellen-Bindung jetzt auch ohne Agenten in der Runtime.
4. **Smoke-Test.** Die Golden Cases 09–12 sind geschrieben, aber noch nicht gegen einen echten Lauf geprüft.
5. **Gem-Fassungen.** `gem/PF_1.0.md` und `gem/PS_4.0.1.md` enthalten weiter den unbedingten Kaskaden-Abbruch. ID 5 gilt bisher nur für die Runtime in `pf/`.
6. **Ältere Fassung nicht gefunden.** Yoka erinnert ID 5 als früher getroffene Regel. Weder im Repo noch in Memory, mem0 oder den Session-Verläufen fand sich eine ausdrückliche Fassung, nur die implizite Trennung (Ursache 6).
7. **`?` im E0-Artefakt** *(Regellücke aus dem Testlauf 2026-11-28, von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. `output-contract.md` §4a verlangte `?` bei „nicht belegbar", `invariants.md` §3a erlaubt bei voller Lesung „nicht enthalten". Neu: Belegtes Fehlen wird bewertet. `?` nur bei unvollständigem Lesestand oder bei Information, die ein Text nicht liefert. Status bei `?` wird mit allen `?` = 0 und = 3 gerechnet. Kippt das Ergebnis nicht, gilt es, sonst NICHT PRÜFBAR. Golden Case 11 angepasst; dabei die veraltete Zeile „bei FAIL keine Kaskade" auf intern/extern korrigiert.
8. **Chaining-Tiefe** *(Regellücke aus dem Testlauf 2026-11-28, von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. `chaining-rules.md` §1 sagte „nacheinander abarbeiten", ließ aber offen, ob Trigger ausgeführt oder nur aufgelistet werden. Neu §1a: Alle ausgelösten Trigger laufen als Glieder mit eigenem Scope. Veto-fähige Module (PS-U:JUSTICE, PV, PP) zuerst, PT zuletzt. Folge-Trigger kommen hinten in die Warteschlange, das Ende regelt der bestehende Zyklus-Stopp. Nicht lauffähige Glieder erscheinen mit VORLÄUFIG oder NICHT PRÜFBAR. Golden Case 13 neu.
9. **Achsenwahl** *(Regellücke aus dem Testlauf 2026-11-28, von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. `dispatcher.md` §2 verlangte eine Primär-Achse, regelte aber mehrere betroffene Achsen nicht. Neu §2a: Primär = erklärtes Hauptziel der Quelle. Der Modus hängt nur an 1–9 gegen 10. Achse 10 ist nur Primär, wenn Gerechtigkeit selbst das Hauptziel ist, sonst Sekundär-Achse, geprüft über J-Dimension, E5/E8 und das Kettenglied PS-U:JUSTICE. Im Zweifel STANDARD (Canon-Default). Routing-Block bekommt die Zeile „Achsen". Golden Case 14 neu. Der Testlauf hatte Achse 10 als führend gewählt; nach §2a wäre das KIMVG STANDARD mit Achse 10 als Sekundär.
10. **Stopp-Ausgabe** *(Regellücke aus dem Testlauf 2026-11-28, von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. `output-contract.md` kannte für den Befehls-Stopp weder Format noch Footer- und Trace-Regel. Neu §1a: Optionen als Buchstaben A–C (höchstens drei, nur gültige Eingaben aus den Befehlstabellen), Modi-Footer ja, PF-Trace nein (ein Stopp ist kein Durchlauf und hat kein Verdikt), keine Teilprüfung, der Prüfgegenstand bleibt. Gilt auch für die Kontext-Rückfrage (intern/extern). Golden Case 09 erweitert.
11. **Quellenauswahl** *(Regellücke aus dem Testlauf 2026-11-28, von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. `invariants.md` §3a setzte eine Hauptquelle voraus, sagte aber nicht, wie PF sie ohne Vorgabe bestimmt. Neu §3b: Genannte Quelle gilt, sonst das Primärdokument (nicht die Berichterstattung). PF beschafft es selbst und legt die Zuordnung als Zeile „Prämisse" im Routing-Block offen. Jüngste Fassung gilt. Mehrdeutig führt zur Rückfrage nach §1a, nicht auffindbar zu VORLÄUFIG, nie eine erfundene Quelle. Aussagen ohne Dokument und interne Prüfungen haben eigene Regeln. Golden Case 15 neu. Damit waren alle Regellücken aus dem ersten Testlauf bearbeitet.
12. **Optionen je Stopp-Art** *(Lücke aus dem zweiten Testlauf 2026-11-28, von Claude entschieden, von Yoka zu bestätigen)*. `output-contract.md` §1a Nr. 3 verlangte Optionen nur aus den Befehlstabellen, `invariants.md` §3b Nr. 6 verlangte Dokument-Kandidaten als Optionen. Neu: Jede Option ist eine konkrete, direkt ausführbare Antwort. Befehls-Stopp: gültige Eingaben aus den Tabellen. Kontext-Rückfrage: intern/extern. Quellen-Rückfrage: Kandidaten mit Dokument und Fundstelle. §1a gilt jetzt auch für das mehrdeutige Prüfobjekt. Golden Case 15 B geschärft.
13. **PS-U als Score-Glied** *(Lücke aus dem zweiten Testlauf 2026-11-28, von Claude entschieden, von Yoka zu bestätigen)*. `ps.md` sagte „nach (Teil-)Bestehen", `invariants.md` §2a „normal nach E8", und ob PS-U:STANDARD Modus von PS oder Kettenglied ist, war offen. Neu `chaining-rules.md` §1a Nr. 7: Der in V4 bestimmte PS-U-Modus läuft bei einer Einzelmaßnahme (ST-3) **einmal** als Glied mit Scope „Maßnahme als Ganzes". Primär 1–9: STANDARD, JUSTICE nur zusätzlich bei ernsthaft berührter Achse 10. Primär 10: nur JUSTICE. Entfällt bei ST-1/2/4 ohne abgrenzbare Einzelmaßnahme. Extern läuft es auch nach FALSIFIZIERT. Reihenfolge: JUSTICE, PV, PP, dann STANDARD, PD, PI, PN, zuletzt PT. `ps.md` an `invariants.md` §2a angeglichen. Golden Case 13 angepasst.
14. **❌ in nicht-kritischer Ebene** *(Lücke aus dem zweiten Testlauf 2026-11-28; die Antwort steht im Canon, `gem/PS_4.0.1.md`: „Nicht-kritische Ebenen: Scheitern → degradiert Verdict zu TEILBESTANDEN")*. Die Verdikt-Tabelle in `ps.md` kannte nur ⚠️ dort. Neu: ⚠️ oder ❌ in E2/E4/E5/E7 mit allen kritischen ✅ ergibt TEILBESTANDEN, das ❌ bleibt im Bericht sichtbar, die Kaskade läuft weiter. Kein neues Verdikt. Golden Case 16 neu.
15. **Quellen je Kettenglied** *(Lücke aus dem zweiten Testlauf 2026-11-28, von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. Das PN-Glied scheiterte an der Mindestquellenzahl 3, obwohl Zweitquellen greifbar waren; `chaining-rules.md` §1a Nr. 1 regelte nur „Quelle nicht greifbar". Neu §1a Nr. 8: Jedes Glied bestimmt seine Quellen aus dem Prüfobjekt seines Moduls. Für PN sind Zweitquellen das Prüfobjekt (Framing), für Tatsachen bleiben sie Hinweis. Fehlende Quellen beschafft das Glied selbst. Bei 3–4 Quellen mit Einschränkungshinweis, erst danach NICHT PRÜFBAR mit „n = k von mind. m" und Suchweg. Die Mindestzahlen stammen aus der PN-Spec (M2). Golden Case 17 neu.
16. **E0 NICHT PRÜFBAR, E0-Reichweite, Kurzfassung bei Ketten** *(Lücken aus dem dritten Testlauf 2026-11-28; Reichweite aus dem Canon, `01a_BAENDE_THEORIE.md` §2.0.1 „∀ M ∈ Maßnahmen", der Rest von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. (a) `invariants.md` §2a kannte nur E0-FAIL. Neu: E0 NICHT PRÜFBAR endet intern mit Verdikt NICHT PRÜFBAR (VORLÄUFIG, wenn die `?` am Lesestand hängen), nicht mit „ABGELEHNT". Extern: Flag, Kaskade über das Bewertbare, bei keiner bewertbaren Ebene NICHT PRÜFBAR. `ps.md`-Verdikt-Tabelle angeglichen. (b) E0 gilt nur für Maßnahmen und Vorhaben. Für Aussagen, Argumente, Narrative, Verfahren und Institutionen gilt der Modul-Vorfilter, der Report nennt „E0: nicht anwendbar". (c) Kurzfassung bei Ketten: höchstens 4 Sätze insgesamt, nur das Startmodul, ein Hinweissatz auf die Glieder, Vetos/VORLÄUFIG/NICHT PRÜFBAR der Glieder stehen dort, alles andere im Fachreport. Jedes Glied schließt mit einem Klartext-Satz. Nie härter als der Fachreport. Golden Cases 18 und 19 neu.
17. **Feuerschwelle der Chaining-Trigger** *(Lücke aus dem dritten Testlauf 2026-11-28, von Claude nach Prinzip (a)–(c) entschieden, von Yoka zu bestätigen)*. `chaining-rules.md` §2 sagte, wohin ein Befund führt, nicht ab wann er zählt. Neu §2a: Ein Trigger feuert bei benennbarem, **tragendem** Gegenstand (Ziel, Kernbegründung oder Wirkbehauptung der Quelle, oder eine kritische Ebene ist wegen ihm ⚠️/❌). Je Modul steht „feuert bei / nicht bei". PV: ein Glied je tragendem Claim, höchstens drei, Rang nach kritischer Ebene, Stellung in Titel/Ziel/Begründung, Reihenfolge der Quelle, der Rest als Liste „nicht geprüft (Auswahl)". Der Chaining-Check erscheint als Tabelle (Modul, feuert oder nicht, Grund, Scope). Die Grenze von drei Claims ist eine neue Setzung, ohne Canon-Beleg. Golden Case 20 neu.

---

*Autor: Yoka · CC0 1.0 Universal*
