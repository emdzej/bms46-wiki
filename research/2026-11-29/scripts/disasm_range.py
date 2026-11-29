# @runtime Jython
from ghidra.program.model.mem import MemoryAccessException
p=currentProgram; sp=p.getAddressFactory().getDefaultAddressSpace(); A=lambda x: sp.getAddress(x)
lst=p.getListing(); fm=p.getFunctionManager(); mem=p.getMemory()
out=open('/tmp/bms46-work/disasm.txt','w')
args=getScriptArgs()
for a in args:
    f=fm.getFunctionContaining(A(int(a,16)))
    if f is None: out.write('// no fn at %s\n'%a); continue
    out.write('\n==== %s %s-%s\n'%(f.getName(),f.getEntryPoint(),f.getBody().getMaxAddress()))
    ins=lst.getInstructions(f.getBody(),True)
    for i in ins:
        b=bytearray(i.getLength()); 
        try: mem.getBytes(i.getAddress(),b)
        except MemoryAccessException: b=[]
        hx=' '.join('%02x'%(x&0xff) for x in b)
        out.write('%s: %-14s %s\n'%(i.getAddress(),hx,i.toString()))
out.close(); print('DISASM DONE')
