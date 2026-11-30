"""Resolve exact identifiers via Europe PMC; metadata is not claim validation."""
import json, time, argparse
from urllib.parse import urlencode
from urllib.request import urlopen, Request
from inventory_sources import inventory, ROOT

API="https://www.ebi.ac.uk/europepmc/webservices/rest/search"
def aliases(row):
    result=set()
    for field in ("pmid","pmcid","doi"):
        if row.get(field):
            value=str(row[field]).strip()
            result.add(field+":"+(value.upper() if field=="pmcid" else value.lower()))
    if row.get("source")=="MED" and row.get("id"):
        result.add("pmid:"+str(row["id"]))
    return result

def resolve(records, fetch, batch_size=20):
    output=[]
    for start in range(0,len(records),batch_size):
        batch=records[start:start+batch_size]
        terms=[]
        for r in batch:
            kind,value=r["id"].split(":",1)
            terms.append(f'(EXT_ID:{value} AND SRC:MED)' if kind=="pmid" else f'{kind.upper()}:"{value}"')
        try:
            candidates=fetch(" OR ".join(terms))
            for r in batch:
                matches=[x for x in candidates if r["id"] in aliases(x)]
                # Never choose arbitrarily between distinct database records.
                unique={(x.get("source"),x.get("id")):x for x in matches}
                if len(unique)==1:
                    x=next(iter(unique.values()))
                    output.append({**r,"status":"metadata_matched","aliases":sorted(aliases(x)),"title":x.get("title"),"authors":x.get("authorString"),"year":x.get("pubYear"),"journal":x.get("journalTitle"),"source":x.get("source"),"external_id":x.get("id")})
                else:
                    output.append({**r,"status":"ambiguous" if unique else "not_found","candidate_count":len(unique)})
        except Exception as e:
            output.extend({**r,"status":"request_failed","error":str(e)[:200]} for r in batch)
    return output

def fetch(query):
    cursor="*"; result=[]
    for _ in range(10):
        params=urlencode(dict(query=query,format="json",resultType="lite",pageSize=100,cursorMark=cursor))
        for attempt in range(3):
            try:
                with urlopen(Request(API+"?"+params,headers={"User-Agent":"MOLITOR-Research bibliographic inventory"}),timeout=15) as response:
                    data=json.load(response)
                break
            except Exception:
                if attempt==2: raise
                time.sleep(2**attempt)
        result.extend(data["resultList"]["result"])
        nxt=data.get("nextCursorMark")
        if len(result)>=data["hitCount"] or not nxt or nxt==cursor:
            if len(result)<data["hitCount"]: raise RuntimeError("Incomplete search response")
            time.sleep(.5)
            return result
        cursor=nxt
    raise RuntimeError("Pagination limit reached")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--limit",type=int,default=None)
    args=parser.parse_args()
    records=inventory(ROOT)["records"][:args.limit]
    resolved=resolve(records,fetch)
    retry=[r for r in records if any(x["id"]==r["id"] and x["status"] in {"request_failed","not_found"} for x in resolved)]
    if retry:
        updates={r["id"]:r for r in resolve(retry,fetch,batch_size=1)}
        resolved=[updates.get(r["id"],r) for r in resolved]
    from collections import Counter
    print(json.dumps({"scope":"Metadata matching only; claim, retraction and full-text checks pending. Not a count of unique studies.","api":API,"counts":dict(Counter(r["status"] for r in resolved)),"records":resolved},ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
