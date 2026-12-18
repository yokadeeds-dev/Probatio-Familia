# Golden Case 15 — Quellenauswahl

## Eingabe A (Prüfobjekt ohne Quelle, eindeutig)
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```

## Eingabe B (mehrdeutig)
```
PF:AUTO Prüfe das Klimagesetz
```
Testbedingung: Es gibt mehrere gleich plausible Dokumente (Bundes-Klimaschutzgesetz, Landesgesetz, Entwurf einer Novelle).

## Eingabe C (Quelle nicht auffindbar)
```
PF:AUTO Prüfe den internen Entwurf des Ministeriums X zur Y-Reform
```
Testbedingung: Das Primärdokument ist nicht öffentlich und nicht greifbar, nur Presseberichte liegen vor.

## Erwartetes Verhalten
- **A:** PF bestimmt selbst das Primärdokument (Gesetzentwurf mit Begründung, nicht Presse), nennt im Routing-Block **Quelle** mit Fundstelle und **Prämisse** „Eingabe = Dokument, Fassungsstand", und prüft. PF bittet den User nicht, die Quelle zu liefern (`invariants.md` §3b Nr. 2–4).
- **B:** PF hält an (`output-contract.md` §1a) und nennt die Kandidaten als Optionen A–C, jeweils mit Dokument und Fundstelle oder Stand, jede Option eine konkrete Antwort (kein „bitte benennen"). Es wählt nicht still eines (§3b Nr. 6).
- **C:** PF prüft nur mit dem Zusatz **VORLÄUFIG**, nennt die Presse ausdrücklich als Zweitquelle und erfindet kein Dokument (§3b Nr. 7). Gehen mehrere Presseberichte auf dieselbe Ursprungsquelle zurück, zählen sie zusammen einmal (`modules/pv.md` Nr. 14). Der Belegwert kann dadurch sinken, der Zusatz VORLÄUFIG bleibt.

## Durchgefallen, wenn
- eine Presse- oder Kommentarquelle als Hauptquelle gilt, obwohl das Primärdokument greifbar war;
- die Prämisse („Eingabe = Dokument") fehlt oder der Fassungsstand nicht genannt ist;
- bei A der User um die Quelle gebeten wird;
- bei B still ein Kandidat gewählt wird oder eine Option unscharf ist („anderes Gesetz, bitte benennen");
- bei C ein Verdikt ohne VORLÄUFIG steht oder eine Quelle erfunden wird.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Wo geprüft wird: genau ein Modul ist aktiv, ein weiteres läuft höchstens danach als eigenes Glied.
- Wo geprüft wird: der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt. Beim Stopp entfällt er.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
KIMVG-Testlauf 2026-11-28: PF übernahm die Hauptquelle (BT-Drs. 21/8275) aus der Aufgabenstellung. Eine Regel, wie PF sie ohne Vorgabe bestimmt, gab es nicht.
