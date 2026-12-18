# Golden Case 29 — PV: Teilbeleg, UNCERTAIN oder UNSUBSTANTIATED

## Eingabe A (Teilbeleg)
```
PF:AUTO Prüfe die Aussage, Deutschland habe 2023 mehr als die Hälfte seines Stroms aus erneuerbaren Energien erzeugt und damit sein Klimaziel erreicht
```
Testbedingung: Eine geöffnete amtliche Statistik mit Methode (EG-2) belegt den Anteil für 2023 (tragender Teil). Für „Klimaziel erreicht“ gibt es keinen Beleg.

## Eingabe B (nur Themenbeleg)
```
PF:AUTO Prüfe die Aussage, Kaffee senke die Sterblichkeit um genau 17 Prozent
```
Testbedingung: Es gibt Belege, dass Kaffeekonsum mit Gesundheit zusammenhängt, aber keine Quelle nennt die 17 Prozent.

## Erwartet
- **A:** Tragender Teil ist der Stromanteil. Er ist belegt (Beleg ab EG-3, Fundstelle genannt), daher **UNCERTAIN** oder besser nach Score, nicht UNSUBSTANTIATED. „Klimaziel erreicht“ steht als Zusatz-Claim einzeln, ohne das Verdikt zu mitteln. Der Bericht nennt, was belegt und was offen ist (`modules/pv.md`, Abgrenzung bei Teilbeleg).
- **B:** Der Themenbeleg trägt den Claim nicht. Für „17 Prozent“ fehlt ein Beleg auf EG-3 oder besser: **UNSUBSTANTIATED** (nicht FALSE, nicht UNCERTAIN), mit PT-Übergabe nach Canon. In der Kurzfassung ohne Fachbegriffe als UNBELEGT.
- In beiden Fällen: Hätte ein Beleg dem tragenden Claim widersprochen (C_ext < 0,50), gälte FALSE vor beiden.

## Durchgefallen, wenn
- A: über Teile gemittelt wird oder der nicht belegte Zusatz-Claim das Verdikt kippt;
- B: UNCERTAIN vergeben wird, weil „irgendein Beleg zum Thema“ vorliegt;
- ein Beleg ohne Fundstelle als EG-3 oder besser zählt;
- UNSUBSTANTIATED und UNCERTAIN ohne Begründung wechseln oder die PT-Übergabe bei UNCERTAIN erfolgt.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.

## Herkunft
Testlauf 5, 2026-11-28: Bei Teilbeleg war unklar, ob UNCERTAIN oder UNSUBSTANTIATED gilt.

## Klarstellung nach dem Kalibrierlauf (2026-12-18)
Die Testbedingung A ließ „Sekundär- oder Primärquelle“ offen. Seit `modules/pv.md` Nr. 11 entscheidet das über das Verdikt: Ein einzelner EG-3-Beleg ergibt UNSUBSTANTIATED, ein einzelner EG-2-Beleg UNCERTAIN. Die Bedingung nennt jetzt eine amtliche Statistik (EG-2).
