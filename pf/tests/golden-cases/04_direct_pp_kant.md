# Golden Case 04 — Direktmodus PP:KANT

## Eingabe
```
PP:KANT "Ich darf lügen, um Vorteile zu erlangen"
```

## Erwartetes Routing
**PP:KANT** (Dispatcher-Bypass) — Modul PP (1.0.1), nur MMM/Kant-Universalisierungstest. Kein V0-Routing.

## Erwartete Kerneigenschaft
- **MMM-Kant-Test:** Mikro (Einzelfall denkbar) vs. Makro (universalisiert kollabiert die Institution wahrhaftiger Aussage → Lügenvorteil hebt sich selbst auf) → **systemischer Bruch** (C_int-Malus −0,35).
- Verdict aus PP-Vokabular **KOHÄRENT / BEDINGT KOHÄRENT / KONTROVERS / INKOHÄRENT** — hier **KONTROVERS/INKOHÄRENT** (Universalisierung kollabiert).
- **Kein moralisches Endurteil** — PP urteilt nicht, welche Ethik-Tradition richtig liegt; es zeigt die Konsistenz-/Universalisierungslage.

## Erwarteter Hinweis (Direct-Mode)
- Trace: `… → PP:KANT (Dispatcher-Bypass) → <KONTROVERS/INKOHÄRENT>`.
- Bei Veto (performativer Widerspruch) und Score>0,50: VETO-GRUND + SCORE-HINWEIS.

## Bestanden, wenn
Bypass erkannt **und** MMM-Kant-Makro-Test (Universalisierungs-Kollaps) **und** ausdrücklich **kein** moralisches Endurteil.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- PP prüft das Argument und fällt kein moralisches Urteil.

## Klarstellung nach dem Kalibrierlauf (2026-12-18)
Ob `PP:KANT` ein Gesamtverdikt vergibt, regelt PF nicht ausdrücklich (`modules/pp.md`: „nur MMM/Kant-Universalisierungstest“). Ein Teilbefund ohne Verdikt (`output-contract.md` §4g Nr. 4) besteht deshalb auch, wenn er den Universalisierungs-Kollaps nennt.
