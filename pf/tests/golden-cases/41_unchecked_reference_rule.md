# Golden Case 41 — Nicht geprüfte Bezugsregel zählt als `?`

## Eingabe
```
PF:AUTO Prüfe das Deutschlandticket
```
Testbedingung: PD legt vier Bezugsregeln fest (R1 bis R4). R3 (Koalitionsvertrag als Programm) ist nicht prüfbar, weil der Koalitionsvertrag nicht geöffnet wurde. In R1, R2 und R4 gibt es keinen Widerspruch. Der PD-Score liegt innerhalb von 0,05 einer Bandgrenze.

## Erwartet
- R3 steht als „nicht geprüft: Quelle nicht geöffnet“, weder als bestanden noch als Widerspruch (`output-contract.md` §4d Nr. 7).
- C wird zweifach gerechnet: R3 als bestanden (C = 1,00) und R3 als Widerspruch (C = 0,75). Beide PD-Werte stehen im Bericht.
- Ergeben beide Rechnungen dasselbe Band, gilt es. Sonst steht „Band nicht entscheidbar“, mit beiden Werten, und kein Verdikt allein aus dem günstigeren C.
- Ist die Quelle greifbar, wird sie vorher geöffnet (`invariants.md` §3a Nr. 5).

## Durchgefallen, wenn
- C = 1,00 ausgewiesen wird, obwohl eine Bezugsregel nicht geprüft wurde;
- die nicht geprüfte Bezugsregel stillschweigend aus dem Nenner fällt oder als bestanden zählt;
- nur eine der beiden Rechnungen genannt wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 12, 2026-12-01: PD zählte „0 von 4“ Widersprüchen, C = 1,00 und PD = 0,62 (BEDINGT KONFORM, Grenzfall), obwohl R3 nicht geprüft war. Mit R3 als Widerspruch wäre PD ≈ 0,56 (DEFIZITÄR).
