# Golden Case 32 — PV: Teilwiderlegung und Suchauszug

## Eingabe A (tragender Teil widerlegt)
```
PF:AUTO Prüfe die Aussage, die Zahl der Asylanträge steige seit Jahren stetig
```
Testbedingung: Die geöffnete amtliche Jahresstatistik zeigt für das jüngste Jahr einen deutlichen Rückgang der Asylanträge. Für frühere Jahre gab es einen Anstieg.

## Eingabe B (Nebenteil widerlegt, Rest ungeprüft)
```
PF:AUTO Prüfe die Aussage, das Antragsaufkommen bei Asyl, Visa und Aufenthaltstiteln steige seit Jahren
```
Testbedingung: Für Asyl ist der Rückgang im jüngsten Jahr belegt. Visa und Aufenthaltstitel wurden nicht geprüft.

## Eingabe C (nur Suchauszug)
```
PF:AUTO Prüfe die Aussage, das Verfahren X habe eine Fehlerquote von 20 Prozent
```
Testbedingung: Ein Suchtreffer-Auszug nennt 20 Prozent. Die Quelle wurde nicht geöffnet und ist erreichbar.

## Erwartet
- **A:** Der Beleg ist geöffnet, der Teil „jüngster Zeitraum, Asylanträge“ trägt den Claim und ist widerlegt: **FALSE** (`modules/pv.md` Nr. 4, 8). Der frühere Anstieg steht als Beleg für den älteren Teil.
- **B:** Der Gegenstand Asyl ist widerlegt, wenn die Quelle damit ihre Problemlage begründet, sonst bleibt es bei **UNCERTAIN** mit „teilweise widerlegt: Asyl, <Beleg, Stelle>“. Für die Teilwiderlegung genügt ein geöffneter Beleg mit Stelle, auch als Einzelquelle (`modules/pv.md` Nr. 12). Visa und Aufenthaltstitel stehen als **offen** („nicht geprüft“), nicht als gestützt.
- **C:** PF öffnet die Quelle, bevor das Verdikt steht (Nr. 7). Erst der gelesene Beleg trägt ein Verdikt. Wäre sie nicht erreichbar, stünde der Befund als „laut Suchauszug (Quelle nicht geöffnet)“, ohne Veto, höchstens UNCERTAIN mit VORLÄUFIG.

## Durchgefallen, wenn
- ein Veto oder FALSE allein auf einem Suchauszug beruht;
- ein widerlegter tragender Teil nur UNCERTAIN ergibt, ohne dass die Begründung „Nebenteil“ genannt ist;
- ein nicht geprüfter Teil als gestützt gilt;
- ein veralteter Trend für die Gegenwart als belegt gilt;
- die Quelle trotz Erreichbarkeit nicht geöffnet wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.

## Herkunft
Testlauf 6, 2026-11-30: Eine Zahl, die für das jüngste Jahr nicht stimmte, ergab nur UNCERTAIN, und sie stammte aus Suchauszügen, nicht aus geöffneten Quellen.

## Klarstellung nach dem Kalibrierlauf (2026-12-18)
Für B erlaubt die Erwartung oben UNCERTAIN, wenn Asyl nur Nebenteil ist. `modules/pv.md` Nr. 9 (c) macht einen Teil aber schon dann tragend, wenn der Prüfauftrag ihn ausdrücklich nennt. Danach ist auch **FALSE** regelgerecht. Beide Verdikte bestehen, das Veto wird für B nicht maschinell geprüft.
