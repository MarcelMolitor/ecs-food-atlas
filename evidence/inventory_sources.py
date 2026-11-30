from pathlib import Path
import json,re
from collections import defaultdict,Counter
ROOT=Path(__file__).resolve().parents[1]
def inventory(root):
    sources=defaultdict(set)
    notes=sorted(root.glob("AUDIT-*.md"))
    for p in notes:
        s=p.read_text(encoding="utf-8")
        ids={"pmid:"+x for x in re.findall(r"(?:pubmed\.ncbi\.nlm\.nih\.gov/|PMID\s*[: ]\s*)(\d{5,9})\b",s,re.I)}
        ids.update("pmcid:"+x.upper() for x in re.findall(r"\bPMC\d+\b",s,re.I))
        ids.update("doi:"+x.rstrip(".:").lower() for x in re.findall(r'\b10\.\d{4,9}/[^\s<>"\])};,]+',s,re.I))
        for i in ids: sources[i].add(p.name)
    records=[{"id":i,"notes":sorted(v),"status":"unverified_identifier"} for i,v in sorted(sources.items())]
    return {"scope":"Exact identifier extraction; cross-identifier aliases not merged; not verified publications.","notes":len(notes),"identifiers":len(records),"repeated":sum(len(r["notes"])>1 for r in records),"by_type":dict(Counter(r["id"].split(":")[0] for r in records)),"records":records}
if __name__=="__main__":
    print(json.dumps(inventory(ROOT),indent=2,ensure_ascii=False))
