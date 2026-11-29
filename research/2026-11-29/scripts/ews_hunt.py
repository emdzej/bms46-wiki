# @runtime Jython
import json
from ghidra.app.decompiler import DecompInterface
p = currentProgram; sp = p.getAddressFactory().getDefaultAddressSpace(); A=lambda x: sp.getAddress(x)
lst=p.getListing(); fm=p.getFunctionManager(); mem=p.getMemory()
# 1. find callers of FUN_000254ce (DTC manager) with immediate 0x28 or 0x2c shortly before the call
dtc=A(0x254ce)
callers=set()
for r in getReferencesTo(dtc):
    f=fm.getFunctionContaining(r.getFromAddress())
    if f: callers.add(f)
# find functions that push 0x28/0x2c near a call to dtc -> scan instructions
ews_funcs=set()
for f in callers:
    it=lst.getInstructions(f.getBody(),True)
    recent=[]
    for ins in it:
        for i in range(ins.getNumOperands()):
            for o in ins.getOpObjects(i):
                try: v=o.getValue() if hasattr(o,'getValue') else None
                except: v=None
                if v in (0x28,0x2c): recent.append(ins.getAddress())
        if ins.getMnemonicString().startswith(('jsr','bsr')):
            fl=ins.getFlows()
            if fl and fl[0]==dtc and recent:
                ews_funcs.add(f.getEntryPoint().getOffset())
# 2. strings EWS / ISN
import re
found=[]
dt=p.getListing().getDefinedData(True)
# brute scan memory for ascii 'EWS' and 'ISN'
block=mem.getBlock(A(0x0))
for base in (0x0,0x10000):
    end=0x40000
    b=bytearray(end-base)
    mem.getBytes(A(base),b)
    for pat in (b'EWS',b'ISN',b'WFS'):
        i=0
        while True:
            i=b.find(pat,i)
            if i<0: break
            found.append((pat.decode(),hex(base+i))); i+=1
dec=DecompInterface(); dec.openProgram(p); out=open('/tmp/bms46-work/ews.txt','w')
out.write('DTC callers with 0x28/0x2c: %s\n' % sorted(hex(x) for x in ews_funcs))
out.write('strings EWS/ISN/WFS: %s\n\n' % found[:40])
seen=set()
for off in sorted(ews_funcs):
    f=fm.getFunctionAt(A(off))
    if f is None or off in seen: continue
    seen.add(off)
    r=dec.decompileFunction(f,120,monitor)
    out.write('\n==== %s %s\n%s' % (f.getName(),f.getEntryPoint(), r.getDecompiledFunction().getC() if r.decompileCompleted() else 'FAIL'))
out.close(); print('EWS DONE funcs=%s' % sorted(hex(x) for x in ews_funcs))
