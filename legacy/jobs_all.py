import json,re,glob,sys,unicodedata
R=json.load(open('rows_norm.json'))
lo,hi,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
gen={}
for f in sorted(glob.glob('gen_all_*.tsv')):
    for l in open(f):
        p=l.rstrip('\n').split('\t'); gen[int(p[0])]=p[1:]
def nz(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
EN=re.compile(r"\b(the|is|was|you|to|of|and|it|my|she|they|we|an|for|with|his|her|that|this|are|be)\b")
def english(s): return len(EN.findall(s or ''))>=2
def autobold(sent,head):
    if '**' in sent: return sent
    h=[w for w in re.findall(r'\w+',head) if w.lower() not in('el','la','los','las','un','una','de','a','en','se','con','alguien','algo')]
    best=None;bl=0;need=4
    for hw in h:
        hz=nz(hw)
        for m in re.finditer(r'\w+',sent):
            tz=nz(m.group()); k=0
            while k<min(len(tz),len(hz)) and tz[k]==hz[k]: k+=1
            if k>bl: bl,best,need=k,m,min(4,len(hz)) if len(hz)<6 else 3
    if best and bl>=need: return sent[:best.start()]+'**'+best.group()+'**'+sent[best.end():]
    return sent
def clean_head(w):
    w=w.replace('**','').strip(' ,')
    w=re.sub(r'\s*\((?:[a-z ]+|v ?prnl|vintr|vtr|nm|nf|adj|adv|nmf|nm pl|nf pl|nfpl|loc \w+|[^)]*\+[^)]*|nm, nf|adj mf)\)\s*$','',w)
    return w.split('\n')[0].strip()
jobs=[];miss=0
for i in range(lo,hi):
    r=R[i]; t=r['t']; g=gen[i]
    pos,df,syn,cl,hint=g[:5]
    head=g[5] if len(g)>5 else clean_head(t['word'])
    if len(g)>5: front=g[6]
    else:
        es=t['es'] if not english(t['es']) else ''
        front=autobold(es,head) if es else ''
    if not front:
        # build front from cloze sentence variant is not allowed (would duplicate); fall back to definition-style prompt
        front=f"**{head}**"; miss+=1
    cands=[(r['c'][0]['front'] if r['c'] else ''),t.get('en',''),t.get('es','')]
    eng=next((c for c in cands if c and english(c)),'')
    if eng and '**' not in eng and t.get('mean'):
        m=re.sub(r'\s+',' ',t['mean']).split(';')[0][:80]
        eng+=f"\n\n*({m})*"
    side2=f"**{head}** *({pos})*\n\n{df}"+(f"\n\n*Sin.:* {syn}" if syn and syn!='—' else '')
    ans=re.search(r'\{\{(.+?)\}\}',cl).group(1)
    if len(ans.split())>1 and 'palabras' not in hint: hint+=f' — {len(ans.split())} palabras'
    jobs.append(dict(id=t['id'],kind='read',template='0sqYvn7H',fields={"name":{"id":"name","value":front},"KTQDo6mx":{"id":"KTQDo6mx","value":side2+("\n\n---\n\n"+eng if eng else '')}}))
    cc=f"{cl}\n\n*({hint})*"
    if r['c']: jobs.append(dict(id=r['c'][0]['id'],kind='cloze',content=cc))
    else: jobs.append(dict(id='new-'+t['id'],kind='create',deck=r['deck'],content=cc))
json.dump(jobs,open(out,'w'),ensure_ascii=False)
print(len(jobs),'missing front:',miss)
