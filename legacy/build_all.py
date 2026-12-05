import json,re
from collections import defaultdict,Counter
A=json.load(open('all_cards.json'))
dn={d['id']:d['name'] for d in A['decks']}
done=set(open('done_ids.txt').read().split())
groups=defaultdict(lambda:{'t':None,'c':[]})
def norm(w): return re.sub(r'\s*\((?:n[mf]|adj|adv|v\w*|.*?)\)\s*$','',w or '').strip().lower()
skip=Counter()
for c in A['cards']:
    d=dn[c['deck-id']]
    if d.startswith('NASM') or d in('Notes','Nov 12') or c['id'] in done or 'piloto' in (c.get('tags') or []): continue
    f=c.get('fields') or {}; t=c.get('template-id')
    if t in('sxPZBYo9','GMXSLv6L') and 'mkC1QWQA' in f:
        w=f['mkC1QWQA']['value']; g=groups[(c['deck-id'],norm(w))]
        if g['t']: skip['dup-t']+=1; continue
        g['t']=dict(id=c['id'],word=w,mean=f.get('name',{}).get('value',''),es=f.get('z8lDM6FF',{}).get('value',''),en=f.get('Ge7JC3bp',{}).get('value',''),rev=c['reviewed'])
    elif t=='kuIZ8krm' and 'Bhn3gM4o' in f:
        w=f['Bhn3gM4o']['value']; groups[(c['deck-id'],norm(w))]['c'].append(dict(id=c['id'],kind='kuIZ',front=f.get('e5u7LFKy',{}).get('value',''),rev=c['reviewed']))
    elif 'en-es' in (c.get('tags') or []):
        m=re.search(r'^# (.+)$',c['content'],re.M); w=m.group(1) if m else ''
        groups[(c['deck-id'],norm(w))]['c'].append(dict(id=c['id'],kind='enes',front=c['content'].split('\n---\n')[0],rev=c['reviewed']))
    else: skip[(d,t)]+=1
rows=[]
for (deck,w),g in groups.items():
    rows.append(dict(deck=deck,deckname=dn[deck],key=w,t=g['t'],c=g['c']))
print(len(rows),skip)
print(Counter((r['deckname'] if not r['deckname'][0].isdigit() else 'Montecristo', bool(r['t']), len(r['c'])) for r in rows))
json.dump(rows,open('rows_all.json','w'),ensure_ascii=False)
