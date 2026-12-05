import json,re,sys
deck=sys.argv[1]
cards=json.load(open('cards_seen.json'))
D=[c for c in cards.values() if c['deck-id']==deck and 'piloto' not in c.get('tags',[])]
tmpl={};enes={};other=[]
for c in D:
    f=c.get('fields',{})
    if 'mkC1QWQA' in f:
        tmpl[c['id']]=dict(id=c['id'],word=f['mkC1QWQA']['value'],mean=f.get('name',{}).get('value',''),es=f.get('z8lDM6FF',{}).get('value',''),en=f.get('Ge7JC3bp',{}).get('value',''))
    elif 'en-es' in c.get('tags',[]):
        m=re.search(r'^# (.+)$',c['content'],re.M)
        enes[c['id']]=dict(id=c['id'],word=m.group(1).strip() if m else None,front=c['content'].split('\n---\n')[0])
    else: other.append(c)
byw={}
for t in tmpl.values(): byw.setdefault(t['word'],{})['t']=t
for e in enes.values(): byw.setdefault(e['word'],{}).setdefault('e',[]).append(e)
rows=[]
for w,v in byw.items():
    rows.append(dict(word=w,t=v.get('t'),e=v.get('e',[])))
print(len(tmpl),len(enes),len(other),len(rows))
print('no tmpl',[r['word'] for r in rows if not r['t']][:20])
print('no enes',[r['word'] for r in rows if not r['e']][:20])
print('multi enes',[r['word'] for r in rows if len(r['e'])>1][:20])
print('other',[(c['id'],c['content'][:60]) for c in other][:10])
json.dump(rows,open(f'rows_{deck}.json','w'),ensure_ascii=False,indent=0)
