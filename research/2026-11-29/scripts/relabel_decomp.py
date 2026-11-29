# @runtime Jython
import json, os
from ghidra.app.decompiler import DecompInterface
from ghidra.program.model.symbol import SourceType
p = currentProgram; sp = p.getAddressFactory().getDefaultAddressSpace(); A = lambda x: sp.getAddress(x)
lst = p.getListing(); fm = p.getFunctionManager(); st = p.getSymbolTable()
M = json.load(open('$BIMMERZ/nfsx/docs/bms46/data/maps.json'))
spans = []
for k, e in M.items():
    a = int(k, 16); spans.append(a)
tx = p.startTransaction('relabel')
for a, n in ((0x15a42, 'lookup2D_byte'), (0x1557e, 'lookup3D_byte'), (0x15abc, 'lookup2D_word'), (0x15b3c, 'lookup2D_byte_roundup'), (0x17f0e, 'move_toward')):
    f = fm.getFunctionAt(A(a))
    if f: f.setName(n, SourceType.USER_DEFINED)
# cal scalars: any direct data reference into 0x8000-0xFFFF that is not a map struct label
scal = {}
for ins in lst.getInstructions(True):
    for r in ins.getReferencesFrom():
        t = r.getToAddress().getOffset()
        if 0x8000 <= t < 0x10000 and r.getReferenceType().isData():
            if st.getPrimarySymbol(r.getToAddress()) is None or st.getPrimarySymbol(r.getToAddress()).getName().startswith('DAT_'):
                scal.setdefault(t, []).append(str(fm.getFunctionContaining(ins.getAddress()).getEntryPoint()) if fm.getFunctionContaining(ins.getAddress()) else None)
for t in scal:
    st.createLabel(A(t), 'c_%04X' % t, SourceType.USER_DEFINED)
p.endTransaction(tx, True)
json.dump({'%04x' % k: sorted(set(x for x in v if x)) for k, v in scal.items()}, open('/tmp/bms46-work/cal_scalars.json', 'w'), indent=1)
F = json.load(open('/tmp/bms46-work/mapfuncs.json'))['funcs']
dec = DecompInterface(); dec.openProgram(p)
od = '/tmp/bms46-work/decomp2'
if not os.path.isdir(od): os.makedirs(od)
todo = set(F.keys())
for fe in list(F.keys()):
    for c in F[fe]['callers']: todo.add(c)
for fe in todo:
    f = fm.getFunctionAt(A(int(fe, 16)))
    if f is None: continue
    r = dec.decompileFunction(f, 120, monitor)
    if r.decompileCompleted():
        open(os.path.join(od, '%s_%s.c' % (fe, f.getName())), 'w').write(r.getDecompiledFunction().getC())
print('RELABEL DONE scalars=%d decompiled=%d' % (len(scal), len(todo)))
