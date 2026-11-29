# @runtime Jython
import json, os, re
from ghidra.app.decompiler import DecompInterface
p = currentProgram; sp = p.getAddressFactory().getDefaultAddressSpace(); A = lambda x: sp.getAddress(x)
fm = p.getFunctionManager(); st = p.getSymbolTable(); mem = p.getMemory()
D = '$BIMMERZ/nfsx/docs/bms46/data/'
M = json.load(open(D + 'maps.json')); V = json.load(open(D + 'variables.json'))
dec = DecompInterface(); dec.openProgram(p)
cache = {}
def decomp(f):
    k = f.getEntryPoint().getOffset()
    if k not in cache:
        r = dec.decompileFunction(f, 120, monitor)
        cache[k] = r.getDecompiledFunction().getC() if r.decompileCompleted() else ''
    return cache[k]
def label(a):
    s = st.getPrimarySymbol(A(a)); return s.getName() if s else 'DAT_%08x' % a
def u8(a): return mem.getByte(A(a)) & 0xff
def u16(a): return mem.getShort(A(a)) & 0xffff
def u32(a): return mem.getInt(A(a)) & 0xffffffff
def users(addr, skip_func=None):
    out = {}
    for r in getReferencesTo(A(addr)):
        f = fm.getFunctionContaining(r.getFromAddress())
        if f is None: continue
        rw = 'W' if r.getReferenceType().isWrite() else 'R'
        out.setdefault(f, set()).add(rw)
    return out
isu = lambda n: bool(re.match(r'^[0-9a-f]{8}$', n))
res = []
for k, e in sorted(M.items(), key=lambda kv: int(kv[0], 16)):
    a = int(k, 16); w = 2 if e['datatype'] == 'Word' else 1
    rd = (lambda x: u16(x)) if w == 2 else u8
    if e['dim'] == '3D':
        ins = [u32(a), u32(a + 4)]; out = u32(a + 8); nx, nz = u8(a + 12), u8(a + 13)
        ax = [rd(a + 14 + i * w) for i in range(nx)]; az = [rd(a + 14 + nx * w + i * w) for i in range(nz)]
        d0 = a + 14 + (nx + nz) * w; data = [rd(d0 + i * w) for i in range(nx * nz)]
    else:
        ins = [u32(a)]; out = u32(a + 4); n = u16(a + 8)
        ax = [rd(a + 10 + i * w) for i in range(n)]; az = []; data = [rd(a + 10 + n * w + i * w) for i in range(n)]
    ov = V.get('%06x' % (out & 0xffffff), {}); 
    need = isu(e['name']) or ov.get('name', '').startswith(('BYTE_', 'WORD_'))
    lines = [u'#### map @0x%05X %s (%s %s) out=%s' % (a, e['name'], e['datatype'], e['dim'], label(out))]
    for i, ia in enumerate(ins):
        iv = V.get('%06x' % (ia & 0xffffff), {})
        lines.append('  in%d=%s factor=%s off=%s unit=%s  axis=%s' % (i, label(ia), iv.get('factor'), iv.get('off'), iv.get('unit'), (ax if i == 0 else az)))
    lines.append('  out factor=%s off=%s unit=%s  data(first 32)=%s' % (ov.get('factor'), ov.get('off'), ov.get('unit'), data[:32]))
    if need:
        lab = label(out)
        for f, rw in sorted(users(out).items(), key=lambda x: str(x[0].getEntryPoint())):
            c = decomp(f)
            hits = [l.strip() for l in c.split('\n') if lab in l][:6]
            lines.append('  [%s] %s %s:' % (''.join(sorted(rw)), f.getName(), f.getEntryPoint()))
            for h in hits: lines.append('      ' + h[:200])
    res.append('\n'.join(lines))
import codecs; codecs.open('/tmp/bms46-work/dossiers.txt', 'w', 'utf-8').write(u'\n\n'.join(res))
print('DOSSIER DONE %d' % len(res))
