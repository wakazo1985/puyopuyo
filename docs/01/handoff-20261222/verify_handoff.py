#!/usr/bin/env python3
"""Offline 01-F reference integrity check; run from repository root. No product tests."""
import json, subprocess
from pathlib import Path
P=Path("docs/01")
D=P/"handoff-20261222"
def read(p): return json.loads(Path(p).read_text(encoding="utf-8"))
t=read(P/"HANDOFF_TRACE_CURRENT_20261222.json")
a=read(D/"ASSET_RIGHTS_WORK_INDEX.json")
i=read(D/"INDEPENDENT_COMPLETENESS_AUDIT.json")
old=read(P/"HANDOFF_TRACE_CURRENT_20261216.json")
e=read(P/"qa-20261222/case-extension.json")
c=read(P/"assets/CURRENT_ASSET_CATALOG_20261218.json")
d=read(P/"design-20261218/state-flow.json")
b=read(P/"FEATURE_CODE_APPLICATION_TRACE_20261218.json")
checks={}
def check(name,ok):
    checks[name]=bool(ok)
def sha(path):
    p=subprocess.run(["git","hash-object",path],capture_output=True,text=True)
    return p.stdout.strip() if p.returncode==0 else None
def matches(ref): return sha(ref["path"])==ref["sha"]
rows={x["id"]:x for x in t["rows"]}
assets={x["id"]:x for x in a["assets"]}
cases={x["id"]:x for x in t["caseIndex"]}
check("93 unique requirement ids identical to E",len(rows)==93 and set(rows)=={x["id"] for x in e["requirements"]})
check("61 legacy ids retained",len(old["rows"])==61 and all(rows[x["id"]]["legacy"]==x for x in old["rows"]))
check("89 retained 4 excluded",sum(not x["excluded"] for x in rows.values())==89 and sum(x["excluded"] for x in rows.values())==4)
check("86 tests 54 old 32 new",len(cases)==86 and set(cases)==set(e["legacyIds"])|{x["id"] for x in e["plans"]})
check("every test/state/asset/work id resolves",all(set(x["testIds"])<=cases.keys() and set(x["states"])<=d["states"].keys() and set(x["assetIds"])<=assets.keys() and set(x["work"])<=set(t["workIds"]) for x in rows.values()))
check("each retained requirement has implementation owner and case",all(x["work"] and x["testIds"] and x["owner"] and x["control"] and x["storage"] for x in rows.values() if not x["excluded"]))
check("no excluded feature implementation",all(not(x["work"] or x["assetIds"] or x["states"] or x["packets"]) for x in rows.values() if x["excluded"]))
check("all referenced code/test files",all(matches(y) for x in rows.values() for y in x["existingCode"]+x["existingTests"]))
check("113 fixed source entries and rights",sum(len(p["sources"]) for p in t["packets"].values())==113 and all(matches(y) and y["license"] and y["licenseFiles"] and all(matches(z) for z in y["licenseFiles"]) for p in t["packets"].values() for y in p["sources"]))
check("79 legacy source references",sum(len(x["files"]) for x in t["oldTech"])==79 and all(matches(y) for x in t["oldTech"] for y in x["files"]))
check("104 new asset original files",len(a["sourceOriginals"])==104 and all(matches(x) for x in a["sourceOriginals"]))
check("491 material/spec IDs assigned",len(assets)==491 and all(x["work"] and x["rights"] and set(x["tests"])<=cases.keys() for x in assets.values()) and set(assets)<=set(y for x in rows.values() for y in x["assetIds"]))
check("92 replacement IDs",len(set(a["replacementIds"]))==92 and set(a["replacementIds"])<=assets.keys())
check("30 screen families 193 states 720 edges",len(c["screens"])==30 and {x["id"] for x in c["screens"]}==set(d["stateFamily"].values()) and len(d["states"])==193 and sum(len(v) for v in d["states"].values())==720)
check("independent candidates resolve",i["counts"]["unmatched"]==0 and all(set(x["requirements"])<=rows.keys() and set(x["testGroups"])<=cases.keys() for x in i["candidates"]))
check("no inference of product pass",t["counts"]["productPass"]==0)
print(json.dumps({"checks":checks,"pass":sum(checks.values()),"total":len(checks),"product_tests":0},ensure_ascii=False,indent=2))
raise SystemExit(0 if all(checks.values()) else 1)
