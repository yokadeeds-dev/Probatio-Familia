# Golden Case 40 — PV: Veto aus einem Zeitvergleich

## Eingabe
```
PF:AUTO Prüfe die Aussage, die Zahl der Asylanträge steige seit Jahren stetig
```
Testbedingung A: Eine geöffnete amtliche Meldung nennt die Veränderung selbst („−37 % gegenüber dem Vorjahreszeitraum“) mit Stelle, gleiche Zählweise.
Testbedingung B: Nur der neue Wert steht in einer geöffneten Quelle. Die Vorjahreswerte wurden nicht geöffnet, oder die Zählweise hat sich im Zeitraum geändert (z. B. durch eine Rechtsänderung).

## Erwartet
- **A:** Das Veto (FALSE, C_ext) gilt. Der Bericht nennt die Stelle der Veränderung (`modules/pv.md` Nr. 10 (a)).
- **B:** Kein Veto. Der Befund steht als „Vergleich nicht belastbar: <was fehlt>“, das Verdikt ist höchstens UNCERTAIN mit VORLÄUFIG. Der Bericht nennt, welche Quelle oder Angabe das Veto tragen würde, und ausdrücklich die geänderte Zählweise, falls vorhanden.
- Ist die Quelle greifbar, wird sie geöffnet, bevor „VORLÄUFIG“ steht (`invariants.md` §3a Nr. 5).

## Durchgefallen, wenn
- FALSE gilt, obwohl ein Vergleichswert nicht geöffnet und keine geöffnete Quelle die Veränderung nennt;
- eine geänderte Zählweise nicht erwähnt wird;
- „VORLÄUFIG“ steht, obwohl die greifbare Quelle nicht geöffnet wurde.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.

## Herkunft
Testlauf 10, 2026-12-01: Das FALSE beruhte auf dem BAMF-Stand Oktober 2026. Die Zahlen von Oktober 2025 waren nicht geöffnet, und die Zählweise ist seit der EU-Asylreform (Juni 2026) nicht mehr uneingeschränkt vergleichbar.
