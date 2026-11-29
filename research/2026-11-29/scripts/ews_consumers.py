# @runtime Jython
from ghidra.app.decompiler import DecompInterface
p=currentProgram; sp=p.getAddressFactory().getDefaultAddressSpace(); A=lambda x: sp.getAddress(x)
fm=p.getFunctionManager(); lst=p.getListing()
targets={0xff8682:'ews_flags2',0xff8683:'ews_flags3',0xff86ba:'ews_isn_released',0xff86a4:'ews_isn_ref',0xff868a:'ews_isn_calc',0xff86b4:'ews_startmode'}
EWS={0x28e08,0x298a8}
hits={}
for ins in lst.getInstructions(True):
    f=fm.getFunctionContaining(ins.getAddress())
    if f is None or f.getEntryPoint().getOffset() in EWS: continue
    for r in ins.getReferencesFrom():
        t=r.getToAddress().getOffset()
        if t in targets:
            rw='W' if r.getReferenceType().isWrite() else 'R'
            hits.setdefault(f.getEntryPoint().getOffset(),{}).setdefault(targets[t],set()).add(rw)
dec=DecompInterface(); dec.openProgram(p); out=open('/tmp/bms46-work/ews_consumers.txt','w')
for off,m in sorted(hits.items()):
    out.write('FUN_%06x : %s\n'%(off,{k:''.join(sorted(v)) for k,v in m.items()}))
out.write('\n')
for off in sorted(hits):
    f=fm.getFunctionAt(A(off)); r=dec.decompileFunction(f,120,monitor)
    out.write('\n==== FUN_%06x\n%s'%(off, r.getDecompiledFunction().getC() if r.decompileCompleted() else 'FAIL'))
out.close(); print('CONS DONE %d funcs'%len(hits))
