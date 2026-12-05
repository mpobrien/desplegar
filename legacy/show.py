import json,sys
deck,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
J=json.load(open(f'jobs_{deck}.json'))
for k,j in enumerate(J[a:b],a):
    if j['kind']=='read':
        f=j['fields']; print(f"#{k} READ {j['id']}\nF: {f['name']['value']}\nB: {json.dumps(f['KTQDo6mx']['value'],ensure_ascii=False)}")
    else:
        print(f"#{k} CLOZE {j['id']}\nC: {json.dumps(j['content'],ensure_ascii=False)}")
