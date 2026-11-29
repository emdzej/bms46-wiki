import sys,json,re; sys.path.insert(0,'.')
from common import *
from collections import Counter
rows=json.load(open('rows.json'))
idm=IDN['maps']; idv=IDN.get('variables',{})
PH=re.compile(r'^[0-9a-f]{8}$')
def mname(a):
    e=idm.get(a)
    if e and e.get('name'): return e['name'],e.get('confidence','?'),'identified.json'
    n=MAPS[a]['name']
    return n,('unnamed' if PH.match(n) else 'wiki'),'maps.json'
def vname(p):
    k='%06x'%(p&0xffffff)
    if k in idv and idv[k].get('name'): return idv[k]['name']
    return VARS.get(k,{}).get('name')
vm={}
for a,r in rows.items():
    if r:
        for k in ('in_x','in_z','out'):
            if k in r['fm']: vm[r['fm'][k]]=r['em'][k]
# 98bc by position
fm98=[m for m in parse(F0,0x98bc) if m['kind']=='3D'][0]; em98=[m for m in parse(EF,0x98aa) if m['kind']=='3D'][0]
out={}; st=Counter()
for a,v in sorted(MAPS.items()):
    r=rows.get(a)
    if r: fm,em=r['fm'],r['em']; ea=int(r['ef'],16)
    else: fm,em,ea=fm98,em98,0x98aa
    name,ncf,nsrc=mname(a)
    w=em['w']
    ax_same=EF[em['ax']:em['data']]==F0[fm['ax']:fm['data']]
    data_same=EF[em['data']:em['end']]==F0[fm['data']:fm['end']]
    ev=[]
    if r:
        ev.append('%d F000 call site(s) %s -> aligned EF00 site(s) %s (pea opcode %s), all agree=%s, min aligned block %d words'%(
            r['nsites'],[x for x in json.load(open('sitematch.json'))[a] and [s[0] for s in json.load(open('sitematch.json'))[a]]],
            [s[1] for s in json.load(open('sitematch.json'))[a]],'/'.join(r['op']),r['agree'],r['minblk']))
    else:
        ev.append('no code reference in either family (F000 0x98BC is unreferenced); placed by struct-order position between neighbours (both shifted -0x12) and identical geometry')
    ev.append('struct valid %s %s %dx%d, axes monotone'%(v['datatype'],v['dim'],em['nx'],em['nz']))
    vs=[]
    for k in ('in_x','in_z','out'):
        if k in fm:
            vs.append('%s %06x%s'%(k,em[k]&0xffffff,'' if em[k]==fm[k] else ' (F000 %06x)'%(fm[k]&0xffffff)))
    ev.append('vars: '+', '.join(vs))
    ev.append('axis bytes %s F000-Q28G, data %s'%('==' if ax_same else '!=','==' if data_same else '!='))
    if not r: conf='medium'
    elif r['agree'] and r['valid'] and r['same_dims'] and r['mono'] and r['minblk']>=8: conf='high'
    else: conf='medium'
    st[conf]+=1
    out['%05x'%ea]=dict(name=name,f000_name_source=nsrc,f000_name_confidence=ncf,f000_address='%05x'%int(a,16),
        datatype=v['datatype'],dim=v['dim'],size_x=em['nx'],size_z=em['nz'],
        x_axis_var='%06x'%(em['in_x']&0xffffff),x_axis_var_name=vname(fm['in_x']),
        z_axis_var=('%06x'%(em['in_z']&0xffffff)) if 'in_z' in em else None,
        z_axis_var_name=vname(fm['in_z']) if 'in_z' in fm else None,
        out_var='%06x'%(em['out']&0xffffff),out_var_name=vname(fm['out']),
        vars_relocated=any(em[k]!=fm[k] for k in ('in_x','in_z','out') if k in fm),
        axis_equal_f000=ax_same,data_equal_f000=data_same,
        ax_addr='%05x'%em['ax'],az_addr=('%05x'%em['az']) if 'az' in em else None,data_addr='%05x'%em['data'],end='%05x'%em['end'],
        partial_file_off='%04x'%(ea-0x8010) if ea<0x10000 else None,
        confidence=conf,evidence='; '.join(ev))
st['axis_eq']=sum(o['axis_equal_f000'] for o in out.values()); st['data_eq']=sum(o['data_equal_f000'] for o in out.values())
st['addr_same']=sum(k==o['f000_address'] for k,o in out.items()); st['vars_reloc']=sum(o['vars_relocated'] for o in out.values())
st['named']=sum(o['f000_name_confidence']!='unnamed' for o in out.values())
# gaps
def gaps(iv):
    iv=sorted(iv); return [(e,s2) for (s,e),(s2,_) in zip(iv,iv[1:]) if s2>e]
fg=gaps([(int(o['f000_address'],16),LAY[o['f000_address'].zfill(6)]['end']) for o in out.values() if int(o['f000_address'],16)<0x10000])
eg=gaps([(int(k,16),int(o['end'],16)) for k,o in out.items() if int(k,16)<0x10000])
gapdiff=[dict(f000='%05x-%05x'%(a,b),ef00='%05x-%05x'%(c,d),f000_len=b-a,ef00_len=d-c,bytes_equal=F0[a:b]==EF[c:d]) for (a,b),(c,d) in zip(fg,eg)]
shift=Counter(int(k,16)-int(o['f000_address'],16) for k,o in out.items())
res=dict(_meta=dict(calibration='01119700EF00Q20G',reference='01119700F000Q28G',method='program-code alignment of call sites + struct validation; see ef00.md',
    counts=dict(st),address_shift_histogram={('%+#x'%k):v for k,v in sorted(shift.items())}),
    maps=out, ef00_structs_without_f000_counterpart=[],
    f000_maps_without_ef00_counterpart=[],
    ram_var_map_f000_to_ef00={'%06x'%(k&0xffffff):'%06x'%(v&0xffffff) for k,v in sorted(vm.items())},
    scalar_gaps=gapdiff)
json.dump(res,open('/tmp/bms46-work/research2/ef00_maps.json','w'),indent=1)
print(st, dict(shift))
print('gaps',len(fg),len(eg),sum(g['bytes_equal'] for g in gapdiff),[g for g in gapdiff if g['f000_len']!=g['ef00_len']])
# scalars
sc={}
for k,v in IDN['scalars'].items():
    a=int(k,16)
    g=next(((i,gg) for i,gg in enumerate(gapdiff) if int(gg['f000'][:5],16)<=a<int(gg['f000'][6:],16)),None)
    if a<0x8164: ea=a; c='low'; note='before map area (0x8164); assumed unshifted (header layout looks identical)'
    elif g is None: ea=None; c=None; note='not in a gap'
    else:
        i,gg=g; off=a-int(gg['f000'][:5],16); ea=int(gg['ef00'][:5],16)+off
        if gg['f000_len']==gg['ef00_len']:
            c='high' if F0[a]==EF[ea] else 'medium'; note='same-length gap %s->%s, offset %d; byte %s'%(gg['f000'],gg['ef00'],off,'equal' if F0[a]==EF[ea] else 'differs (%02x vs %02x)'%(F0[a],EF[ea]))
        else: c='low'; note='gap length differs (%d vs %d) - scalar layout changed here, offset assumed from gap start'%(gg['f000_len'],gg['ef00_len'])
    sc[k]=dict(name=v.get('name'),ef00_address=('%04x'%ea) if ea is not None else None,confidence=c,note=note)
res['identified_scalars_f000_to_ef00']=sc
json.dump(res,open('/tmp/bms46-work/research2/ef00_maps.json','w'),indent=1)
from collections import Counter as C
print('scalars',C(s['confidence'] for s in sc.values()))
for k,s in sc.items():
    if s['confidence'] in ('low',None): print(k,s)
