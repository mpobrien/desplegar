import json,re,sys
deck=sys.argv[1]
rows=json.load(open(f'rows_{deck}.json'))
import glob
gen={}
for f in sorted(glob.glob(f'gen_{deck}_*.tsv')):
    for l in open(f):
        p=l.rstrip('\n').split('\t'); gen[int(p[0])]=p[1:]
jobs=[]
for i,r in enumerate(rows):
    pos,df,syn,cl,hint=gen[i]
    hw=r['word']
    ans=re.search(r'\{\{(.+?)\}\}',cl).group(1)
    n=len(ans.split())
    if n>1 and 'palabras' not in hint: hint+=f' — {n} palabras'
    e=r['e'][0]
    if r['t']:
        t=r['t']
        side2=f"**{hw}** *({pos})*\n\n{df}\n\n*Sin.:* {syn}"
        side3=e['front']
        jobs.append(dict(id=t['id'],kind='read',fields={"name":{"id":"name","value":t['es']},"KTQDo6mx":{"id":"KTQDo6mx","value":side2+"\n\n---\n\n"+side3}}))
    jobs.append(dict(id=e['id'],kind='cloze',content=f"{cl}\n\n*({hint})*"))
json.dump(jobs,open(f'jobs_{deck}.json','w'),ensure_ascii=False)
print(len(jobs))
