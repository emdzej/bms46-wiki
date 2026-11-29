# @runtime Jython
import sys
from ghidra.app.decompiler import DecompInterface
p = currentProgram; sp = p.getAddressFactory().getDefaultAddressSpace(); fm = p.getFunctionManager()
dec = DecompInterface(); dec.openProgram(p)
args = getScriptArgs(); out = open(args[0], 'w')
for a in args[1:]:
    f = fm.getFunctionContaining(sp.getAddress(int(a, 16)))
    if f is None:
        out.write('// no function at %s\n' % a); continue
    r = dec.decompileFunction(f, 120, monitor)
    out.write('// ===== %s (contains %s)\n%s\n' % (f.getEntryPoint(), a, r.getDecompiledFunction().getC() if r.decompileCompleted() else 'FAIL'))
out.close(); print('DECOMPAT DONE')
