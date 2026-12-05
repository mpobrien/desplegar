#!/usr/bin/env python3
"""Builds new_jobs.json: new productive cards for C1 words (deck 'C1 vocabulario') and connectors (deck 'Conectores')."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def card(cons, contrast, sit, frame, ans, en):
    back = f"{frame.replace('____', f'**{ans}**')}\n\n*{cons}*" + (f"\n\n{contrast}" if contrast else "")
    return f"{frame}\n\n*Situación:* {sit}\n---\n{back}\n---\n{en}"
SRC = [("c1_01.txt", "C1 vocabulario"), ("c1_02.txt", "C1 vocabulario"), ("c1_03.txt", "C1 vocabulario"), ("conn_01.txt", "Conectores")]
jobs = []
for f, deck in SRC:
    for line in open(os.path.join(HERE, f)).read().strip().split("\n"):
        w, cons, contrast, sit, frame, ans, en = line.split("|")
        jobs.append(dict(key=f"new-{w.replace(' ', '_')}", op="new", deck_name=deck, content=card(cons, contrast, sit, frame, ans, en)))
json.dump(jobs, open(os.path.join(HERE, "new_jobs.json"), "w"), ensure_ascii=False, indent=1)
print(len(jobs), "jobs")
