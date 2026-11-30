from pathlib import Path
import json
import re
import sys
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
def validate(data, schema, root):
    errors = [e.message for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data)]
    if errors:
        return errors
    ids = set()
    conflicts = {}
    for c in data["conflicts"]:
        if c["id"] in conflicts:
            errors.append("Duplicate conflict: " + c["id"])
        conflicts[c["id"]] = c["records"]
    for r in data["records"]:
        i = r["id"]
        if i in ids:
            errors.append("Duplicate ID: " + i)
        ids.add(i)
        if not (r["pmid"] or r["doi"]):
            errors.append("Missing source: " + i)
        if r["doi"] and not re.fullmatch(r"10\.\d{4,9}/\S+", r["doi"]):
            errors.append("Invalid DOI format: " + i)
        if (r["value"] is None) != (r["unit"] is None) or (r["metric"] is None) != (r["value"] is None):
            errors.append("Metric/value/unit mismatch: " + i)
        if r["metric"] and r["unit"] not in ({"h", "min", "s"} if r["metric"] in {"Tmax", "half_life"} else {"nM", "µM", "mM", "pM", "M"}):
            errors.append("Unexpected unit: " + i)
        if r["value"] is not None and r["value"] < 0:
            errors.append("Negative value: " + i)
        if r["uncertainty"] is not None and (r["value"] is None or r["uncertainty"]["value"] < 0):
            errors.append("Invalid uncertainty: " + i)
        p = (root / r["provenance"]).resolve()
        if not p.is_relative_to(root.resolve()) or not p.is_file():
            errors.append("Missing provenance file: " + i)
        if r["conflict_id"] and i not in conflicts.get(r["conflict_id"], []):
            errors.append("Invalid conflict link: " + i)
    for c in data["conflicts"]:
        for i in c["records"]:
            if not any(r["id"] == i and r["conflict_id"] == c["id"] for r in data["records"]):
                errors.append("Invalid reverse conflict link: " + i)
    return errors

if __name__ == "__main__":
    schema = json.loads((ROOT / "evidence/evidence.schema.json").read_text(encoding="utf-8"))
    data = json.loads((ROOT / "evidence/evidence.v0.2.json").read_text(encoding="utf-8"))
    errors = validate(data, schema, ROOT)
    print("\n".join(errors) if errors else f"OK: {len(data['records'])} records")
    sys.exit(bool(errors))
