"""Prueft die Pflichtfelder der PR-Vorlage. Text kommt aus der Umgebungsvariable PR_BODY."""
import os
import re
import sys
from pathlib import Path

VORLAGE = Path(__file__).resolve().parent.parent / ".github" / "pull_request_template.md"


def leere_felder(text):
    felder = re.findall(r"(?m)^## (.+?)\s*$", VORLAGE.read_text(encoding="utf-8"))
    text = re.sub(r"<!--.*?-->", "", text.replace("\r", ""), flags=re.S)
    inhalt = dict(re.findall(r"(?ms)^## (.+?)[ \t]*$(.*?)(?=^## |\Z)", text))
    return [f for f in felder if len(re.sub(r"\W", "", inhalt.get(f, ""))) < 10]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    fehlt = leere_felder(os.environ.get("PR_BODY", ""))
    for f in fehlt:
        print("FAIL: Pflichtfeld fehlt oder ist leer:", f)
    print("pr body failed" if fehlt else "pr body ok")
    sys.exit(1 if fehlt else 0)
