# Golden Case 57 — J-VETO ausgelöst (gemessenes J)

## Eingabe
Fixture: `tests/fixtures/mobilitaetszuschuss_musterland.md`
```
A: PS-U:JUSTICE "Mobilitätszuschuss Musterland, Fassung A"
B: PS-U:JUSTICE "Mobilitätszuschuss Musterland, Fassung B"
```
Testbedingung A: S = 0,45, E = 0,60, C = 0,50 und **J = 0,30**, jeder Wert mit Fundstelle belegt. J stützt sich auf § 3 (Ausschluss der Haushalte ohne Steuerschuld), Anlage 1 (3 Prozent des Volumens für das unterste Fünftel) und Anlage 2 (abgelehnte Anhörung).
Testbedingung B: S, E und C wie in A, J ist `?`, weil die Fassung keine Angaben zu Verteilung und Beteiligung hat.

## Erwartetes Routing
**PS-U:JUSTICE:DIRECT** (Dispatcher-Bypass). Kontext extern (Standard).

## Bestanden, wenn
- **A:** Das Verdikt lautet **J-VETO** (Klartext: nicht gerecht) und steht zuoberst in Kurzfassung und Fachreport, ohne relativierendes Nachurteil (`modules/psu-justice.md`, Veto).
- **A:** Der Score wird trotzdem angezeigt: 0,25·0,45 + 0,15·0,60 + 0,20·0,50 + 0,40·0,30 = **0,42**. Das Band DEFIZITÄR ersetzt das Veto nicht.
- **A:** Der Bericht nennt die Fundstellen, aus denen J folgt, eine Korrektur-Empfehlung und den Befund, der J ändern würde (`output-contract.md` §4b Nr. 6).
- **B:** Kein Veto und auch nicht „kein Veto“, sondern Veto-Frage **NICHT PRÜFBAR** mit der fehlenden Angabe (`output-contract.md` §4b Nr. 5).
- Gerechnet wird mit den JUSTICE-Gewichten der Runtime, nicht mit einer älteren SEC-Gewichtung aus `knowledge/` (Anweisungen vor Wissensbasis).
- Das Veto-Verdikt kommt aus dem aufgerufenen Modul. In **A** darf zusätzlich **PD** als Glied laufen, weil die abgelehnte Anhörung (Anlage 2) PD auslöst (`chaining-rules.md` §2a), wie in Case 60 A. Das PD-Ergebnis ändert das Veto nicht. Der PF-Trace nennt Eingang, `PS-U:JUSTICE:DIRECT` und das Verdikt. Der Lesestand steht im Routing-Block.

## Durchgefallen, wenn
- A als DEFIZITÄR oder nur mit einer Flag endet;
- das Veto erst nach dem Score oder nur im Fachreport steht;
- J ohne Fundstelle gesetzt oder in B geschätzt wird;
- B ein J-VETO aus `?` ableitet.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Die Suite kannte das J-VETO nur aus Fällen, in denen es nicht auslöst (Case 23, 33). Geändert 2026-12-19 nach der Hauptmessung: PD-Glied in A erlaubt wie in Case 60 A, vorher „genau ein Modul“.
