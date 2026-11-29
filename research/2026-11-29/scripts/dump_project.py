# @runtime Jython
from ghidra.program.model.symbol import SourceType
from ghidra.app.decompiler import DecompInterface
import json
out = open('/tmp/bms46-work/project_dump.txt','w')
p = currentProgram
out.write('LANG %s\n' % p.getLanguageID())
for b in p.getMemory().getBlocks():
    out.write('BLOCK %s %s-%s %s\n' % (b.getName(), b.getStart(), b.getEnd(), 'init' if b.isInitialized() else 'uninit'))
st = p.getSymbolTable()
n=0
for s in st.getAllSymbols(True):
    if s.getSource() in (SourceType.USER_DEFINED, SourceType.IMPORTED):
        out.write('SYM %s %s %s\n' % (s.getAddress(), s.getSymbolType(), s.getName(True)))
        n+=1
fm = p.getFunctionManager()
for f in fm.getFunctions(True):
    out.write('FUNC %s %s %d\n' % (f.getEntryPoint(), f.getName(), f.getBody().getNumAddresses()))
lst = p.getListing()
from ghidra.program.model.listing import CodeUnit
for cu in lst.getCommentCodeUnitIterator(CodeUnit.PRE_COMMENT, p.getMemory()):
    pass
for kind,name in ((CodeUnit.PRE_COMMENT,'PRE'),(CodeUnit.EOL_COMMENT,'EOL'),(CodeUnit.PLATE_COMMENT,'PLATE')):
    it = lst.getCommentAddressIterator(kind, p.getMemory(), True)
    while it.hasNext():
        a = it.next()
        c = lst.getComment(kind, a)
        out.write('CMT %s %s %s\n' % (name, a, c.replace('\n',' | ')))
out.close()
print('DONE symbols=%d' % n)
