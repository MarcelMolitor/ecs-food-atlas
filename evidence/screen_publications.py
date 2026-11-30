"""Conservative PubMed publication-status flags; no absence-of-risk guarantee."""
import json, time, sys
from urllib.parse import urlencode
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from collections import Counter

def classify(article):
    types=[x.text or "" for x in article.findall(".//PublicationType")]
    relations=[{"type":x.get("RefType",""),"pmid":x.findtext("PMID")} for x in article.findall(".//CommentsCorrections")]
    refs={r["type"] for r in relations}
    flags=[]
    if "Retracted Publication" in types or "RetractionIn" in refs: flags.append("retraction")
    if "ExpressionOfConcernIn" in refs: flags.append("expression_of_concern")
    if refs & {"ErratumIn","CorrectedandRepublishedIn","UpdateIn"}: flags.append("correction_or_update")
    if "Retraction of Publication" in types or refs & {"RetractionOf","ErratumFor","ExpressionOfConcernFor"}: flags.append("notice_record")
    return {"status":"flagged" if flags else "no_flag_in_retrieved_record","flags":flags,"publication_types":types,"relations":relations}

def parse(xml):
    root=ET.fromstring(xml)
    return {p:classify(a) for a in root.findall("./PubmedArticle") if (p:=a.findtext("./MedlineCitation/PMID"))}

def fetch(ids):
    url="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"+urlencode({"db":"pubmed","id":",".join(ids),"retmode":"xml","tool":"molitor_research"})
    with urlopen(url,timeout=25) as r: return parse(r.read())

def screen(records, retrieve):
    ids=sorted({i[5:] for r in records if r.get("status")=="metadata_matched" for i in [r["id"],*r.get("aliases",[])] if i.startswith("pmid:") and i[5:].isdigit()})
    out={}
    for start in range(0,len(ids),40):
        batch=ids[start:start+40]
        try:
            result=retrieve(batch)
            for i in batch: out[i]=result.get(i,{"status":"unknown_missing_record"})
        except Exception as e:
            for i in batch: out[i]={"status":"unknown_request_failed","error":str(e)[:160]}
        time.sleep(.4)
    return out

if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8") as f: data=json.load(f)
    rows=screen(data["records"],fetch)
    print(json.dumps({"scope":"PubMed metadata screening only. No flag is not proof of validity. Non-PMID sources remain unscreened.","counts":dict(Counter(r["status"] for r in rows.values())),"records":rows},indent=2))
