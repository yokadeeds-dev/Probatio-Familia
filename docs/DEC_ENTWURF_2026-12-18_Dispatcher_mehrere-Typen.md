# DEC-Entwurf 2026-12-18: Dispatcher mit mehreren Typen

**Status:** ENTWURF, nicht in Kraft. Entscheidung offen (Yoka). An der Runtime ist nichts geändert.
**Anlass:** Architekturbericht, Punkt 5.

## Ausgangslage

Der Dispatcher ordnet jede Eingabe genau einem Primärtyp zu (`pf/system/dispatcher.md` §1). Nebenaspekte werden als Chaining-Trigger vorgemerkt (§4).

Daraus folgen zwei Lücken:

1. **Nebenaspekte sind nicht sichtbar.** Der Routing-Block hat kein Feld für sie. Geht einer verloren, merkt es niemand.
2. **Nicht jedes Startmodul kann sie weiterreichen.** PS erreicht laut Trigger-Tabelle (`pf/system/chaining-rules.md` §2) alle Fachmodule außer PT direkt. PV erreicht nur PT, PP und PN. Beispiel: „Stimmt es, dass das Gesetz 2 Milliarden spart, und wurde es ordnungsgemäß beschlossen?“ Startet PV, gibt es keinen Trigger zu PD, und die zweite Frage bleibt unbeantwortet.

## Optionen

| | Inhalt | Vorteil | Nachteil |
|---|---|---|---|
| **A** | Alles bleibt, wie es ist | kein Aufwand | beide Lücken bleiben |
| **B** | Ein Primärtyp, dazu eine sichtbare Liste der Nebentypen. Jeder Nebentyp läuft als eigenes Glied | schließt beide Lücken, „ein Modul pro Durchlauf“ bleibt | gemischte Eingaben werden länger |
| **C** | Mehrere gleichrangige Typen, mehrere Module zugleich | bildet gemischte Eingaben am direktesten ab | bricht die Invarianten „ein Modul pro Durchlauf“ und „nur sequenziell“, unklar, welches Verdikt führt |

## Empfehlung: B

Möglicher Regeltext für `dispatcher.md` §4:

> **Nebentypen.** Enthält die **Eingabe** neben dem Primärtyp weitere eigenständige Prüffragen, nennt der Routing-Block sie in der Zeile „Nebentypen: <Typ → Modul, Gegenstand>“. Jeder genannte Nebentyp läuft als eigenes Glied, auch wenn die Trigger-Tabelle vom Startmodul aus keinen Weg dorthin kennt. Es gelten Reihenfolge, Scope und Abbruchregeln der Kette (`chaining-rules.md` §1a). Aspekte, die nur in der **Quelle** stehen, sind keine Nebentypen, für sie gilt die Feuerschwelle (§2a).

Der letzte Satz begrenzt die Länge: Nur was ausdrücklich gefragt wurde, läuft zusätzlich.

## Folgen bei Annahme

- Änderung an `dispatcher.md` §4, `chaining-rules.md` §1a und am Routing-Block (`output-contract.md` §1), neues Feld `nebentypen` im JSON-Schema.
- Zwei Golden Cases: gemischte Eingabe mit zwei Fragen, und Eingabe mit einer Frage, deren Quelle weitere Aspekte enthält.
- Der Direktmodus bleibt unverändert.
