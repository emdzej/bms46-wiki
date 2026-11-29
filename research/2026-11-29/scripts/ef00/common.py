import json,struct
W='$BIMMERZ/bms46-wiki/data/'
SRC='/tmp/bms46-src/BMS46-Wiki-main/'
EF=open(SRC+'full/01119700EF00Q20G.bin','rb').read()
F0=open(SRC+'full/01119700F000Q28G.bin','rb').read()
MAPS=json.load(open(W+'maps.json')); LAY=json.load(open(W+'map_layout.json'))
IDN=json.load(open(W+'identified.json')); VARS=json.load(open(W+'variables.json'))
def u32(d,a): return struct.unpack('>I',d[a:a+4])[0]
def u16(d,a): return struct.unpack('>H',d[a:a+2])[0]
def isram(p): return 0xFF8000<=p<=0xFF9FFF
def parse(d,a,w=None,dim=None):
    """try parse; returns list of candidate dicts"""
    res=[]
    p0,p1,p2=u32(d,a),u32(d,a+4),u32(d,a+8)
    if not(isram(p0) and isram(p1)): return res
    if isram(p2):
        nx,nz=d[a+12],d[a+13]
        if 1<=nx<=32 and 1<=nz<=32:
            ax=a+14; az=ax+nx; dat=az+nz
            res.append(dict(kind='3D',w=1,in_x=p0,in_z=p1,out=p2,nx=nx,nz=nz,ax=ax,az=az,data=dat,end=dat+nx*nz))
    n=u16(d,a+8)
    if 1<=n<=64:
        for w in (1,2):
            ax=a+10; dat=ax+n*w
            res.append(dict(kind='2D',w=w,in_x=p0,out=p1,nx=n,nz=1,ax=ax,data=dat,end=dat+n*w))
    return res
def monotone(d,m):
    w=m['w']; vals=[ (d[m['ax']+i] if w==1 else u16(d,m['ax']+2*i)) for i in range(m['nx'])]
    ok=all(vals[i]<=vals[i+1] for i in range(len(vals)-1)) or all(vals[i]>=vals[i+1] for i in range(len(vals)-1))
    if m['kind']=='3D':
        v2=[d[m['az']+i] for i in range(m['nz'])]
        ok=ok and (all(v2[i]<=v2[i+1] for i in range(len(v2)-1)) or all(v2[i]>=v2[i+1] for i in range(len(v2)-1)))
    return ok
