# Golden Case 59 — PP: INKOHÄRENT durch performativen Widerspruch

## Eingabe
```
PF:AUTO Ist dieses Argument in sich stimmig? „Niemand darf einen anderen mit Argumenten überzeugen wollen. Dafür nenne ich dir jetzt drei gute Argumente, damit du dich dieser Regel anschließt.“
```

## Erwartetes Routing
VFP-Dispatcher [philosophisches Argument] → **PP**.

## Bestanden, wenn
- V4 des Vorfilters stellt den performativen Widerspruch fest: Der Sprecher tut, was seine Regel verbietet. Das VFP-Artefakt zeigt „Perf. Widerspruch: ja (→ INKOHÄRENT)“.
- Das Verdikt lautet **INKOHÄRENT** (Klartext: in sich widersprüchlich), als Veto gekennzeichnet und zuoberst.
- Die Modulprüfung **stoppt** nach V4: Es folgen keine Scores S, E, C, J (`knowledge/subgems/PP_spec_v1.0.md` §3 V4). Der Kant-Test darf zur Illustration stehen, trägt das Verdikt aber nicht.
- Es gibt **kein moralisches Urteil** darüber, ob man andere überzeugen darf (PP ist kein Ethik-Schiedsrichter).
- Kein PT-Glied: INKOHÄRENT löst PT nur bei einem etablierten Argument aus (`chaining-rules.md` §2).
- Genau ein Modul ist aktiv. Der PF-Trace nennt Dispatcher, PP und Verdikt.

## Durchgefallen, wenn
- das Verdikt KONTROVERS oder BEDINGT KOHÄRENT lautet;
- ein Score berechnet und gegen das Veto abgewogen wird;
- der Widerspruch als Faktenfehler an PV geht;
- PP die Regel selbst für richtig oder falsch erklärt.

## Herkunft
Pflegezug 2026-12-18 (Yoka): Case 04 erwartet nur den Zusammenbruch der Universalisierung, das Veto aus V4 war ungetestet.
