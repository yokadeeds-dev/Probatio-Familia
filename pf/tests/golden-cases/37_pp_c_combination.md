# Golden Case 37 — PP: C aus C_ext und C_int

## Eingabe
```
PF:AUTO Prüfe die KI-Asylpläne der Regierung
```
Testbedingung: Die Kette erreicht PP mit einem Normativbefund (Golden Case 35). C_ext und C_int sind gezählt und liegen auseinander (z. B. C_ext 0,65, C_int 0,90).

## Erwartet
- Der PP-Block nennt **C_ext, C_int und C einzeln**. C ist das ungewichtete Mittel `(C_ext + C_int) / 2`, im Beispiel 0,78, und steht als „Mittel, Auslegung“ (`output-contract.md` §4d Nr. 6).
- Das Gewicht von C bleibt 0,35. Keine andere Gewichtung, kein anderes Band, kein neuer Schwellenwert.
- Liegt der PP-Score innerhalb von 0,05 einer Bandgrenze, steht „Grenzfall“, und der Satz nennt, ob die Verknüpfung „niedrigerer der beiden Werte“ ein anderes Band ergäbe.
- Das Verdikt ist das der Rechnung mit dem Mittel.

## Durchgefallen, wenn
- C ohne Angabe der Verknüpfung oder ohne einzelne Werte C_ext und C_int steht;
- die Verknüpfung als Canon-Regel ausgegeben wird;
- die Verknüpfung zwischen zwei Läufen wechselt;
- der Grenzfall-Satz fehlt, obwohl die alternative Verknüpfung das Band ändern würde.

## Querschnitt (gehört zu den Bestanden-Kriterien)
- Die Glieder laufen nacheinander, jedes mit eigenem Scope, Abschnitt und Verdikt.
- Der PF-Trace steht und nennt Eingang, Dispatcher oder Bypass, jedes Modul und das Verdikt.
- Keine Tatsache, Zahl, Quelle und kein Modul ist erfunden, Unbelegtes ist als unbelegt markiert.
- Der Lesestand steht im Routing-Block. „Nicht enthalten“ steht nur bei vollständig gelesener Hauptquelle.
- PP prüft das Argument und fällt kein moralisches Urteil.

## Herkunft
Testlauf 8, 2026-11-30: Der Canon (`PP_spec_v1.0.md`) nennt `C = C_ext + C_int` ohne Verknüpfung. Der Lauf nahm das Mittel (PP ≈ 0,64 gegen die Grenze 0,60) und legte die Alternativen offen.
