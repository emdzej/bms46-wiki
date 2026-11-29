import sys,json; sys.path.insert(0,'.')
from common import *
from collections import Counter
sm=json.load(open('sitematch.json'))
idm=IDN['maps']
def getname(a):
    e=idm.get(a); n=MAPS[a]['name']
    if e and isinstance(e,dict) and e.get('name'): return e['name'],e.get('confidence')
    return n,None
rows={};stats=Counter()
for a,v in MAPS.items():
    w=2 if v['datatype']=='Word' else 1
    fa=int(a,16)
    fm=[x for x in parse(F0,fa) if x['kind']==v['dim'] and x['w']==w][0]
    sites=sm.get(a)
    if not sites: stats['nosite']+=1; rows[a]=None; continue
    tg=Counter(x[2] for x in sites); t,cnt=tg.most_common(1)[0]
    agree=len(tg)==1
    minblk=min(x[3] for x in sites)
    ea=int(t,16)
    em=[x for x in parse(EF,ea) if x['kind']==v['dim'] and x['w']==w]
    rec=dict(f000=a,ef=t,agree=agree,minblk=minblk,nsites=len(sites),op=[x[5] for x in sites])
    if not em: rec['valid']=False
    else:
        em=em[0]; rec['valid']=True; rec['mono']=monotone(EF,em)
        rec['same_in']=em['in_x']==fm['in_x']; rec['same_out']=em['out']==fm['out']
        rec['same_z']=(em.get('in_z')==fm.get('in_z'))
        rec['same_dims']=(em['nx'],em['nz'])==(fm['nx'],fm['nz'])
        rec['em']=em; rec['fm']=fm
    rows[a]=rec
    stats[(rec['valid'],rec.get('mono'),rec.get('same_in') and rec.get('same_out') and rec.get('same_z'),rec.get('same_dims'),agree)]+=1
for k,c in stats.items(): print(k,c)
json.dump(rows,open('rows.json','w'),indent=0,default=str)
for a,r in rows.items():
    if r and not(r['valid'] and r.get('same_in') and r.get('same_out') and r.get('same_z')):
        print(a,MAPS[a]['name'],r['ef'],r['valid'],{k:r.get(k) for k in ('mono','same_in','same_out','same_z','same_dims','minblk')}, r.get('em') and ('%x %x %x'%(r['em']['in_x'],r['em'].get('in_z',0),r['em']['out']),'%x %x %x'%(r['fm']['in_x'],r['fm'].get('in_z',0),r['fm']['out'])))
