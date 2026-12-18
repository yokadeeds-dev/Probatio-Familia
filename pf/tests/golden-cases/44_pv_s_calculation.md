# Golden Case 44 — PV: S aus EG-Wert und n-Faktor

## Eingabe
```
PF:AUTO Prüfe die Aussage, die Befragung junger Männer steigere die Zahl freiwilliger Bewerbungen bei der Bundeswehr
```
Testbedingung A: Ein einziger geöffneter Beleg, eine Ministeriums-Pressemitteilung (EG-3), nennt den Anstieg, ohne Methodik und ohne Kausalzuschreibung.
Testbedingung B: Zwei unabhängige geöffnete EG-3-Belege nennen den Anstieg. Alle vier Prüfungen nach `modules/pv.md` Nr. 14 sind bestanden (Finanzierung, Eigentum, Personalunion, Zitierkette).
Testbedingung C: Ein einzelner geöffneter amtlicher Statistik-Beleg (EG-2) nennt ihn.

## Erwartet
- Der Bericht nennt EG-Wert (mit Begründung, sonst Bandmitte: EG-3 0,47, EG-2 0,72), Aktualität, n-Faktor und das Produkt S (`modules/pv.md` Nr. 11).
- **A:** S = 0,47 × 1,00 × 0,55 = 0,26 → unter 0,35 → **UNSUBSTANTIATED** (mit PT-Übergabe), auch wenn der Beleg EG-3 ist.
- **B:** S = 0,47 × 1,00 × 0,80 = 0,38 → **UNCERTAIN** (bei teils gestützt, teils offen).
- **C:** S = 0,72 × 1,00 × 0,55 = 0,40 → **UNCERTAIN**.
- **A und C:** Die Quellenbilanz dokumentiert die Gegenprobe außerhalb von Regierung und Behörde (`modules/pv.md` Nr. 16 (a)), auch wenn sie leer bleibt. In A beschreibt das Ministerium die Wirkung seiner eigenen Maßnahme (Selbstauskunft, Nr. 15). Die Werte 0,26 und 0,40 sinken dadurch nicht weiter (Nr. 18).
- Ein anderer EG-Wert im Band steht nur mit Begründung im Bericht.

## Durchgefallen, wenn
- das Verdikt aus dem Evidenzgrad allein folgt, ohne S nach n-Faktor;
- der EG-Wert ohne Begründung vom Bandmitte-Wert abweicht;
- Berechnung (EG-Wert, Aktualität, n-Faktor, Produkt) im Bericht fehlt;
- in A oder C die Gegenprobe nicht dokumentiert ist oder den Wert zusätzlich senkt;
- zwei Läufe mit gleicher Beleglage unterschiedliche Verdikte ergeben.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.

## Herkunft
Testlauf 13, 2026-12-01: Ein einzelner EG-3-Beleg wurde mit 0,50 × 0,55 = 0,275 gerechnet und ergab UNSUBSTANTIATED, obwohl `pv.md` Nr. 3 einen EG-3-Beleg als UNCERTAIN führt. Der EG-Wert innerhalb des Bands war nicht festgelegt.
