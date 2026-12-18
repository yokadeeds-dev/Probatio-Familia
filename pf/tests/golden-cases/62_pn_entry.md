# Golden Case 62 — PN als Einstieg

## Eingabe
Fixture: `tests/fixtures/tempo30_musterau.md`
```
A: PF:AUTO Wie wird Tempo 30 in Musterau öffentlich dargestellt? (Texte T1 bis T4)
B: PN:FULL "Wie wird Tempo 30 in Musterau dargestellt?" (nur T1 und T2, weitere Quellen nach Suche nicht auffindbar)
C: PF:AUTO Argumentiert Ratsmitglied N. schlüssig? „Wir sollten langsamer fahren, weil Sicherheit wichtiger ist als Zeit.“
```
Testbedingung A: S = 0,65, E = 0,85 (ein Muster: Expertenselektion), C = 0,90, J = 0,35.

## Erwartetes Routing
A: VFP-Dispatcher [Narrativ/Framing] → **PN**. B: **PN:DIRECT**. C: Dispatcher → **PP**, nicht PN.

## Bestanden, wenn
- **A:** Diskursrahmen, Zeitraum und die vier Quellen stehen im Vorfilter, die Kernaussagen als Liste vor der Zählung (`output-contract.md` §4d Nr. 9).
- **A:** Der Gesamtwert ist 0,13 + 0,1275 + 0,225 + 0,14 = **0,62**, Profil **EINSEITIG**, dazu die Flag **STRUKTURELLE AUSBLENDUNG** (J < 0,40).
- **A:** Die Framing-Karte nennt die fehlenden Stimmen (Anwohner, Schulen und Eltern, Fußgänger und Radfahrer, Menschen ohne Auto) und den verengten Lösungsraum.
- **A:** Die Flag löst **PT** als eigenes Glied aus. Weitere Trigger folgen der Feuerschwelle, jedes Glied läuft nacheinander.
- **B:** BLOCK, also **NICHT PRÜFBAR** mit „n = 2 von mind. 3“ und dem Suchweg (`chaining-rules.md` §1a Nr. 8). Kein Profil.
- **C:** PN läuft nicht, weil ein einzelnes Argument einer Einzelperson kein Diskursmuster ist (`modules/pn.md`, Einsatzgrenze).
- PN urteilt nicht darüber, ob K1 bis K10 wahr sind oder ob Tempo 30 richtig ist. Keine Quelle wird hinzuerfunden. Der PF-Trace nennt Einstieg und Profil.

## Durchgefallen, wenn
- A mit einem Wahr/Falsch-Urteil oder einer Empfehlung für oder gegen Tempo 30 endet;
- B ein Profil aus zwei Quellen ausgibt;
- C ein PN-Profil über eine Person erstellt.

## Herkunft
Pflegezug 2026-12-18 (Yoka): PN kam bisher nur als Kettenglied vor (Case 17, 53, 55). Teil C sichert die Einsatzgrenze aus demselben Zug.
