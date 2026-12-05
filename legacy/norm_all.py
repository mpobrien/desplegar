import json,re,sys
sys.path.insert(0,'.')
from clean import clean
R=json.load(open('rows_all.json'))
out=[]
for r in R:
    t=r['t']
    if not t: continue
    if r['deckname']=='spanish':
        m=clean(t['mean']); e=clean(t['word'])
        wm=re.search(r'\*\*(.+?)⇒?\*\*\s*_?(\w*)_?',m)
        w=(wm.group(1).replace('⇒','').strip() if wm else m.split('\n')[0])
        es=[l for l in m.split('\n') if l.strip() and '**' not in l and not re.fullmatch(r'_\w+_|\(.*\)',l.strip())]
        es=es[-1].strip() if es else ''
        el=[l.strip() for l in e.split('\n') if l.strip() and l.strip()!='en']
        en=el[-1].lstrip('ⓘ ').strip() if el else ''
        gloss=', '.join(re.sub(r'⇒|_\w+_','',l).strip(' ,') for l in el[:-1] if not l.startswith('('))
        nt=dict(id=t['id'],word=w,mean=gloss,es=es,en=en,messy=True)
    else:
        nt=dict(id=t['id'],word=t['word'],mean=t['mean'],es=t['es'],en=t['en'])
    mont=r['deckname'][0].isdigit()
    out.append(dict(deck=r['deck'],deckname=r['deckname'],mont=mont,t=nt,c=r['c']))
# order: non-montecristo first
out.sort(key=lambda x:(x['mont'],x['deckname'],x['t']['word'].lower()))
json.dump(out,open('rows_norm.json','w'),ensure_ascii=False)
print(len(out),sum(not x['mont'] for x in out))
