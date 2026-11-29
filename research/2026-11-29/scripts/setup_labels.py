# @runtime Jython
import json
from ghidra.program.model.symbol import SourceType
p = currentProgram; mem = p.getMemory(); sp = p.getAddressFactory().getDefaultAddressSpace()
A = lambda x: sp.getAddress(x)
tx = p.startTransaction('setup')
try:
    if mem.getBlock(A(0xff8000)) is None:
        mem.createUninitializedBlock('RAM', A(0xff8000), 0x3000, False)
    if mem.getBlock(A(0xfff000)) is None:
        b = mem.createUninitializedBlock('REGS', A(0xfff000), 0x1000, False); b.setVolatile(True)
    D = '$BIMMERZ/nfsx/docs/bms46/data/'
    V = json.load(open(D + 'variables.json')); M = json.load(open(D + 'maps.json'))
    st = p.getSymbolTable()
    for k, v in V.items():
        st.createLabel(A(int(k, 16)), 'v_' + v['name'], SourceType.USER_DEFINED)
    for k, e in M.items():
        n = e['name']
        if len(n) == 8 and all(c in '0123456789abcdef' for c in n): n = 'Unknown_%05X' % int(k, 16)
        st.createLabel(A(int(k, 16)), 'map_' + n, SourceType.USER_DEFINED)
    for vec in (0x0, 0x10000):
        pc = mem.getInt(A(vec + 4)) & 0xffffffff
        disassemble(A(pc)); createFunction(A(pc), 'reset_%x' % vec)
finally:
    p.endTransaction(tx, True)
analyzeAll(p)
print('SETUP DONE funcs=%d' % p.getFunctionManager().getFunctionCount())
