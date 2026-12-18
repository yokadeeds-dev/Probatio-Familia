# DEC 2026-12-18: Altfassungen des Kanons nach `canon/legacy/`

**Status:** entschieden von Yoka („nach Empfehlung“), Anlass: externe Repo-Analyse vom selben Tag

## Entscheidung

1. `07_Probatio_Veritatis_v1.0.md`, `07_Probatio_Veritatis_v2.0.md` und `SECJ_SPEC_v1.0.md` liegen jetzt in `canon/legacy/`, inhaltlich unverändert. In `canon/` steht je Modul nur noch die gültige Fassung.
2. Die Familien-Übersicht nennt für PV die gültige Datei `07_Probatio_Veritatis_v2.0_2.md`. Bisher nannte sie die Fassung v2.0, die Reste eines Schreibskripts enthält. Die Kanon-Referenz am Ende der gültigen PV-Datei ist ebenso berichtigt. Beides ist in den Kopien unter `pf/knowledge/` und `gem/knowledge_base/` nachgezogen.
3. PF:REAL 0.5.4: Der Wissens-Anker zeigt auf den neuen Pfad und kennzeichnet die alte SEC-J-Spec als abgelöst.
4. Ein GitHub-Workflow führt `scripts/check.ps1` bei jedem Pull Request und auf `main` unter PowerShell Core aus, ohne Vergleich mit den installierten Kopien (`-SkipDeployed`).

## Bewusste Abweichung vom Provolution-Repo

Dort liegen die drei Dateien weiter in `canon/de/`. Diese Entscheidung gilt nur für Probatio-Familia.

## Nicht geändert

Regeln, Formeln, Gewichte und Schwellen. Verweise in `gem/` auf `canon/de/` meinen das Provolution-Repo und bleiben.
