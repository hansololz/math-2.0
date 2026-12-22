"""Stress-test the two half-board decoders against every generated split."""
from generate import rank_tape,inputs,temp,home,pairLanes
import re
from replay import get_tree
def test(i):
    j,_,_,_,_,red,blue=inputs(i)
    data=(temp/f'trace{i}.dat').read_bytes()
    points=data[109::110]
    symbols=rank_tape(i,red,blue,points,True)
    proof=(home/j["proofFile"]).read_text('utf8')
    assert 'let throughOdd := Nat.land' in proof
    decode=int(re.search(r'private def decode : Nat := (0x\w+)',proof)[1],16)
    serialized=get_tree(proof)
    mask=pairLanes
    high=512*mask
    def spread(b):
        return (b&1)|((b&16)<<1)
    small={a+256*b:spread(a)+(spread(b)<<10) for a in [0,1,16,17] for b in [0,1,16,17]}
    for n,(p,h,r) in enumerate(zip(points,symbols,serialized,strict=True)):
        if r<256:assert p==r
        else:assert h+512==r
        z=n*110
        x=data[z+108]
        free=spread(x)
        for k in range(z+106,z-1,-2):
            free=(free<<20)+small[data[k]+256*data[k+1]]
        odds=(free>>5)&mask
        a=(((free&mask)+odds)*mask)&(255*mask)
        b=a-odds
        left=(b>>540)&511
        rank=(left-h-1) if h<109 else left+h-109
        assert 0<=rank<218
        bound=(rank+512)*mask
        hits=((high^(high&(bound-b)))>>5)|(high^(high&(bound-a)))
        bit=hits&-hits
        assert bit==(1<<(5*p+4))
        assert (decode>>(12*(bit%3299)))&4095==p
    print(i,len(points),'decoded',flush=True)
if __name__=='__main__':
    test(29)
    test(2)
