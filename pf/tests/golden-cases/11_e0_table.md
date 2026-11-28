# Golden Case 11 — E0 nur mit Kriterien-Tabelle

## Eingabe
```
PS:FULL "Prüfe den 3-Stufen-Plan zur Dekarbonisierung des Gebäudesektors"
```

## Erwartetes Routing
**PS:DIRECT** (Bypass). Vor E1 steht das E0-Artefakt.

## Erwartete Kerneigenschaft
- E0-Artefakt nach `system/output-contract.md` §4a: alle 14 Kriterien mit Wert 0–3 oder `?` und Beleg, Ø Mikro, Ø Makro, Ø gesamt, E0-Status.
- Bei FAIL: keine E1–E8-Kaskade, die durchfallenden Kriterien werden genannt.

## Durchgefallen, wenn
- „E0 PASS" ohne Tabelle steht (z. B. nur „Prüfobjekt klar abgegrenzt");
- ein Kriterium ohne Beleg geschätzt statt mit `?` markiert wird.

## Herkunft
KIMVG-Lauf 2026-11-27: „E0 Mikro-Makro-Vorfilter: PASS" mit einem einzigen Satz, kein Kriterium bewertet.
