"""Deterministic, loss-aware export of the provisional evidence snapshot."""
import csv
import hashlib
import json
from pathlib import Path
from validate import validate

ROOT = Path(__file__).resolve().parents[1]
FACTORS = {"pM": ("nM", .001), "nM": ("nM", 1), "µM": ("nM", 1000), "mM": ("nM", 1e6), "M": ("nM", 1e9), "s": ("h", 1/3600), "min": ("h", 1/60), "h": ("h", 1)}
def normalize(row):
    result = dict(row)
    u = row["unit"]
    result["normalized_value"] = None
    result["normalized_unit"] = None
    result["normalized_uncertainty"] = None
    if row["value"] is not None:
        unit, factor = FACTORS[u]
        result["normalized_value"] = row["value"] * factor
        result["normalized_unit"] = unit
        if row["uncertainty"] is not None:
            result["normalized_uncertainty"] = {"value": row["uncertainty"]["value"] * factor, "type": row["uncertainty"]["type"]}
    return result

def export(data, raw, dest):
    dest.mkdir(parents=True, exist_ok=True)
    rows = [normalize(r) for r in data["records"]]
    result = dict(data, records=rows, normalization="Unit conversion only; different metrics and experimental contexts are not interchangeable.")
    (dest/"evidence.normalized.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    fields = list(rows[0]) if rows else []
    with (dest/"evidence.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v,ensure_ascii=False) if isinstance(v,dict) or v is None else v for k,v in row.items()})
    files = ["evidence.normalized.json","evidence.csv"]
    manifest = {"source":"evidence/evidence.v0.3.json","source_sha256":hashlib.sha256(raw).hexdigest(),"version":data["version"],"status":data["status"],"records":len(rows),"conflicts":len(data["conflicts"]),"files":{name:hashlib.sha256((dest/name).read_bytes()).hexdigest() for name in files}}
    (dest/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n", encoding="utf-8")
    return manifest

if __name__ == "__main__":
    raw = (ROOT/"evidence/evidence.v0.3.json").read_bytes()
    data = json.loads(raw)
    schema = json.loads((ROOT/"evidence/evidence.schema.json").read_text(encoding="utf-8"))
    errors = validate(data,schema,ROOT)
    if errors:
        raise SystemExit("\n".join(errors))
    print(json.dumps(export(data,raw,ROOT/"evidence-export"),indent=2))
