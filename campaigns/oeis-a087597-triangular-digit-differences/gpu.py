"""One CUDA kernel, bounded transfer buffers, independent Python replay."""
from quintic import *
from pathlib import Path
import sys
import ctypes as ct
import gc

work=Path(__file__).resolve().parent
sys.path.insert(0,str(work.parent/'oeis-a351871-gcd-recurrence'))
import cuda_local as cu
cap=32768
class Device:
    def __init__(self):
        self.ctx=cu.init()
        self.kernel=cu.Kernel((work/'join.cu').read_text(), 'join87')
        self.h=cu.Buffer(6*32768)
        self.l=cu.Buffer(5*65536)
        self.o=cu.Buffer(cap+2)
        self.last_l=None
    def pairs(self,h,l):
        if not h or not l:return []
        assert len(h)<=32768 and len(l)<=65536
        for arr,rows,size in [(self.h,h,6),(self.l,l,5)]:
            if size==5 and self.last_l is l:continue
            tmp=(ct.c_int64*(len(rows)*size))(*(i for r in rows for i in r))
            ct.memmove(arr.data,tmp,ct.sizeof(tmp))
            arr.send()
            if size==5:self.last_l=l
        self.o.data[0]=self.o.data[1]=0
        self.o.send()
        self.kernel.run((len(h)*len(l)+127)//128,128,self.h.address,self.l.address,self.o.address,len(h),len(l),cap)
        vals=self.o.read()
        if vals[1]: raise ArithmeticError('nonterminating transition')
        if vals[0]>cap:raise OverflowError(vals[0])
        return sorted(vals[2:2+vals[0]])

def pilot(device):
    h=list(uppers(20,2000))[:450]+list(uppers(8,1800))[:150]
    l=list(lowers(1800,175))[:1300]
    start=time.perf_counter()
    hits=device.pairs(h,l)
    took=time.perf_counter()-start
    start=time.perf_counter()
    expected=[k for k,(u,r) in enumerate(product(h,l)) if cpu(u,r)]
    cpu_t=time.perf_counter()-start
    assert expected and hits==expected,(len(hits),len(expected),hits[:9],expected[:9])
    print('pilot',len(h)*len(l),'passed',len(hits),'GPU incl IO',round(took,5),'CPU',round(cpu_t,4),flush=True)

def full(device,N,B,heads):
    assert N%20==0 and 0<N<=100000 and 1<=B<=100000 and max(heads)<=100000
    start=time.perf_counter()
    low=list(lowers(N,B))
    print('low',N,B,len(low),flush=True)
    for a in heads:
        hi=list(uppers(a,N))
        passed=0
        for j in range(0,len(low),65536):
            L=low[j:j+65536]
            bound=min(32768,30000000//len(L))
            for i in range(0,len(hi),bound):
                H=hi[i:i+bound]
                for pos in device.pairs(H,L):
                    u,l=H[pos//len(L)],L[pos%len(L)]
                    assert cpu(u,l)
                    passed+=1
                    y=verify(u,l)
                    if y:
                        print('WITNESS',u,l,y,flush=True)
        print('a',a,len(hi),'pairs',len(hi)*len(low),'joined',passed, 'cumulative sec',round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':
    start=time.perf_counter()
    device=Device()
    print('setup sec',round(time.perf_counter()-start,3))
    pilot(device)
    if len(sys.argv)>1:
        full(device,int(sys.argv[1]),int(sys.argv[2]),[int(i) for i in sys.argv[3:]])
