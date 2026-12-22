"""Targeted swap trajectories. All candidate improvements require direct CPU checks."""
from archive import *
import sys, array, ctypes as ct, random, time, json
sys.path.insert(0,str(home.parent/'oeis-a351871-gcd-recurrence'))
import cuda_local as cu

def weights(n):
    return [0 if i==j else math.gcd(i+1,j+1)-1 for i in range(n*n) for j in range(n*n)]

def data(n,g,W):
    pos=inverse(n,g)
    N=n*n
    x,y=zip(*(divmod(v,n) for v in pos))
    out=[]
    for i in range(N):
        row=W[i*N:(i+1)*N]
        out.extend((x[i],y[i],sum(row),sum(map(int.__mul__,row,x)),sum(map(int.__mul__,row,y))))
    return out

def put(b,vals):
    v=array.array('i',vals)
    assert v.itemsize==4 and 4*len(v)<=ct.sizeof(b.data)
    ct.memmove(b.data,v.buffer_info()[0],4*len(v))
    b.send()

class Device:
    def __init__(self,cap,perturb=False):
        self.ctx=cu.init()
        self.perturb=perturb;self.extra=()
        if perturb:
            self.m=cu.Buffer(529*2);self.c=cu.Buffer(64*3)
        self.fn=cu.Kernel(('#define PERTURB\n' if perturb else '')+(home/'swap.cu').read_text(),'search64')
        self.w=cu.Buffer((529**2+1)//2)
        self.info=cu.Buffer((529*5+1)//2)
        self.sel=cu.Buffer(cap*32)
        self.out=cu.Buffer(cap*34)
        self.n=None
    def load(self,n,g):
        if n!=self.n:
            self.W=weights(n);put(self.w,self.W)
            self.n=n
        self.g=g;self.pos=inverse(n,g)
        self.infoP=data(n,g,self.W)
        put(self.info,self.infoP)
    def setup(self,meta,clusters,scale):
        assert self.perturb and 0<len(clusters)<=64*6
        put(self.m,meta);put(self.c,clusters)
        self.extra=(self.m.address,self.c.address,len(clusters)//6,scale)
    def run(self,choices,steps,salt,mode=-1):
        count=len(choices)//64
        assert count>0 and count*64==len(choices) and steps>0
        put(self.sel,choices)
        assert bool(self.extra)==self.perturb
        self.fn.run(count,128,self.w.address,self.info.address,self.sel.address,self.out.address,
                    self.n**2,steps,salt,mode,*self.extra)
        cu.check(cu.driver.cuMemcpyDtoH_v2(self.out.data,cu.U(self.out.address),cu.U(4*count*68)))
        out=array.array('i')
        out.frombytes(ct.string_at(self.out.data,count*68*4))
        return out

def recover(g,n,chosen,ans):
    assert len(set(chosen))==64 and sorted(ans[:64])==list(range(64))
    pos=inverse(n,g)
    h=g.copy()
    for l,i in enumerate(chosen):h[pos[chosen[ans[l]]]]=i+1
    return h

def mix(h):
    h&=0xffffffff
    h=((h^(h>>16))*0x7feb352d)&0xffffffff
    h=((h^(h>>15))*0x846ca68b)&0xffffffff
    return h^(h>>16)

def control(d,chosen,steps,salt,mode=-1):
    n=d.n;N=n*n
    X,Y,A,B,C=map(list,zip(*(d.infoP[5*i:5*i+5] for i in chosen)))
    E=[[d.W[i*N+j] for j in chosen] for i in chosen]
    h=mix(salt)
    amp=30+((h>>5)%330)
    ten=3+h%9
    if mode<0:mode=(h>>16)&3
    leave=steps-32 if steps>48 else steps
    now=list(range(64));last=[[0]*64 for _ in now];recent=[0]*64
    value=0;record=10**12
    for step in range(steps):
        temp=amp*(leave-step)//leave if step<leave else 0
        vote=10**12
        for tid in range(128):
            i=tid%64
            entropy=mix(h+step*0x83db7ab9+tid*0x175533a1)
            for off in range(1,17):
                j=(i+off+16*(tid//64))%64
                dx=X[j]-X[i];dy=Y[j]-Y[i]
                delta=(A[i]-A[j])*(dx*(X[j]+X[i])+dy*(Y[j]+Y[i]))-2*(dx*(B[i]-B[j])+dy*(C[i]-C[j]))+2*E[i][j]*(dx*dx+dy*dy)
                price=delta
                if step<leave:
                    ban=(last[i][now[j]]>step or last[j][now[i]]>step or
                         (max if mode&1 else min)(recent[i],recent[j])>step)
                    if ban and value+delta>=0:price+=20000000
                    entropy=(entropy*1664525+1013904223)&0xffffffff
                    price+=((entropy>>23)*temp)>>8
                    if mode&2:price-=min(12,dx*dx+dy*dy)*temp//3
                    if step==0 and (i,j)!=(0,1):price+=40000000
                choice=price*4096+i*64+j
                if choice<vote:
                    vote=choice;t,u,du,dv,dc=i,j,dx,dy,delta
        if step>=leave and dc>=0:break
        value+=dc
        for i in range(64):
            B[i]+=(E[i][t]-E[i][u])*du
            C[i]+=(E[i][t]-E[i][u])*dv
        for i in (t,u):
            last[i][now[i]]=step+ten+2
            recent[i]=step+(ten+2)//2
        for a in (X,Y,now):a[t],a[u]=a[u],a[t]
        if value<record:
            record=value;best=now.copy();where=step
    return best+[record,where,value,mode]

def pilot():
    rng=random.Random(415)
    d=Device(4096)
    for n in [18,23]:
        g=packed(n);d.load(n,g)
        sels=[]
        for i in range(4096):
            sels.extend(rng.sample(range(n*n),64))
        start=time.perf_counter()
        vals=d.run(sels,69,7210)
        dur=time.perf_counter()-start
        start=time.perf_counter()
        for i in range(4):
            c=sels[64*i:64*i+64]
            ans=list(vals[68*i:68*i+68])
            expected=control(d,c,69,7210+i)
            assert ans==expected,(ans[64:],expected[64:])
        cpu=time.perf_counter()-start
        for i in [0,1,2,3,145,4095]:
            v=vals[68*i:68*i+68];h=recover(g,n,sels[64*i:64*i+64],v)
            assert cost(n,h)==goals[n]+v[64]
        print(n,'GPU4096',round(dur,4),'cpu4',round(cpu,4),'exact4+direct6','best',min(vals[64::68]))
if __name__=='__main__':pilot()
