# @runtime Jython
import json
p = currentProgram; sp = p.getAddressFactory().getDefaultAddressSpace(); A = lambda x: sp.getAddress(x)
lst = p.getListing(); fm = p.getFunctionManager()
D = '$BIMMERZ/nfsx/docs/bms46/data/'
M = json.load(open(D + 'maps.json'))
maddr = set(int(k, 16) for k in M)
code = 0
for ins in lst.getInstructions(A(0x10000), True):
    if ins.getAddress().getOffset() > 0x37562: break
    code += ins.getLength()
refs = {}
for ins in lst.getInstructions(True):
    vals = set()
    for i in range(ins.getNumOperands()):
        for o in ins.getOpObjects(i):
            try:
                vals.add(o.getUnsignedValue() if hasattr(o, 'getUnsignedValue') else o.getOffset())
            except: pass
    for r in ins.getReferencesFrom():
        vals.add(r.getToAddress().getOffset())
    for v in vals:
        if v in maddr:
            f = fm.getFunctionContaining(ins.getAddress())
            refs.setdefault('%06x' % v, []).append([str(ins.getAddress()), f.getName() if f else None, str(f.getEntryPoint()) if f else None, ins.toString()])
# data refs: map addresses stored as pointers in ROM (pointer tables)
mem = p.getMemory(); ptrrefs = {}
for off in range(0x8000, 0x3fffc, 2):
    v = mem.getInt(A(off)) & 0xffffffff
    if v in maddr and not (off == v):
        ptrrefs.setdefault('%06x' % v, []).append('%06x' % off)
json.dump({'code_bytes_0x10000_0x37562': code, 'refs': refs, 'ptrrefs': ptrrefs}, open('/tmp/bms46-work/maprefs.json', 'w'), indent=1)
print('COV code=%d of %d; maps with insn refs=%d; maps with ptr refs=%d' % (code, 0x37562 - 0x10000, len(refs), len(ptrrefs)))
