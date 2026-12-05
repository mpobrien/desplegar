#!/usr/bin/env python3
"""Builds import_jobs.json: one-time conversion.
  P words: rewrite the cloze card into the productive card (create a new card if there is no cloze)
  R words: archive the cloze card
  X words: archive the cloze and reading cards"""
import json, os, glob, csv, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, "triage.json")))
L = {int(r["n"]): r["label"] for r in csv.DictReader(open(os.path.join(HERE, "triage.tsv")), delimiter="\t")}
created = {j["id"][4:]: j for j in json.load(open(os.path.join(HERE, "jobs_batch3.json"))) if j["kind"] == "create"}

def cloze_ref(o):
    if o.get("cloze"): return {"id": o["cloze"]}
    j = created.get(o["read"])
    return {"cloze_deck": j["deck"], "cloze_key": j["content"].split("\n\n*(")[0].strip()} if j else {}

def card(cons, contrast, sit, frame, ans, en):
    back = f"{frame.replace('____', f'**{ans}**')}\n\n*{cons}*" + (f"\n\n{contrast}" if contrast else "")
    return f"{frame}\n\n*Situación:* {sit}\n---\n{back}\n---\n{en}"

P = {}
spec = importlib.util.spec_from_file_location("b1", os.path.join(HERE, "prod_batch_01.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n, (cons, contrast, ctx) in m.B.items(): P[n] = card(cons, contrast, *ctx[0])
for f in sorted(glob.glob(os.path.join(HERE, "prod_0*.txt"))):
    for line in open(f).read().splitlines():
        if line.strip():
            n, cons, contrast, sit, frame, ans, en = line.split("|")
            P[int(n)] = card(cons, contrast, sit, frame, ans, en)

jobs = []
for o in S:
    n, lab = o["n"], L[o["n"]]
    ref = cloze_ref(o)
    if lab == "P":
        if ref: jobs.append(dict(key=f"{n}-rewrite", op="rewrite", content=P[n], **ref))
        else:   jobs.append(dict(key=f"{n}-create", op="create", read=o["read"], content=P[n]))
    elif ref:
        jobs.append(dict(key=f"{n}-cloze", op="archive", **ref))
    if lab == "X" and o.get("read"):
        jobs.append(dict(key=f"{n}-read", op="archive", id=o["read"]))
# put one archive and one rewrite first, so a --limit test run checks archiving and shows a converted card
a = next(j for j in jobs if j["op"] == "archive"); r = next(j for j in jobs if j["op"] == "rewrite")
jobs = [a, r] + [j for j in jobs if j is not a and j is not r]
assert all(o["n"] in P for o in S if L[o["n"]] == "P")
json.dump(jobs, open(os.path.join(HERE, "import_jobs.json"), "w"), ensure_ascii=False, indent=0)
from collections import Counter
print(Counter(j["op"] for j in jobs))
