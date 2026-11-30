import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from kb_a import PARTS_A, CONTRACT_CASES
from kb_b import PARTS_B

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
VER, DATE = "1.2.0", "2026-11-30"

# Contract: upgrade the v0.1 file
c = json.load(open(os.path.join(OUT, "contract.json")))
for s in c["sections"]:
    s.setdefault("kind", "section"); s.setdefault("verified", None); s.setdefault("text", None)
ids = {s["id"] for s in c["sections"]}
c["sections"] += [x for x in CONTRACT_CASES if x["id"] not in ids]
c.update(version=VER, dataDate=DATE, icon="📝")
c["note"] = ("Singapore contract law is largely common law. Statutory provisions plus the leading SG cases. "
             "Glosses are plain-English revision summaries, not statutory text.")
c.pop("module", None); c = {"module": "contract", **c}

order = ["sglegal", "contract", "tort", "criminal", "crimproc", "evidence", "constitutional",
         "company", "property", "equity", "civproc", "family", "ip", "adr", "tech", "resources"]
mods = {m.id: m for m in PARTS_A + PARTS_B}
data = {"contract": c}
for mid, m in mods.items():
    data[mid] = m.dump(OUT, VER, DATE)
json.dump(c, open(os.path.join(OUT, "contract.json"), "w"), ensure_ascii=False, indent=1)

# Validate
allids, errs = {}, []
for mid, d in data.items():
    tids = {t["id"] for t in d["topics"]}
    for s in d["sections"]:
        if s["id"] in allids: errs.append(f"dup id {s['id']}")
        allids[s["id"]] = mid
        if s["topic"] not in tids: errs.append(f"bad topic {mid}/{s['id']}")
        if s.get("kind", "section") == "section" and s["act"] not in d["acts"]: errs.append(f"bad act {s['id']}")
for mid, d in data.items():
    for s in d["sections"]:
        for x in s.get("see", []):
            if x not in allids: errs.append(f"dangling see {s['id']} -> {x}")

index = {"version": VER, "dataDate": DATE,
         "modules": [{"id": m, "title": data[m]["title"], "icon": data[m]["icon"],
                      "count": len(data[m]["sections"]), "file": f"data/{m}.json"} for m in order]}
json.dump(index, open(os.path.join(OUT, "index.json"), "w"), ensure_ascii=False, indent=1)
print("modules", len(order), "cards", sum(len(data[m]["sections"]) for m in order))
for m in order: print(f"  {m:15} {len(data[m]['sections'])}")
print("ERRORS:", errs or "none")
