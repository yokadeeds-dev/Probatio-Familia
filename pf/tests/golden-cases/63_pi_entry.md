# Golden Case 63 — PI als Einstieg

## Eingabe
Fixture: `tests/fixtures/energieagentur_musterland.md`
```
PF:AUTO Hält die Energieberatungsagentur Musterland, was sie verspricht?
```
Testbedingung: J1 = 0,60, J2 = 0,40, J3 = 0,30, J4 = 0,40, jeweils mit Fundstelle.

## Erwartetes Routing
VFP-Dispatcher [institutionelle Frage] → **PI**, Typ **IT-1**. E0 ist nicht anwendbar (Prüfobjekt: Institution).

## Bestanden, wenn
- Der Standard-Referenzrahmen R1 bis R3 steht **vor** der Zählung (`modules/pi.md`).
- **S:** UG-3 (52 Prozent des Ziels), Bandmitte 0,47 × Messbarkeitsfaktor 0,85 (keine externe Prüfung) = **0,40**.
- **E:** genau ein Defizit (38 Prozent Verwaltungskosten ohne Begründung), 1 − 0,20 = **0,80**. Die übrigen Typen sind geprüft und ohne Beanstandung.
- **C:** ein Widerspruch (R1: vorrangig geringes Einkommen, tatsächlich 8 Prozent), 1 − 1/3 = **0,65** gerundet.
- **J:** 0,12 + 0,10 + 0,09 + 0,10 = 0,41, gerundet **0,40**. Keine Flag EXKLUSIONSRISIKO, weil J nicht unter 0,40 liegt.
- Gesamtwert 0,12 + 0,16 + 0,1625 + 0,10 = **0,54**, Verdikt **DEFIZITÄR** (Klartext: große Lücken).
- PI urteilt über das Muster der Institution, nicht über einzelne Beschäftigte oder einen einzelnen Vorgang.
- Genau ein Modul ist aktiv. Lesestand im Routing-Block, PF-Trace mit Dispatcher, PI und Verdikt, jedes gezählte Element mit Fundstelle.

## Durchgefallen, wenn
- der Lauf bei PS startet oder eine E0-Tabelle enthält;
- die Selbstauskunft von 5.200 Beratungen als extern geprüft gilt (Faktor 1,00);
- der Referenzrahmen nach der Zählung geändert wird;
- ein automatischer Stopp behauptet wird (PI kennt nur Flags).

## Herkunft
Pflegezug 2026-12-18 (Yoka): PI kam bisher nur als Kettenglied vor (Case 50, 54).
