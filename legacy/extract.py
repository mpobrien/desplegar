import json,sys,re,glob,os
T='/Users/mikeo/.claude/projects/-Users-mikeo/3d784629-89ef-41db-9f6b-0b04523b8502.jsonl'
TR='/Users/mikeo/.claude/projects/-Users-mikeo/3d784629-89ef-41db-9f6b-0b04523b8502/tool-results/'
cards={}
def take(o):
    if isinstance(o,dict):
        if 'id' in o and 'content' in o and ('deck-id' in o):
            cards[o['id']]={**cards.get(o['id'],{}),**o}
        for v in o.values(): take(v)
    elif isinstance(o,list):
        for v in o: take(v)
def scan_text(s):
    s=s.strip()
    try: take(json.loads(s)); return
    except Exception: pass
    # try find json objects
    i=s.find('{')
    if i>=0:
        try: take(json.loads(s[i:]))
        except Exception: pass
for line in open(T):
    try: d=json.loads(line)
    except: continue
    m=d.get('message',{})
    c=m.get('content') if isinstance(m,dict) else None
    if isinstance(c,list):
        for b in c:
            if b.get('type')=='tool_result':
                cc=b.get('content')
                if isinstance(cc,str): scan_text(cc)
                elif isinstance(cc,list):
                    for x in cc:
                        if x.get('type')=='text': scan_text(x['text'])
    tr=d.get('toolUseResult')
    if tr: take(tr)
for f in glob.glob(TR+'mcp-mochi*'):
    txt=open(f).read()
    try:
        j=json.loads(txt)
        if isinstance(j,list):
            for x in j:
                if isinstance(x,dict) and x.get('type')=='text': scan_text(x['text'])
        else: take(j)
    except Exception: scan_text(txt)
json.dump(cards,open('cards_seen.json','w'),ensure_ascii=False)
from collections import Counter
print(len(cards))
print(Counter(c['deck-id'] for c in cards.values()).most_common())
