import json,collections,sys
from kat import KAT
W=dict(ki=.30,nach=.22,konk=.15,wirt=.10,demo=.10,ein=.13)
jobs=[];seen={}
for l in open('jobs.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'): continue
    p=l.split('|'); assert len(p)==5,l
    n,k,w,v,a=p; v=list(map(int,v.split())); assert len(v)==6 and k in KAT,l
    key=n.lower()
    if key in seen: print('DUP',n)
    seen[key]=1
    s=round(sum(x*y for x,y in zip(v,W.values())))
    jobs.append(dict(n=n,k=k,w=w,v=v,a=[x.strip() for x in a.split(',') if x.strip()],s=s))
al=collections.Counter(x.lower() for j in jobs for x in j['a'])
for x,c in al.items():
    if c>1: print('ALIASDUP',x,[j['n'] for j in jobs if x in [y.lower() for y in j['a']]])
amp=lambda s:'gruen' if s>=67 else 'orange' if s>=40 else 'rot'
c=collections.Counter(amp(j['s']) for j in jobs); print(len(jobs),c)
if '-v' in sys.argv:
    for j in sorted(jobs,key=lambda j:-j['s']): print(j['s'],amp(j['s']),j['n'])
json.dump(jobs,open('jobs.json','w'),ensure_ascii=False)
