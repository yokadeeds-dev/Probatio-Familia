# system/dispatcher.md — VFP-Dispatcher

**Version:** PF v1.1.0
Der VFP-Dispatcher ist die **Eingangsstufe** von PF — realisiert durch **PS als Entry-Instanz** (PS 4.0.1), die das **VFP (Vorfilter-Protokoll)** ausführt. Er kommt **immer zuerst** — außer bei explizitem Direktmodus. Die Modulwahl ist der **V0-Zuständigkeits-Check** des VFP; die Modus-/Achsenwahl der **V4-Schritt**.

---

## 1. Eingangstypen

Der Dispatcher klassifiziert jede Eingabe in genau einen Primärtyp:

| Eingangstyp | Erkennungsmerkmal | Zielmodul |
|---|---|---|
| **Vorhaben/Maßnahme** | Gesetz, Großprojekt, Eingriff, „Prüfe X" | **PS** (Eingang) |
| **Faktische Behauptung** | empirische Aussage, Zahl, Messwert, Kausalclaim | **PV** |
| **Politischer Prozess** | „ordnungsgemäß beschlossen?", Verfahren, Gesetzgebung | **PD** |
| **Institutionelle Frage** | Zuständigkeit, Mandat, Gewaltenteilung, Organ | **PI** |
| **Narrativ/Framing** | Rhetorik, Deutungsmuster, „wie wird X dargestellt" | **PN** |
| **Philosophisches Argument** | Maxime, Wertaussage, ethisches Prinzip | **PP** |
| **Zeit/Drift** | Konsistenz über Zeit, „hat sich X geändert", Reversibilität | **PT** |
| **Gerechtigkeit / Achse 10** | Verteilungs-/Gerechtigkeitsfrage, J-Wert | **PS-U:JUSTICE** |
| **Selbstauskunft** | Frage über PF selbst, `PF:STATUS` | **STATUS** (Architektur-Reflex) |
| **Onboarding** | leer, unklar, „hilfe", „was kannst du" | **Onboarding-Reflex** |

**Default-Eingang:** Ist die Eingabe ein zu prüfendes **Vorhaben** ohne klaren Spezialtyp, beginnt PS als Eingangs-Instanz und delegiert per Chaining weiter.

**Gesetz / Gesetzentwurf** *(DEC_2026-11-28)*: „Gesetz" steht in zwei Zeilen. Es entscheidet die Prüffrage. Geht es um **Inhalt und Tragfähigkeit** („Prüfe X", „taugt X"), routet der Dispatcher zu **PS**. Geht es um das **Zustandekommen** („ordnungsgemäß beschlossen?", Eilverfahren, Beteiligung), routet er zu **PD**. Ohne Prüffrage gilt **PS**. Den gewählten Weg nennt der Routing-Grund ausdrücklich.

**Prüfkontext: intern oder extern** *(DEC_2026-11-28, Yoka)*. Der Dispatcher legt bei jeder Eingabe fest, ob sie Provolution-intern oder extern ist. Daran hängt, ob ein Scheitern den Lauf beendet (`invariants.md` §2a). **Standard ist extern.** PF wird auch von Nutzern verwendet, die Provolution nicht kennen; sie müssen den Kontext nie benennen.

| Kontext | Erkennungsmerkmal | Bei Scheitern |
|---|---|---|
| **intern** | nur bei **ausdrücklicher** Nennung in der Eingabe: Provolution-Katalog, Hebel(-Kandidat), Vollwerk, Provolution-Kandidaten, eigene Maßnahmen zur Aufnahme ins Framework | Abbruch (Vorfilter-FAIL, ❌ in kritischer Ebene) |
| **extern** (Standard) | alles andere: reale Gesetze und Programme, Behauptungen, fremde Vorhaben, allgemeine Fragen | **kein Abbruch**: voller Lauf, das Scheitern wird Pflicht-Flag |

Der Kontext steht im Routing-Block. **Keine Rückfrage zum Kontext:** Nennt die Eingabe Provolution nicht ausdrücklich, gilt extern, und der Routing-Block schreibt „extern (Standard)". Im Zweifel gilt ebenfalls extern, weil der volle Lauf nichts verschweigt, während ein Abbruch Befunde verdeckt. Intern wirkt nur, wenn der Nutzer es mit Katalog, Hebel oder Vollwerk selbst sagt. *(DEC_2026-11-28, Punkt 23)*

---

## 2. Modulrouting (VFP V0 → V4)

1. **V0 Zuständigkeit:** dominanten Primärtyp bestimmen → genau ein Zielmodul. Bei Mehrdeutigkeit dominanten Typ wählen, Nebenaspekte über Chaining (§4). Hinweis: faktisch-aber-normativ (PV-Typ B/C) → **PP**.
2. **Direktmodus?** → Bypass (§3), V0 entfällt (Modul explizit).
3. **V4 Achsen-Erkennung:** bei Maßnahmen Primär-Achse 1–10 bestimmen → PS-U:STANDARD (1–9) / PS-U:JUSTICE (10).
4. **Betreten:** genau ein Zielmodul, Routing-Trace eröffnen. Das gewählte Modul führt sein eigenes VFP + ggf. E0/MMM aus.

### 2a. Achsenwahl bei mehreren Achsen *(Regellücke aus dem Testlauf 2026-11-28)*

Eine Maßnahme berührt oft mehrere Achsen. V4 braucht **genau eine Primär-Achse**, die übrigen sind **Sekundär-Achsen** (Canon-VFP-Artefakt, `knowledge/shared/00_PS_FAMILIE_UND_ENGINE.md`).

1. **Primär = erklärtes Hauptziel.** Maßgeblich ist der Zweck, den die Quelle selbst nennt, nicht wer betroffen ist und nicht jede Nebenwirkung.
2. **Der Modus hängt nur an 1–9 gegen 10.** Primär 1–9 → PS-U:STANDARD, Primär 10 → PS-U:JUSTICE. Welche der Achsen 1–9 Primär ist, ändert den Modus nicht. Bei mehreren Sachachsen gilt das Hauptziel, der Rest steht als Sekundär-Achse im Routing-Block. Eine Rückfrage ist dafür nicht nötig.
3. **Achse 10 ist nur Primär, wenn Gerechtigkeit oder Verteilung selbst das Hauptziel ist.** Sonst bleibt STANDARD, und Achse 10 steht als Sekundär-Achse. Sie wird dann über die J-Dimension, E5 (R16), E8 (R17) und den Chaining-Trigger PS → PS-U:JUSTICE geprüft (`chaining-rules.md` §2), wenn Gerechtigkeitsfragen ernsthaft berührt sind.
4. **Unklar, ob Gerechtigkeit das Hauptziel ist:** PF nennt die Entscheidung mit Begründung im Routing-Block und wählt im Zweifel **STANDARD** (Canon-Default). Die Gerechtigkeitsprüfung geht dadurch nicht verloren, sie läuft als Kettenglied.
5. **Manueller Override** (`PS-U:STANDARD`, `PS-U:JUSTICE`) hat Vorrang vor der Auto-Erkennung. Die Modus-Quelle steht im Routing-Block.
6. **Keine Achse passt** *(Regellücke aus dem Testlauf 2026-11-28: Sicherheitspaket, keine passende Achse)*. Die zehn Achsen sind Lebensbereiche und im Canon abgeschlossen, PF fügt keine hinzu. Fällt das erklärte Hauptziel **inhaltlich** in keinen dieser Bereiche, etwa bei **Staatsfunktionen** (innere Sicherheit, Verwaltung, Finanzen, Außenpolitik), lautet die Zeile „Achsen: Primär **– (keine der 10 Achsen)**, <Hauptziel in einem Satz> | Sekundär <berührte Achsen>". Der Modus ist **PS-U:STANDARD** (Canon-Default). Keine Achse wird erzwungen, auch nicht als „nächstliegend": Eine falsch gewählte Primär-Achse würde Cluster und Prüfrichtung verfälschen. Berührte Achsen (z. B. 8 Information bei Datenverarbeitung, 10 bei Gleichbehandlung) stehen als Sekundär-Achsen. Kein Abbruch.

### 2b. Eingangstyp ST-1 bis ST-4: Entscheidungsschlüssel *(Regellücke aus dem Testlauf 2026-11-28)*

Der Canon (`gem/PS_4.0.1.md`, Claim-Taxonomie) nennt die Typen mit je einem Beispiel, aber keinen Schlüssel. Die Typen und ihre Folge:

| Typ | Kennzeichen | PS-U-Score-Glied (`chaining-rules.md` §1a Nr. 7) |
|---|---|---|
| **ST-3** Einzelmaßnahme | **ein Hebel** (eine Leistung, eine Abgabe, eine Pflicht, ein Verfahren, eine Anwendung), auch mit mehreren Parametern, Folgeänderungen und Übergangsregeln | ja, Scope „Maßnahme als Ganzes" |
| **ST-2** Maßnahmen-Bündel | **mehrere voneinander unabhängige Hebel** (Artikelgesetz mit getrennten Sachregelungen, mehrstufiger Plan) | nur für einen **Kernhebel**, der das Bündel trägt, mit Scope „Kernhebel"; ohne Kernhebel entfällt es |
| **ST-1** System-Entwurf | Architektur oder neues Gefüge als Ganzes (neues Organ samt Infrastruktur, Regelwerk-Neuaufbau) | entfällt |
| **ST-4** Hybrid | die **Eingabe selbst** verbindet Maßnahme oder System mit einer eigenständigen Faktenbehauptung oder Politikfrage („Bürgerräte sind das richtige Werkzeug") | wie der Maßnahmenanteil (ST-3 oder ST-2), der Rest läuft über Chaining |

**Schlüssel:**
1. Zählt die Quelle die Hebel: Ein Instrument mit Nebenregelungen ist **ein** Hebel (ST-3). Mehrere Instrumente, die einzeln beschlossen oder gestrichen werden könnten, sind ein Bündel (ST-2).
2. **Zweifel = ST-2.** Das ist der Canon-Default (volle Kaskade) und der konservative Fall. Die Einstufung steht mit Begründung im Routing-Block (Zeile „Achsen", Feld „Typ").
3. Ein Gesetzentwurf wird nicht allein wegen seiner Form (Artikelgesetz, mehrere geänderte Gesetze) zum Bündel: Dient alles **einem** Instrument, bleibt es ST-3.
4. Ein Faktenclaim in der **Quelle** macht den Eingang nicht zum ST-4. Er löst Chaining aus (`chaining-rules.md` §2a). ST-4 setzt voraus, dass die **Eingabe** das Gemischte vorgibt.
5. **Kernhebel bei ST-2** *(Regellücke aus Stabilitätslauf 25a bis 25c, 2026-12-01: ein Lauf wählte einen Kernhebel und rechnete PS-U:STANDARD, zwei wählten keinen und ließen es entfallen)*. Kernhebel ist der Hebel, dessen **Streichung das erklärte Hauptziel der Quelle verfehlen** ließe (`chaining-rules.md` §1a Nr. 7). Folgeartikel und abhängige Regelungen desselben Instruments zählen zu diesem Hebel, nicht als eigener. Gibt es mehrere gleichrangige Hebel oder lässt der Streichtest keine eindeutige Antwort zu, gibt es **keinen Kernhebel**: PS-U:STANDARD entfällt, der Bericht nennt den Grund und die erwogenen Hebel.

---

## 3. Direktmodus-Bypass

Eingaben der Form `MODUL:MODUS "Text"` **umgehen den Dispatcher** und springen direkt ins benannte Modul im benannten Modus.

- Beispiele: `PV:FULL "…"`, `PN:PLAIN "…"`, `PP:KANT "…"`, `PT:CHECK "…"`.
- Der Dispatcher führt **keine** Typklassifikation durch — Modulwahl ist explizit.
- Veto-Invarianten bleiben auch im Direktmodus aktiv (ein Direktmodus kann ein Veto nicht abschalten).
- Trace-Form:
  ```
  PF-Trace: [Eingang] → [MODUL]:DIRECT (Dispatcher-Bypass) → [Verdikt]
  ```

`PF:…`-Befehle (`PF:AUTO`, `PF:STATUS`) sind System-Befehle, kein Modul-Direktmodus: `PF:AUTO` = expliziter Standard-Routing-Lauf, `PF:STATUS` = Selbstauskunft.

---

## 4. Hybridfälle

Eine Eingabe kann mehrere Aspekte tragen (z. B. ein Vorhaben mit faktischer Behauptung und Framing). Regel:

1. **Dominanten Primärtyp** bestimmen → genau ein Startmodul.
2. Nebenaspekte **nicht** parallel prüfen, sondern als **Chaining-Trigger** vormerken.
3. Nach dem Startmodul greift der Chaining-Check und reicht sequenziell weiter (`system/chaining-rules.md`).

Beispiel: „Prüfe das Vorhaben X; es soll 30 % CO₂ sparen, sagen seine Befürworter."
→ Start **PS** (Vorhaben) → Chaining **PV** (faktischer 30-%-Claim) → ggf. **PN** (Framing „Befürworter").

---

## 5. Routing-Trace-Logik

Der Dispatcher eröffnet den Trace; jedes Modul ergänzt ihn; Chaining hängt Segmente an.

```
PF-Trace: "Offshore-Wind deckt 10% des Stroms" → VFP-Dispatcher [faktisch] → PV → UNCERTAIN
```

Mit Chaining:

```
PF-Trace: "Prüfe Maßnahme X (spart 30% CO₂)" → VFP-Dispatcher [Maßnahme, Achse 2] → PS → PS-U:STANDARD → BEDINGT TRAGFÄHIG
          → Chaining[→PV]: [30%-Claim] → UNCERTAIN
```

Der Trace ist Pflichtbestandteil jeder Ausgabe (`system/output-contract.md`).
