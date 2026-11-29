import sys,json,pickle,difflib; sys.path.insert(0,'.')
from common import *
from collections import Counter,defaultdict
rows=json.load(open('rows.json'))
vm={}
for a,r in rows.items():
    if not r: continue
    for k in ('in_x','in_z','out'):
        if k in r['fm']: vm[r['fm'][k]]=r['em'][k]
af,ae,blocks=pickle.load(open('align.pkl','rb'))
# reconstruct opcodes from blocks
pairs=Counter()
prev_a=prev_b=0
for b in blocks:
    ga=af[prev_a:b.a]; gb=ae[prev_b:b.b]
    if len(ga)==len(gb) and 0<len(ga)<=6:
        for x,y in zip(ga,gb):
            fw=u16(F0,x); ew=u16(EF,y)
            if fw!=ew and 0x8000<=fw<=0x9fff and 0x8000<=ew<=0x9fff: pairs[(0xff0000|fw,0xff0000|ew)]+=1
    prev_a=b.a+b.size; prev_b=b.b+b.size
agree=dis=0; codemap=defaultdict(Counter)
for (f,e),c in pairs.items(): codemap[f][e]+=c
for f,c in codemap.items():
    e=c.most_common(1)[0][0]
    if f in vm:
        if vm[f]==e: agree+=1
        else: dis+=1; print('disagree',hex(f),hex(vm[f]),hex(e),c)
print('code-derived var pairs',len(codemap),'overlap with struct map agree',agree,'disagree',dis)
json.dump({'%06x'%f:'%06x'%c.most_common(1)[0][0] for f,c in codemap.items()},open('codevarmap.json','w'))
