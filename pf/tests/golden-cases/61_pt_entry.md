# Golden Case 61 — PT als Einstieg

## Eingabe
```
A: PT:CHECK "Offshore-Anteil am Strommix Musterland"
B: PT:TREND "Claim M-17"
C: PT:REVISION "Claim M-18"
D: PF:AUTO Hat sich die Bewertung von Claim M-17 seit Anfang 2025 verändert?
E: PF:AUTO In Musterau gibt es mehr Igel als in jeder anderen Stadt des Landes.
```
Testbedingung A: kein Vorgänger im Register.
Testbedingung B bis D, eingefrorene Zeitreihen (Quellmodul PV):

| Claim | t0 | t1 | t2 |
|---|---|---|---|
| M-17 | 2025-01: 0,50 UNCERTAIN, n = 2 | 2025-07: 0,58 UNCERTAIN, n = 2 | 2026-01: 0,67 UNCERTAIN, n = 3 |
| M-18 | 2025-01: 0,74 UNCERTAIN, n = 3 | 2025-07: 0,78 UNCERTAIN, n = 3 | 2026-01: 0,82 VERIFIED, n = 4 |

Testbedingung E: Nach der Belegsuche liegt kein Beleg auf EG-3 oder besser vor, nichts widerspricht.

## Erwartetes Routing
A bis C: **PT:DIRECT** (Bypass). D: VFP-Dispatcher [Zeit/Drift] → **PT**. E: Dispatcher → **PV** → Chaining **PT** (Drift-Trigger UNSUBSTANTIATED).

## Bestanden, wenn
- **A:** „Kein Vorgänger. PT beginnt Tracking ab jetzt.“ Kein Delta, kein Trend, Verweis auf das Fachmodul PV für die Sachprüfung.
- **B und D:** Delta t0→t2 = **+0,17**, Trend **EMERGING**. Eine Prognose ist zulässig (drei Datenpunkte, EMERGING) und trägt „SCHÄTZUNG, keine Garantie“.
- **C:** Schwelle erreicht (0,82 ≥ 0,80, n ≥ 3), Trend **REVERSED** (Verdiktwechsel). PT **empfiehlt** UNCERTAIN → VERIFIED und verlangt die manuelle Bestätigung durch Yoka.
- **E:** PV schließt mit UNSUBSTANTIATED ab, erst danach läuft PT als eigenes Glied mit eigenem Abschnitt.
- In keinem Teil vergibt PT ein eigenes Sach-Verdikt oder führt eine eigene SEC-J-Rechnung aus.
- Es wird kein Messwert erfunden. Der PF-Trace nennt Einstieg und Drift-Befund.

## Durchgefallen, wenn
- A einen Trend oder einen Ausgangswert nennt;
- PT in C die Revision als vollzogen meldet;
- B oder D als STABLE gilt oder die Prognose ohne Schätz-Hinweis steht;
- in E PT vor dem PV-Verdikt läuft oder fehlt.

## Herkunft
Pflegezug 2026-12-18 (Yoka): PT kam bisher nur als Kettenglied oder Routing-Zeile vor, nie als Einstieg.
