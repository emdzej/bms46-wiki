import sys,json,re,difflib,pickle; sys.path.insert(0,'.')
from common import *
def toks(d,start,end):
    t=[];addr=[]
    a=start
    while a<end:
        w=u16(d,a)
        # abs.l immediate to ROM 0x8000..0x3ffff: mask
        if w==0 and a+4<=end:
            nxt=u16(d,a+2)
            hi=0
        if w in (0,1,2,3) and a+4<=end:
            v=u32(d,a)
            if 0x8000<=v<0x40000:
                t.append(('A',));addr.append(a); t.append(('B',)); addr.append(a+2); a+=4; continue
        t.append(w); addr.append(a); a+=2
    return t,addr
tf,af=toks(F0,0x10000,0x37560)
te,ae=toks(EF,0x10000,0x37006)
sm=difflib.SequenceMatcher(None,tf,te,autojunk=False)
blocks=sm.get_matching_blocks()
pickle.dump((af,ae,blocks),open('align.pkl','wb'))
print(len(tf),len(te),sum(b.size for b in blocks),len(blocks))
