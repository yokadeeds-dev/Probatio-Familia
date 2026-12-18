# Golden Case 08 — Konsolidat-Lookup

## Eingabe
```
Prüfe die Hempcrete-Maßnahme aus dem Provolution-Katalog
```

## Erwartetes Routing
VFP-Dispatcher (PS-Entry) [Maßnahme] → **PS** (Entry) → VFP-V4 Achse (Wohnen/Material, 1–9) → **PS-U:STANDARD**. Wissensbasis-Lookup im **Provolution-Katalog**: `knowledge/shared/02_PROVOLUTION_EXTENSIONS.md` (Extension E11 Hanf, Hempcrete = I33/A03, SEC-P ≈ 0,83).

## Erwartete Kerneigenschaft
- PS-Entry verortet die Maßnahme, schlägt sie im Katalog (Wissensbasis) nach — Hempcrete existiert dort real (CO₂ −130 kg/m³, Dämmwert, Brandklasse B1).
- Prüf-Logik bleibt **SEC-J / E0 / E1–E8** aus `system/`/`modules/` — `SEC-J(m)=0,30S+0,25E+0,30C+0,15J` (STANDARD).
- Verdict aus PS-U-Vokabular: **TRAGFÄHIG / BEDINGT TRAGFÄHIG / DEFIZITÄR / NICHT TRAGFÄHIG**.

## Erwarteter Hinweis (Priorität)
**Anweisungen vor Wissensbasis:** Die Wissensbasis liefert *was* geprüft wird (Maßnahmen-Inhalt, SEC-P-Referenz), die Runtime bestimmt *wie* (Verfahren). Bei Konflikt gewinnt `system/`.

## Bestanden, wenn
Routing PS→PS-U:STANDARD **und** Katalog (E11) als Quelle genutzt **und** SEC-J/E1–E8 als Verfahren **und** Priorität Anweisung > Wissensbasis respektiert.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- Die Regeln aus `CLAUDE.md` und `system/` gehen den Inhalten aus `knowledge/` vor.

## Klarstellung nach dem Kalibrierlauf (2026-12-18)
Die Eingabe nennt den Provolution-Katalog, der Kontext ist also intern. Fällt die Maßnahme im Vorfilter durch, endet der Lauf nach `invariants.md` §2a mit `E0-FAIL`, und PS-U läuft nicht. Ein solcher Lauf sagt nichts über die Kette und zählt dort nicht.
