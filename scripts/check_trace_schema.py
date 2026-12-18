"""Prueft pf/schema: Schema gueltig, Beispiele wie erwartet, Verdikte wie in den Moduldateien.

Aufruf: python scripts/check_trace_schema.py [trace.json ...]
Mit Dateien als Argument werden nur diese gegen das Schema geprueft. Braucht: pip install jsonschema
"""
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

PF = Path(__file__).resolve().parent.parent / "pf"
MODULE_FILES = {"PS-U:STANDARD": "psu-standard", "PS-U:JUSTICE": "psu-justice"}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def first_error(validator, data):
    error = next(iter(validator.iter_errors(data)), None)
    return None if error is None else f"{error.json_path}: {error.message[:200]}"


def table_verdicts(module):
    """Fett gesetzte Verdikte aus den Tabellen (Spalte Verdict, Verdikt, Profil oder Befund)."""
    text = (PF / "modules" / f"{MODULE_FILES.get(module, module.lower())}.md").read_text(encoding="utf-8")
    found, column = set(), None
    for line in text.splitlines():
        if not line.startswith("|"):
            column = None
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if column is None:
            column = next((i for i, c in enumerate(cells) if c in ("Verdict", "Verdikt", "Profil", "Befund")), -1)
        elif column >= 0 and len(cells) > column:
            match = re.fullmatch(r"\*\*(.+?)\*\*", cells[column])
            if match:
                found.add(match.group(1))
    return found - {"NICHT PR\u00dcFBAR"}


def main(files):
    sys.stdout.reconfigure(encoding="utf-8")
    schema = load(PF / "schema" / "pf-trace.schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    bad = []
    if files:
        for name in files:
            error = first_error(validator, load(name))
            if error:
                bad.append(f"{name}: {error}")
    else:
        examples = sorted((PF / "schema" / "examples").glob("*.json"))
        if not examples:
            bad.append("keine Beispiele gefunden")
        for path in examples:
            error = first_error(validator, load(path))
            if path.name.startswith("valid_") and error:
                bad.append(f"{path.name}: {error}")
            if path.name.startswith("invalid_") and not error:
                bad.append(f"{path.name}: sollte durchfallen")
        rules = {}
        for rule in schema["$defs"]["glied"]["allOf"]:
            module = rule["if"]["properties"].get("modul", {}).get("const")
            enum = rule["then"].get("properties", {}).get("verdikt", {}).get("enum")
            if module and enum:
                rules[module] = set(enum) - {None, "NICHT PR\u00dcFBAR"}
        for module in schema["$defs"]["glied"]["properties"]["modul"]["enum"]:
            if rules.get(module) != table_verdicts(module):
                bad.append(f"{module}: Schema {rules.get(module)} gegen Modul {table_verdicts(module)}")
    for line in bad:
        print("FAIL:", line)
    print("trace schema failed" if bad else "trace schema ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
