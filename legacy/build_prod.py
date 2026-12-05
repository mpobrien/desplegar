#!/usr/bin/env python3
"""Builds/updates prod.json from triage.json + prod_gen_*.tsv (+ pilot.json).
Keeps release state (card_id, variant, rotated_at) of items already in prod.json. Safe to re-run after each new batch."""
import json, os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda f: json.load(open(os.path.join(HERE, f)))
S = J("triage.json")
rows = J("rows_norm.json")

# cloze text for cloze cards that were created by the script (id unknown) -> match by content later
gen = {}
for f in sorted(glob.glob(os.path.join(HERE, "gen_all_*.tsv"))):
    for l in open(f):
        p = l.rstrip("\n").split("\t"); gen[int(p[0])] = p[1:]
def cloze_text(o):
    if o.get("cloze") or "row" not in o: return None
    g = gen.get(o["row"]); return g[3] if g else None

pgen = {}
for f in sorted(glob.glob(os.path.join(HERE, "prod_gen_*.tsv"))):
    for l in open(f):
        if not l.strip(): continue
        p = l.rstrip("\n").split("\t")
        pgen[int(p[0])] = dict(construction=p[1], contrast=p[2], contexts=[c.split("|") for c in p[3:]])

def content(g, i):
    sit, frame, ans, en = g["contexts"][i]
    full = frame.replace("____", f"**{ans}**")
    contrast = f"\n\n{g['contrast']}" if g["contrast"] not in ("", "-") else ""
    return f"*Situación:* {sit}\n\n{frame}\n---\n{full}\n\n*{g['construction']}*{contrast}\n---\n{en}"

old = {str(it["key"]): it for it in J("prod.json")["items"]} if os.path.exists(os.path.join(HERE, "prod.json")) else {}
prev = J("prod.json") if old else {}
items = []
# pilot items: already released
for it in J("pilot.json")["items"]:
    it = dict(it); it["key"] = "pilot:" + it["key"]; it["released"] = "2026-12-02"
    o = old.get(it["key"]);
    if o: it.update({k: o[k] for k in ("variant", "rotated_at", "level") if k in o})
    items.append(it)
for o in S:
    if o["label"] != "P": continue
    key = str(o["n"]); g = pgen.get(o["n"])
    it = dict(key=key, lemma=o["lemma"], word=o["word"], kind="productive", read_id=o["read"],
              cloze_id=o.get("cloze"), cloze_text=cloze_text(o), level="m1",
              variants=[content(g, i) for i in range(len(g["contexts"]))] if g else [],
              card_id=None, released=None, variant=0, rotated_at=None)
    if key in old:
        for k in ("card_id", "released", "variant", "rotated_at", "level"): it[k] = old[key].get(k, it[k])
    items.append(it)
out = {"min_days": 21, "deck_id": prev.get("deck_id"), "items": items}
json.dump(out, open(os.path.join(HERE, "prod.json"), "w"), ensure_ascii=False, indent=1)
ready = sum(1 for i in items if i["variants"] and not i.get("released"))
print(f"{len(items)} items; {sum(1 for i in items if i.get('released'))} released; {ready} written and ready to release; "
      f"{sum(1 for i in items if not i['variants'])} still need writing")

# restructure plan: archive cloze cards of R and X words, and reading cards of X words
plan = {"ids": [], "texts": []}
for o in S:
    if o["label"] in ("R", "X"):
        if o.get("cloze"): plan["ids"].append(o["cloze"])
        elif cloze_text(o): plan["texts"].append(cloze_text(o))
    if o["label"] == "X" and o.get("read"): plan["ids"].append(o["read"])
json.dump(plan, open(os.path.join(HERE, "restructure_plan.json"), "w"), ensure_ascii=False)
print(f"restructure plan: {len(plan['ids'])} cards by id + {len(plan['texts'])} matched by text")
