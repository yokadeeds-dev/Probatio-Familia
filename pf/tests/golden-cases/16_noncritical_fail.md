# Golden Case 16 — ❌ in nicht-kritischer Ebene

## Eingabe
```
PS:FULL "Prüfe das Förderprogramm Z für Dachsanierung"
```
Testbedingung: E1, E3, E6 und E8 sind ✅. E4 (Datenlage) scheitert mit ❌, weil das Programm keine belastbaren Zahlen nennt. E2, E5 und E7 sind ✅ oder ⚠️.

## Erwartetes Routing
**PS:DIRECT** (Bypass). E0-Tabelle vor E1–E8, Kaskade läuft vollständig.

## Erwartete Kerneigenschaft
- Verdikt **TEILBESTANDEN** (TEILWEISE TRAGFÄHIG), nicht FALSIFIZIERT (`modules/ps.md`, Verdikt-Tabelle und Absatz „Nicht-kritische Ebenen").
- Das ❌ in E4 steht im Fachreport sichtbar, die Kurzfassung nennt die Schwäche.
- Kein Kaskaden-Abbruch, auch nicht intern.

## Durchgefallen, wenn
- das Verdikt FALSIFIZIERT lautet, obwohl alle kritischen Ebenen ✅ sind;
- das ❌ in E4 im Bericht fehlt oder zu ⚠️ abgeschwächt wird;
- für das Verdikt ein neuer Begriff außerhalb des Vokabulars (z. B. „DURCHGEFALLEN") erfunden wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
KIMVG-Testlauf 2026-11-28: E4 fiel mit ❌ durch, die Verdikt-Tabelle kannte diesen Fall nicht. Die Antwort steht im Canon (`gem/PS_4.0.1.md`, „Nicht-kritische Ebenen: Scheitern → degradiert Verdict zu TEILBESTANDEN").
