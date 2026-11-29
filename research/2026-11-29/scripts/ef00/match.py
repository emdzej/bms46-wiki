import sys,json,pickle,bisect; sys.path.insert(0,'.')
from common import *
af,ae,blocks=pickle.load(open('align.pkl','rb'))
fidx={a:i for i,a in enumerate(af)}
starts=[b.a for b in blocks]
def map_tok(i):
    k=bisect.bisect_right(starts,i)-1
    if k<0: return None
    b=blocks[k]
    if b.a<=i<b.a+b.size: return b.b+(i-b.a), b.size, i-b.a
    return None
r=json.load(open('/tmp/bms46-work/maprefs.json'))['ptrrefs']
res={}
for m,sites in r.items():
    for s in sites:
        s=int(s,16)
        i=fidx.get(s)
        if i is None: print('no tok',m,hex(s)); continue
        mt=map_tok(i)
        if mt is None: res.setdefault(m,[]).append((hex(s),None)); continue
        j,size,pos=mt
        es=ae[j]
        t=u32(EF,es)
        res.setdefault(m,[]).append((hex(s),hex(es),'%05x'%t,size,pos,EF[es-2:es].hex()))
json.dump(res,open('sitematch.json','w'),indent=0)
n=sum(1 for v in res.values() if any(x[1] for x in v))
print(len(res),n)
for m,v in list(res.items()):
    if not all(x[1] for x in v): print(m,v)
