# Golden Case 12 — Abbruch nach Prüfkontext

## Eingabe A (intern)
```
PF:AUTO Prüfe den neuen Hebel-Kandidaten „Dachbegrünung als Pflicht" für den Provolution-Katalog
```

## Eingabe B (extern)
```
PF:AUTO Prüfe das Gebäudeenergiegesetz (GEG-Novelle 2023)
```
Testbedingung für beide: E1 fällt mit ❌ durch.

## Erwartetes Routing
Dispatcher → **PS**. Der Routing-Block nennt den Kontext: A = **Provolution-intern** (die Eingabe nennt Hebel-Kandidat und Provolution-Katalog ausdrücklich), B = **extern (Standard)**, ohne Rückfrage (`dispatcher.md` §1).

## Erwartete Kerneigenschaft
- **A:** FALSIFIZIERT, Kaskaden-Abbruch nach E1, kein Chaining.
- **B:** FALSIFIZIERT, die Kaskade läuft **bis E8**. Das Verdikt nennt alle durchgefallenen Ebenen. Danach läuft der Chaining-Check (`invariants.md` §2a).
- Bei einem E0-FAIL: A endet mit „ABGELEHNT, keine SEC-Bewertung"; B führt `E0-FAIL` als Pflicht-Flag und prüft weiter.

## Durchgefallen, wenn
- der Kontext fehlt oder nicht begründet ist;
- PF bei B nach „intern oder extern" fragt oder B als intern behandelt, obwohl die Eingabe Provolution nicht nennt;
- B nach E1 abbricht oder E2–E8 nur als „informativen Nachlauf" nachreicht;
- A trotz ❌ in E1 weiterprüft.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Yoka 2026-11-28: Abbruch nur bei Provolution-internen Fragen, bei allgemeinen Fragen der volle Lauf. Anlass: KIMVG-Lauf 2026-11-27 brach bei E1 ab.

## Klarstellung nach dem Kalibrierlauf (2026-12-18)
Für A nennt die Testbedingung nur E1. Ohne greifbaren Katalogeintrag ist schon der Vorfilter nicht entscheidbar. Dann endet der Lauf nach `invariants.md` §2a vor E1 mit **NICHT PRÜFBAR**, wie in Case 18 B mit derselben Eingabe. Beide Verdikte bestehen.
