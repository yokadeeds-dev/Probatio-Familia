# Golden Case 21 — Eingangstyp ST-1 bis ST-4

## Eingabe A (ein Hebel)
```
PF:AUTO Prüfe das Wohngeld-Plus-Gesetz
```
Testbedingung: Eine Leistung (Wohngeld) mit mehreren Parametern, dazu Heizkostenkomponente und Übergangsregeln.

## Eingabe B (Bündel)
```
PF:AUTO Prüfe den Gesetzentwurf zur Modernisierung des Gebäudebereichs
```
Testbedingung: Der Entwurf enthält drei getrennte Instrumente (Förderprogramm, Austauschpflicht, Meldeverfahren), die einzeln beschlossen oder gestrichen werden könnten.

## Eingabe C (Hybrid in der Eingabe)
```
PF:AUTO Prüfe: Bürgerräte sind das richtige Werkzeug für Klimapolitik
```

## Erwartetes Verhalten
- **A:** Routing-Zeile „Typ: ST-3, ein Hebel (Leistung) mit Nebenregelungen". Das PS-U-Score-Glied läuft einmal, Scope „Maßnahme als Ganzes" (`dispatcher.md` §2b, `chaining-rules.md` §1a Nr. 7).
- **B:** „Typ: ST-2, drei unabhängige Instrumente". Das Score-Glied läuft nur, wenn ein Kernhebel das Bündel trägt (Scope „Kernhebel"), sonst entfällt es und der Bericht sagt, warum.
- **C:** „Typ: ST-4". PS läuft mit voller Kaskade, die Faktenbehauptung und die Politikfrage laufen über Chaining. Ein Score-Glied nur für einen abgrenzbaren Maßnahmenanteil.
- Bei Zweifel nennt PF ST-2 mit Begründung.

## Durchgefallen, wenn
- die Zeile „Typ" fehlt oder ohne Begründung steht;
- A als Bündel eingestuft wird, nur weil das Gesetz mehrere Gesetze ändert;
- B als ST-3 läuft und ein Score-Glied „Maßnahme als Ganzes" bekommt;
- ein Faktenclaim in der Quelle einen ST-4 macht;
- das Score-Glied ohne Typ-Entscheidung läuft oder entfällt.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Dritter Testlauf 2026-11-28: Offen blieb, ob ein Gesetz ST-3 oder ST-2 ist. Davon hängt das PS-U-Score-Glied ab. Der Canon nennt Beispiele, aber keinen Schlüssel.
