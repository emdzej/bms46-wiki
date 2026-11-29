# @runtime Jython
from ghidra.app.decompiler import DecompInterface
from ghidra.app.cmd.disassemble import DisassembleCommand
from ghidra.program.model.address import AddressSet
p = currentProgram
af = p.getAddressFactory()
def A(x): return af.getDefaultAddressSpace().getAddress(x)
mem = p.getMemory()
# Seed disassembly from both reset vectors
for vec in (0x0, 0x10000):
    pc = mem.getInt(A(vec+4)) & 0xffffffff
    disassemble(A(pc)); createFunction(A(pc), 'reset_%x' % vec)
analyzeAll(p)
out = open('/tmp/bms46-work/crc_hunt.txt','w')
dec = DecompInterface(); dec.openProgram(p)
fm = p.getFunctionManager()
out.write('functions: %d\n' % fm.getFunctionCount())
seen = set()
def decomp(f, why):
    if f is None or f.getEntryPoint() in seen: return
    seen.add(f.getEntryPoint())
    r = dec.decompileFunction(f, 60, monitor)
    out.write('\n==== %s %s (%s)\n' % (f.getName(), f.getEntryPoint(), why))
    if r.decompileCompleted(): out.write(r.getDecompiledFunction().getC())
# Scan instructions for scalar/address operands of interest
targets = {0x3d20:'crc_table', 0xfffa:'cal_crc_word', 0x3fffc:'prog_trailer', 0x8000:'cal_start', 0x10000:'prog_start', 0x3fe6:'boot_ident', 0x3ffe:'boot_magic', 0x5aa5:'magic5aa5', 0xaa55:'magicaa55'}
hits = {}
for ins in p.getListing().getInstructions(True):
    for i in range(ins.getNumOperands()):
        for o in ins.getOpObjects(i):
            try: v = o.getUnsignedValue() if hasattr(o,'getUnsignedValue') else o.getOffset()
            except: continue
            if v in targets:
                hits.setdefault(targets[v], []).append(ins.getAddress())
for k,v in hits.items():
    out.write('HIT %s: %s\n' % (k, ' '.join(str(a) for a in v[:30])))
for k in ('crc_table','cal_crc_word','prog_trailer','magic5aa5','boot_magic','magicaa55'):
    for a in hits.get(k, [])[:12]:
        f = fm.getFunctionContaining(a)
        decomp(f, k)
        if f is not None and k == 'crc_table':
            for ref in getReferencesTo(f.getEntryPoint()):
                decomp(fm.getFunctionContaining(ref.getFromAddress()), 'caller of crc fn')
out.close()
print('DONE')
