import json, os

def _split(s):
    return [x.strip() for x in s.split(",") if x.strip()] if s else []

def S(id, act, sec, prov, topic, heading, gloss, see="", kw="", url=None):
    d = {"id": id, "kind": "section", "act": act, "sec": sec, "prov": prov, "topic": topic,
         "heading": heading, "gloss": gloss, "see": _split(see), "kw": _split(kw),
         "text": None, "verified": None}
    if url: d["url"] = url
    return d

def C(id, topic, heading, gloss, ref="", url="", see="", kw=""):
    d = {"id": id, "kind": "concept", "topic": topic, "heading": heading, "gloss": gloss,
         "ref": ref or None, "see": _split(see), "kw": _split(kw)}
    if url: d["url"] = url
    return d

def R(id, topic, name, what, url, contact="", kw=""):
    return {"id": id, "kind": "resource", "topic": topic, "heading": name, "gloss": what,
            "url": url, "contact": contact or None, "see": [], "kw": _split(kw)}

class module:
    def __init__(self, id, title, icon, note, acts, topics):
        self.id, self.title, self.icon, self.note = id, title, icon, note
        self.acts = {k: {"name": v[0], "short": v[1]} for k, v in acts.items()}
        self.topics = [{"id": t[0], "name": t[1], "blurb": t[2]} for t in topics]
        self.sections = []
    def add(self, *items):
        self.sections.extend(items); return self
    def dump(self, outdir, version, date):
        d = {"module": self.id, "title": self.title, "icon": self.icon, "version": version,
             "dataDate": date, "note": self.note, "acts": self.acts, "topics": self.topics,
             "sections": self.sections}
        with open(os.path.join(outdir, f"{self.id}.json"), "w") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        return d
