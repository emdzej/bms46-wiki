import json,sys,collections
W='/tmp/bms46wiki.GE1L/BMS46-Wiki-main'
maps=json.load(open(W+'/docs/assets/maps/maps.json'))
vars_=json.load(open(W+'/docs/assets/maps/variables.json'))
def load(p): return open(p,'rb').read()
u32=lambda d,o:int.from_bytes(d[o:o+4],'big'); u16=lambda d,o:int.from_bytes(d[o:o+2],'big')
def parse(d,a,e):
    w=2 if e['datatype']=='Word' else 1
    p0,p1,p2=u32(d,a),u32(d,a+4),u32(d,a+8)
    ok=lambda p:(p>>16)==0xff
    if e['dim']=='3D':
        nx,nz=d[a+12],d[a+13]
        ax=a+14; az=ax+nx*w; data=az+nz*w
        return dict(kind='3D',w=w,in_x=p0,in_z=p1,out=p2,nx=nx,nz=nz,ax=ax,az=az,data=data,end=data+nx*nz*w,ptr_ok=ok(p0) and ok(p1) and ok(p2))
    n=u16(d,a+8)
    ax=a+10; data=ax+n*w
    return dict(kind='2D',w=w,in_x=p0,out=p1,nx=n,ax=ax,data=data,end=data+n*w,ptr_ok=ok(p0) and ok(p1))
if __name__=='__main__':
    for ref in sys.argv[1:]:
        d=load(ref); bad=[]; sizebad=[]; unres=collections.Counter(); typemis=[]
        spans=[]
        for a,e in sorted(maps.items(), key=lambda kv:int(kv[0],16)):
            A=int(a,16); m=parse(d,A,e)
            if not m['ptr_ok']: bad.append((a,e['name']))
            exp=(e['size_x'],e['size_z'])
            got=(m['nx'],m.get('nz',1))
            if exp!=got: sizebad.append((a,e['name'],exp,got))
            for k in ('in_x','in_z','out'):
                if k in m:
                    key='%06x'%(m[k]&0xffffff)
                    v=vars_.get(key)
                    if not v: unres[key]+=1
                    elif (v['type']=='word')!=(m['w']==2) and k=='out' or (k!='out' and (v['type']=='word')!=(m['w']==2)):
                        typemis.append((e['name'],k,key,v['name'],v['type'],m['w']))
            spans.append((A,m['end'],e['name']))
        ov=[(spans[i][2],spans[i+1][2]) for i in range(len(spans)-1) if spans[i][1]>spans[i+1][0]]
        print(ref.split('/')[-1], 'maps',len(maps),'badptr',len(bad),'sizemismatch',len(sizebad),'overlaps',len(ov),'unresolved var ptrs',len(unres),'type mismatches',len(typemis))
        print('  badptr',bad[:5]); print('  size',sizebad[:5]); print('  ov',ov[:5])
        print('  unresolved',unres.most_common(12)); print('  typemis',typemis[:12])
        print('  cal span', hex(min(s[0] for s in spans if s[0]<0x10000)), hex(max(s[1] for s in spans if s[0]<0x10000)))
