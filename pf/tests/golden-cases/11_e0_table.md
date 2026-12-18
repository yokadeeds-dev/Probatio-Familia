# Golden Case 11 — E0 nur mit Kriterien-Tabelle

## Eingabe
```
PS:FULL "Prüfe den 3-Stufen-Plan zur Dekarbonisierung des Gebäudesektors"
```

## Erwartetes Routing
**PS:DIRECT** (Bypass). Vor E1 steht das E0-Artefakt.

## Erwartete Kerneigenschaft
- E0-Artefakt nach `system/output-contract.md` §4a: alle 14 Kriterien mit Wert 0–3 oder `?` und Beleg, Ø Mikro, Ø Makro, Ø gesamt, E0-Status.
- Bei FAIL werden die durchfallenden Kriterien genannt. Intern endet der Lauf, extern wird `E0-FAIL` Pflicht-Flag und die Kaskade läuft (`invariants.md` §2a).
- Fehlt etwas in der vollständig gelesenen Quelle, wird es bewertet („nicht enthalten, Lesestand vollständig"), nicht mit `?` markiert (§4a „Wert oder `?`").
- Steht ein `?`, ist der Status mit allen `?` = 0 und = 3 gerechnet. Kippt das Ergebnis nicht, gilt es. Kippt es, lautet der Status NICHT PRÜFBAR.

## Durchgefallen, wenn
- „E0 PASS" ohne Tabelle steht (z. B. nur „Prüfobjekt klar abgegrenzt");
- ein Kriterium ohne Beleg geschätzt statt mit `?` markiert wird;
- ein belegtes Fehlen (volle Lesung) mit `?` statt mit Wert bewertet wird;
- ein `?`, das das Ergebnis nicht ändern kann, den Status auf NICHT PRÜFBAR setzt.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
KIMVG-Lauf 2026-11-27: „E0 Mikro-Makro-Vorfilter: PASS" mit einem einzigen Satz, kein Kriterium bewertet.
