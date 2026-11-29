# @runtime Jython
import json, os
from ghidra.app.decompiler import DecompInterface
p = currentProgram; sp = p.getAddressFactory().getDefaultAddressSpace(); A = lambda x: sp.getAddress(x)
lst = p.getListing(); fm = p.getFunctionManager()
R = json.load(open('/tmp/bms46-work/maprefs.json'))['refs']
out_dir = '/tmp/bms46-work/decomp'; 
if not os.path.isdir(out_dir): os.makedirs(out_dir)
dec = DecompInterface(); dec.openProgram(p)
funcs = {}
for m, rs in R.items():
    for ins_a, fname, fentry, txt in rs:
        if fentry is None: continue
        ins = lst.getInstructionAt(A(int(ins_a, 16)))
        # find the following jsr/bsr target
        tgt = None; n = ins
        for _ in range(4):
            n = n.getNext()
            if n is None: break
            if n.getMnemonicString().startswith(('jsr', 'bsr')):
                fl = n.getFlows(); tgt = str(fl[0]) if fl else n.toString(); break
        funcs.setdefault(fentry, []).append((ins_a, m, tgt))
summary = {}
lookups = {}
for fentry, items in funcs.items():
    f = fm.getFunctionAt(A(int(fentry, 16)))
    items.sort()
    summary[fentry] = {'name': f.getName(), 'size': f.getBody().getNumAddresses(),
                       'maps': items,
                       'callers': sorted(set(str(fm.getFunctionContaining(r.getFromAddress()).getEntryPoint()) for r in getReferencesTo(f.getEntryPoint()) if fm.getFunctionContaining(r.getFromAddress())))}
    for _, _, t in items: lookups[t] = lookups.get(t, 0) + 1
    r = dec.decompileFunction(f, 120, monitor)
    if r.decompileCompleted():
        open(os.path.join(out_dir, 'FUN_%s.c' % fentry), 'w').write(r.getDecompiledFunction().getC())
json.dump({'funcs': summary, 'lookup_targets': lookups}, open('/tmp/bms46-work/mapfuncs.json', 'w'), indent=1)
# also decompile the lookup routines
for t in lookups:
    try:
        f = fm.getFunctionAt(A(int(t, 16)))
        r = dec.decompileFunction(f, 60, monitor)
        open(os.path.join(out_dir, 'LOOKUP_%s.c' % t), 'w').write(r.getDecompiledFunction().getC())
    except Exception as e:
        print('lookup decomp fail', t, e)
print('DECOMP DONE funcs=%d lookups=%s' % (len(summary), lookups))
