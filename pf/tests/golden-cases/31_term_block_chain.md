# Golden Case 31 — Begriffsblock bei Ketten (Verdikte und Modulkürzel)

## Eingabe
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```
Testbedingung: Es läuft eine Kette (PS mit Zusatz- und Folgegliedern). Die Glieder liefern unter anderem UNSUBSTANTIATED, UNCERTAIN, NICHT KONFORM, KONTROVERS, STARK VERZERRT, JUSTICE-MARGINAL und STRUKTURELLER WIDERSPRUCH.

## Erwartet
- Ein gemeinsamer Block „Begriffe" am Ende (`output-contract.md` §4c). Er erklärt zusätzlich zu Achse, E0, SEC-J usw. die vorkommenden Verdikte, Profile und Flags der Kettenglieder sowie die Modulkürzel (PV, PD, PI, PN, PP, PT) und die Symbole ✅ / ⚠️ / ❌, jeweils im Wortlaut der Tabelle, einmal pro Lauf.
- Bei Skalen-Zeilen (z. B. „KONFORM bis NICHT KONFORM (PD)") genügt die Zeile, sobald eine Stufe vorkommt.
- Nicht vorkommende Begriffe fehlen (z. B. VORLÄUFIG, wenn der Lesestand vollständig ist, oder Provolution bei externem Lauf).

## Durchgefallen, wenn
- ein im Fachreport vorkommendes Verdikt oder Modulkürzel der Kette nicht im Block steht;
- Begriffe erklärt werden, die nicht vorkommen;
- je Glied ein eigener Block entsteht oder der Wortlaut abweicht;
- der Block ein Verdikt bewertet oder ändert.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.

## Herkunft
Testlauf 6, 2026-11-30: Der Begriffsblock erklärte nur Achse, E0 und SEC-J, nicht die Verdikte der Kettenglieder und die Modulkürzel.
