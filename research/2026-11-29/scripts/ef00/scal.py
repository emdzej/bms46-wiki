import sys,json,pickle,bisect,re; sys.path.insert(0,'.')
from common import *
from collections import Counter
af,ae,blocks=pickle.load(open('align.pkl','rb'))
fidx={a:i for i,a in enumerate(af)}; starts=[b.a for b in blocks]
def m(i):
    k=bisect.bisect_right(starts,i)-1
    b=blocks[k]
    return b.b+(i-b.a) if b.a<=i<b.a+b.size else None
res=json.load(open('/tmp/bms46-work/research2/ef00_maps.json'))
for k,s in res['identified_scalars_f000_to_ef00'].items():
    a=int(k,16); pat=struct.pack('>I',a); hits=Counter()
    for mm in re.finditer(re.escape(pat),F0[0x10000:0x37560]):
        p=mm.start()+0x10000
        if p in fidx:
            j=m(fidx[p])
            if j is not None: hits['%04x'%u32(EF,ae[j])]+=1
    s['code_aligned']=dict(hits)
    if hits:
        best=hits.most_common(1)[0][0]
        agree=best==s['ef00_address']
        if len(hits)==1 and agree: s['confidence']='high'; s['note']+='; confirmed by %d aligned abs.l code ref(s)'%hits[best]
        else:
            s['note']+='; aligned code refs %s'%dict(hits); s['ef00_address']=best; s['confidence']='high' if len(hits)==1 else 'medium'
            if not agree: s['note']+=' (code alignment overrides gap-offset estimate)'
    else: s['note']+='; no aligned abs.l code ref'
json.dump(res,open('/tmp/bms46-work/research2/ef00_maps.json','w'),indent=1)
print(Counter(s['confidence'] for s in res['identified_scalars_f000_to_ef00'].values()))
for k,s in res['identified_scalars_f000_to_ef00'].items():
    if s['confidence']!='high' or 'overrides' in s['note']: print(k,s)
