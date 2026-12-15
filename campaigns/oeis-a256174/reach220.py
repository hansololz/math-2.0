"""Exact residue constraints for the reverse prefixes on the 196 row."""
from array import array
from time import monotonic, sleep
from random import Random
from math import gcd
import os

N = 48620
# Target gain from the negative end, the opposite of the multiplier exponent.
PRIMES = ((11,12),(13,1),(17,-13),(5,-22))
INF = 1000
MAXK = 39
MAXR = 121


def fees():
    # No digit can exceed 121 since E >= r^3/2 even allowing translation.
    assert 122**3>2*899972
    table = {p:[0]*(MAXR+1) for p,_ in PRIMES}
    for r in range(1,MAXR+1):
        high=[p for p in table if r%p==0]
        if not high:
            continue
        if 5 in high:
            table[5][r] = min(20,r-1)
        if max(high)>5:
            table[max(high)][r] = r-1-table[5][r]
        assert sum(t[r] for t in table.values()) <= r-1
    return table


def ray(x,y,p):
    if x%p:
        return y*pow(x,-1,p)%p
    assert y%p
    return p


def graph(p,charge,odd=False):
    T=N//p
    assert T%p
    edges=[]
    for u in range(p+1):
        x,y=(1,u) if u<p else (0,1)
        row=[(0,ray(x*(r//p)+T*y,T*x,p),charge[r])
             for r in range(p,MAXR+1,p) if not odd or r%2]
        if u<p:
            row.append((-1,0,0))
        else:
            row.append((0,0,0))
            row.extend((1,v,0) for v in range(1,p+1))
        edges.append(row)
    return edges


def costs(p,charge,k,odd=False):
    # A layer maps (required signed gain, incoming ray) to the
    # least remaining price, with final ray (1,-1).
    edges=graph(p,charge,odd)
    d={(0,p-1):0}
    layers=[d]
    for m in range(1,k+1):
        e={}
        for u,row in enumerate(edges):
            for g in range(-m,m+1):
                v=min(d.get((g-i,r),INF)+c for i,r,c in row)
                if v<INF:
                    e[g,u]=v
        d=e
        layers.append(d)
    return layers


def check(p,charge,layers,odd=False):
    rng=Random(220000+p)
    edges=graph(p,charge,odd)
    # Test lifted vectors with one coordinate a unit, including every
    # lift of the pole modulo p^3 and every allowed digit.
    n=0
    for x,y in ([(1,j) for j in range(p)]+[(j*p,1) for j in range(p*p)]):
        for r in range(1,MAXR+1,2 if odd else 1):
            a,b=x*r+N*y,N*x
            c=0
            while a%p==b%p==0:
                a//=p
                b//=p
                c+=1
            assert (c-1,ray(a,b,p),charge[r]) in edges[ray(x,y,p)]
            n+=1
    hits=0
    for i in range(2000):
        # Construct returns to the prescribed ray backwards using the
        # exact adjugate and recorded signed height of the reverse map.
        x,y=1,-1
        g=cost=0
        for m in range(1,MAXK+1):
            r=rng.choice([rng.randrange(1,MAXR+1),p*rng.randrange(1,1+MAXR//p)])
            if odd and r%2==0:
                r-=p if r%p==0 else 1
            x,y=N*y,N*x-r*y
            c=0
            while x%p==y%p==0:
                x//=p
                y//=p
                c+=1
            cost+=charge[r]
            g+=1-c
            assert layers[m].get((g,ray(x,y,p)),INF)<=cost
            hits+=1
    print("checked",p,n,hits, "odd" if odd else "all")


def control():
    table=fees()
    for p,z in PRIMES:
        L=costs(p,table[p],MAXK)
        check(p,table[p],L)
        M=costs(p,table[p],MAXK,True)
        check(p,table[p],M,True)
        assert all(L[m].get(state,INF)<=v for m,row in enumerate(M) for state,v in row.items())
        print("Restricted sample",p,M[29].get((z+10,0),INF))
        for k in (35,37,38,39):
            init=L[k].get((z,p-1),INF)
            print("light prefixes",p,k,init,[L[k-j].get((z+j,0),INF) for j in range(1,23)])
    print("Completed ray checks",flush=True)


def main():
    assert __debug__
    if os.getenv("BF_REACH220")=="1":
        if os.getenv("BF_POLE220")=="1":
            import pole220
            pole220.control(fees())
        parity_control()
        projection_control()
        control()
        return
    run()

from band_cuda import Device, U
import ctypes as C

LIMIT = 12000000
PREC = (8,8,7,12)
SRC = r"""
typedef unsigned U;
typedef unsigned long long L;
struct State { U x,y,code; };
struct Prefix {
    U x[5],v[5];
    State odd[4];
    int a,b,E,A,J,even;
};

template<int P,int MOD,int PRECISION,int INDEX,int Z>
__device__ __forceinline__ int price(const State &s, State &t, const U *data, int r, int j,int m) {
    // code = price + (precision loss << 10) + (raw common valuation << 16).
    // Bit 30 switches to the price-only bound after exhausting the residues.
    int loss=(s.code>>10)&63;
    int c=(s.code>>16)&255;
    int T=48620/P;
    int ray=0;
    if(s.code>>30 || (loss+2>=PRECISION && r%P && s.x%P==0)) {
        int cost=max(0,(int)(s.code&1023)-(int)data[INDEX*122+r]);
        t.code=(1u<<30)+cost;
        t.x=t.y=0;
        return cost;
    }
    L x,y;
    if(r%P==0) {
        x=(L)(r/P)*s.x+(L)T*s.y; y=(L)T*s.x;
        ++c;
    } else if(s.x%P) {
        x=(L)r*s.x+48620ULL*s.y; y=48620ULL*s.x;
    } else {
        x=(L)r*(s.x/P)+(L)T*s.y; y=(L)T*s.x;
        ++c; ++loss;
        if(x%P==0){ x/=P;y/=P;++c;++loss; }
    }
    t.x=(U)(x%MOD); t.y=(U)(y%MOD);
    if(t.y%P){
        int a=t.x%P;
        ray=a?(t.y%P)*data[488+INDEX*18+a]%P:P;
    }
    int need=Z+j-c;
    if(abs(need)>m)return 1000;
    int cost=data[560+(((INDEX*40+m)*79+39+need)*18+ray)];
    t.code=cost+(loss<<10)+(c<<16);
    return cost;
}

__device__ U low(const U *x,int offset) {
    int i=offset/32,s=offset%32;
    U a=x[i]>>s;
    if(s>24)a|=x[i+1]<<(32-s);
    return a&255;
}
__device__ int need(int j,int k){return max(0,4*j+61-2*k);}
__device__ int tri(int z){return z*z*z;}
#ifdef POLE
__device__ U window20(const U *x,int offset){
    int i=offset>>5,s=offset&31;
    U y=x[i]>>s;
    if(s>12)y|=x[i+1]<<(32-s);
    return y&1048575;
}
__device__ int toPole(const State &s,const Prefix &p,int r,int q,int j,int m,
    const U *fees,const unsigned short *bounds,int due){
    if((s.code>>30)||q<=0||q>140||m<=3||s.x%11==0)return due;
    int g=12+j-((s.code>>16)&255);
    int d=m-g;
    if(g<=0||d>=14||d<0)return due;
    U old=window20(p.x,q);
    U x=(old*r+window20(p.v,q))>>4;
    if(!(x&15))return due;
    int a=__ffs(x)-1;
    if(old&((1<<a)-1))return 1000;
    U y=(old>>a)*(12155u*12155u);
    x>>=a;
    U inv=x;
    inv*=2-x*inv;
    inv*=2-x*inv;
    inv*=2-x*inv;
    U v=(y*inv)&8191;
    U u=s.y%11*fees[488+s.x%11]%11;
    int cost=bounds[((a*8192+v)*11+u)*14+d];
    return max(due,cost);
}
#endif
extern "C" __global__ void step(const Prefix *src,Prefix *out,U *counts,U n,U limit,
    int k,int j,const U *fees,int first,int last,const unsigned short *bounds) {
    U index=blockIdx.x*blockDim.x+threadIdx.x;
    if(index>=n)return;
    const Prefix &p=src[index];
    int q=need(j,k),m=1<<(need(j+1,k)-q);
    int u=low(p.x,q),v=low(p.v,q);
    int step=1;
    while(step*u%m)step*=2;
    if(v%(m/step))return;
    int r=first;
    while((r*u+v)%m)r++;
    int z=p.a-p.b, t=p.a+p.b;
    int rest=k-j-1,more=rest/2;
    int high=min(min(last,121),196-more-p.a);
    for(;r<=high;r+=step){

        int w=z+r;
        int ee=p.E+tri(w)-tri(z);
        int H=899972-ee-abs(tri(w));
        if(H<0)break;
        int A=p.A+w*w-z*z;
        int free=392-t-r-abs(w);
        int diff=max(0,abs(A+w*abs(w))-36);
        if(3LL*diff*diff>4LL*H*free)continue;
        int even=p.even+(r%2==0)+(r%4==0);
        int ea=196-p.a-r-more,eb=196-p.b-rest+more;
        if(ea<0||eb<0||even+ea%2+eb%2>2*k-59)continue;
#ifdef FUTURE
        if(q>0){
            int ta=__ffs(((r*u+v)>>4)|16)-1;
            int tb=__ffs(u|16)-1;
            U mask=fees[560+4*40*79*18+25*rest+5*ta+tb];
            if(!(mask&(1u<<((eb&1)+2*(ea&1)))))continue;
        }
#endif
        int J=p.J+6*t*(w*w-z*z)+6*z*r*r+4*tri(r);
        if(rest==1){
            if(ea||H||w<=0)continue;
            int area=A+w*w;
            if(abs(area)!=28&&abs(area)!=32&&abs(area)!=36)continue;
            int total=J+6*(t+r)*w*w+2*tri(w);
            if(abs(abs(1176*area-total)-6*48620*abs(area))>36000)continue;
            atomicAdd(counts+1,1u);
            continue;
        }
        int R=392-t-r;
        int centered=abs(3*(392+t+r)*A-J);
        int h=3*(t+r);
        int d=99999999;
        for(int a=28;a<=36;a+=4)
            d=min(d,abs(abs(centered-291720*a)-h*a));
        d=max(0,d-36000);
        int a0=max(0,abs(A)-36);
        if(1LL*d*d+3LL*R*R*a0*a0>4LL*R*R*R*(899972-ee))continue;
        const U *prices=fees;
#ifdef TAIL
        // The second coordinate at the child is an odd square times u.
        if(q>0 && (u&1))prices+=560+4*40*79*18+25*40;
#endif
        State codes[4];
        int due=price<11,214358881,8,0,12>(p.odd[0],codes[0],prices,r,j+1,rest);
        if(R-rest<due)continue;
#ifdef POLE
        due=toPole(codes[0],p,r,q,j+1,rest,fees,bounds,due);
        if(R-rest<due)continue;
#endif
        due+=price<13,815730721,8,1,1>(p.odd[1],codes[1],prices,r,j+1,rest);
        due+=price<17,410338673,7,2,-13>(p.odd[2],codes[2],prices,r,j+1,rest);
        due+=price<5,244140625,12,3,-22>(p.odd[3],codes[3],prices,r,j+1,rest);
        if(R-rest<due)continue;
        U id=atomicAdd(counts,1u);
        if(id>=limit)continue;
        Prefix &b=out[id];
        L l=0,g=0;
        #pragma unroll
        for(int i=0;i<5;i++){
            l+=(L)r*p.x[i]+p.v[i];
            g+=48620ULL*48620ULL*p.x[i];
            b.x[i]=(U)l;b.v[i]=(U)g;
            l>>=32;g>>=32;
        }
        #pragma unroll
        for(int i=0;i<4;i++)b.odd[i]=codes[i];
        b.a=p.b;b.b=p.a+r;b.E=ee;b.A=-A;b.J=-J;b.even=even;
    }
}
"""


def make_table(k,odd=False):
    table=fees()
    d=array('I')
    for p,_ in PRIMES:
        d.extend(table[p])
    for p,_ in PRIMES:
        d.extend((pow(i,-1,p) if 0<i<p else 0 for i in range(18)))
    assert len(d)==560
    init=[]
    for (p,z),prec in zip(PRIMES,PREC):
        L=costs(p,table[p],k,odd)
        init.extend((1,p**prec-1,L[k].get((z,p-1),INF)))
        for m in range(40):
            row=L[m] if m<=k else {}
            d.extend(row.get((v,u),INF) for v in range(-39,40) for u in range(18))
    assert d.itemsize==4 and len(d)==560+4*40*79*18
    d.extend(parity_masks())
    assert all(f'<{p},{p**prec},{prec},{i},{z}>' in SRC
               for i,((p,z),prec) in enumerate(zip(PRIMES,PREC)))
    return d,init


class Walk:
    def __init__(self,device,stop):
        self.device=device
        self.stop=stop
        self.size=4*28
        self.tail=os.getenv("BF_TAIL220")=="1"
        flags='#define FUTURE\n' if self.tail or os.getenv("BF_FUTURE220")=="1" else ''
        if self.tail:
            flags+='#define TAIL\n'
        self.bounds=device.alloc(4)
        if os.getenv("BF_POLE220")=="1":
            import pole220
            flags+='#define POLE\n'
            bounds=pole220.build(fees())
            self.bounds=device.alloc(2*len(bounds))
            device.call("cuMemcpyHtoD_v2",self.bounds,bounds.tobytes(),C.c_size_t(2*len(bounds)))
        self.kernel=device.build(flags+SRC,'step')
        self.src=device.alloc(self.size*LIMIT)
        self.dst=device.alloc(self.size*LIMIT)
        self.counts=device.alloc(8)
        self.table=device.alloc(8*(560+4*40*79*18+25*(MAXK+1)))
        self.last=monotonic()
        self.blocks=0
        self.visits=0

    def group(self,k,cuts):
        x,y=self.src,self.dst
        initial=array('I',[1,0,0,0,0,2**32-N]+[2**32-1]*4+self.init+[0]*6)
        self.blocks+=1
        assert len(initial)*4 == self.size
        self.device.call("cuMemcpyHtoD_v2", x, initial.tobytes(), C.c_size_t(self.size))
        n, depth = 1, 0
        for j in range(k-1):
            if monotonic() > self.stop:
                raise TimeoutError(("incomplete", k, cuts, j))
            lo, hi = cuts[j] if j < len(cuts) else (1, 121)
            self.device.call("cuMemsetD32_v2", self.counts, 0, C.c_size_t(2))
            args = [x, y, self.counts, U(n), U(LIMIT), U(k), U(j), self.table, U(lo), U(hi), self.bounds]
            self.device.launch(self.kernel, ((n+255)//256, 1, 1), args)
            buf = (U*2)()
            self.device.call("cuMemcpyDtoH_v2", buf, self.counts, C.c_size_t(8))
            n = buf[0]
            self.visits+=n
            if buf[1]:
                raise ValueError(("full moment candidate", buf[1], k, j, cuts))
            if not n:
                return depth
            if n > LIMIT:
                part = list(cuts)
                for d in range(j+1):
                    if d == len(part):
                        part.append((1, 121))
                    a, b = part[d]
                    if a != b:
                        mid = (a+b)//2
                        part[d] = (a, mid)
                        first = self.group(k, part)
                        part[d] = (mid+1, b)
                        return max(first, self.group(k, part))
                raise ArithmeticError("unsplittable")
            depth = j+1
            x, y = y, x
        raise ArithmeticError(("last digit requires exact check", k, cuts, n))

    def run(self, k):
        start = monotonic()
        depth = 0
        d,self.init=make_table(k)
        if self.tail:
            d.extend(make_table(k,True)[0])
        self.device.call("cuMemcpyHtoD_v2",self.table,d.tobytes(),C.c_size_t(4*len(d)))
        print("Root costs",k,self.init[2::3],flush=True)
        size=76 if k<=34 else (4 if k==35 else 1)
        self.blocks=self.visits=0
        start_at = int(os.getenv("BF_FIRST_DIGIT", "1"))
        assert 1 <= start_at <= 76 and (start_at == 1 or k >= 36)
        last = int(os.getenv("BF_LAST_DIGIT", "76"))
        assert start_at <= last <= 76 and (last == 76 or k >= 36)
        second = int(os.getenv("BF_SECOND_START", "1"))
        finish = int(os.getenv("BF_SECOND_END", "121"))
        assert 1 <= second <= finish <= 121
        assert (second, finish) == (1, 121) or (k >= 36 and start_at == last)
        jobs = range(start_at, last+1, size)
        if k >= 36 and os.getenv("BF_DESCEND") == "1":
            jobs = reversed(jobs)
        for a in jobs:
            before = monotonic()
            width = int(os.getenv("BF_SPLIT","121"))
            assert 1<=width<=121
            for b in range(second, finish+1, width):
                top = min(finish, b+width-1)
                depth = max(depth, self.group(k, [(a, min(76, a+size-1)), (b, top)]))
                if monotonic()-self.last > 30:
                    print("completed batch", k, a, b, top,depth,self.blocks,self.visits,flush=True)
                    self.last = monotonic()
            sleep(0.3*(monotonic()-before))
            if k >= 36:
                print("first digit done" if (second, finish) == (1, 121) else "second range done",
                      a, second, finish, depth, round(monotonic()-start, 3),self.blocks,self.visits,flush=True)
        print("Reach 220", k, depth, round(monotonic()-start, 3),
              "digits", start_at, last, "second",second,finish,self.blocks,self.visits,flush=True)



def run():
    if os.environ["BF_REACH220"]=="2":
        device=Device()
        try:
            verify_gpu(device)
            if os.getenv('BF_POLE220')=='1':
                verify_pole_gpu(device)
        finally:
            device.close()
        return
    lo=int(os.getenv("BF_FROM","31"))
    hi=int(os.environ["BF_REACH220"])
    assert 31<=lo<=hi<=MAXK and 4*hi+2<160 and LIMIT*121<2**32
    assert 2*77**3>899972
    stop=monotonic()+float(os.getenv("BF_SEC","300"))
    device=Device()
    try:
        walk=Walk(device,stop)
        for k in range(lo,hi+1):
            walk.run(k)
        print("Completed reach 220",lo,hi)
    finally:
        device.close()

def verify_gpu(device):
    """Compare the actual NVRTC state update with full-integer vectors."""
    k=38
    d,init=make_table(k)
    rng=Random(220038)
    length=1024
    code=SRC+"""
extern "C" __global__ void compare(const U *start, const U *digits, const U *data, U *out) {
    int i=blockIdx.x*256+threadIdx.x;
    int which=i/1024;
    State a={start[3*which],start[3*which+1],start[3*which+2]};
    for(int j=0;j<38;j++){
        int offset=i*38+j;
        int r=digits[offset];
        int v=0;
        State b;
        switch(which) {
"""
    for i,((p,z),n) in enumerate(zip(PRIMES,PREC)):
        code+=f"case {i}: v=price<{p},{p**n},{n},{i},{z}>(a,b,data,r,j+1,37-j);break;\n"
    code+="""
        }
        out[4*offset]=v;
        if(v>=1000)return;
        out[4*offset+1]=b.x;
        out[4*offset+2]=b.y;
        out[4*offset+3]=b.code;
        a=b;
    }
}
"""
    kernel=device.build(code,'compare')
    def put(a):
        ptr=device.alloc(4*len(a))
        device.call("cuMemcpyHtoD_v2",ptr,a.tobytes(),C.c_size_t(4*len(a)))
        return ptr
    tests=array('I')
    for p,z in PRIMES:
        # Include alternating high and light digits, cheap poles, and
        # a random mix of both. Build some inputs requesting repeated gains.
        for i in range(length):
            a,b=1,-1
            for j in range(k):
                r=rng.randint(1,MAXR)
                if i%4==0 and j%4<2:
                    r=rng.randint(1,MAXR//p)*p
                if i%4==1:
                    if a%p:
                        u=(-N//p*b*pow(a,-1,p))%p or p
                        r=p*u if p*u<=MAXR else p
                    else:
                        opt=[n for n in range(1,MAXR+1) if n%p and (a*n+N*b)%(p*p)==0]
                        if opt:r=rng.choice(opt)
                if i%4==2:
                    r=(11,33,11,1,2,3,4,5,17,17,13,13,13,13,13)[j%15]
                tests.append(r)
                a,b=r*a+N*b,N*a
                while a%p==b%p==0:
                    a//=p
                    b//=p
    out=device.alloc(16*len(tests))
    device.launch(kernel,(4*length//256,1,1),[put(array('I',init)),put(tests),put(d),out])
    copy=(U*(4*len(tests)))()
    device.call("cuMemcpyDtoH_v2",copy,out,C.c_size_t(16*len(tests)))
    table=fees()
    for i,((p,z),n) in enumerate(zip(PRIMES,PREC)):
        layers=costs(p,table[p],k)
        ncheck=lost=0
        for b in range(length):
            x,y,c=1,-1,0
            for j in range(k):
                offset=(i*length+b)*k+j
                r=tests[offset]
                x,y=r*x+N*y,N*x
                while x%p==y%p==0:
                    x//=p
                    y//=p
                    c+=1
                bound=layers[k-j-1].get((z+j+1-c,ray(x,y,p)),INF)
                val,a,t,packed=copy[4*offset:4*offset+4]
                ncheck+=1
                assert val<=bound
                if val==INF:break
                assert val==packed%1024
                if packed>>30:
                    lost+=1
                    continue
                assert val==bound and (packed>>16)==c
                modulus=p**(n-((packed>>10)%64))
                assert modulus>=p and (a-x)%modulus==(t-y)%modulus==0
        print("GPU comparisons",p,ncheck,lost,flush=True)
    print("Completed GPU controls",flush=True)

def verify_pole_gpu(device):
    import pole220
    table=pole220.build(fees())
    data,_=make_table(39)
    def put(a):
        ptr=device.alloc(len(a)*a.itemsize)
        device.call("cuMemcpyHtoD_v2",ptr,a.tobytes(),C.c_size_t(len(a)*a.itemsize))
        return ptr
    code="#define POLE\n"+SRC+"""
extern "C" __global__ void test_pole(const U *start, const U *data,
                   const unsigned short *bounds, U *out) {
    int idx=blockIdx.x*256+threadIdx.x;
    const U *x=start+15*idx;
    Prefix p;
    for(int i=0;i<5;i++){p.x[i]=x[i];p.v[i]=x[5+i];}
    State s={x[10],x[11],x[12]<<16};
    out[idx]=toPole(s,p,x[13],x[14],12,24,data,bounds,0);
}
"""
    kernel=device.build(code,'test_pole')
    rng=Random(221501)
    tests=array('I')
    expected=[]
    for i in range(32768):
        q=1+i%140
        a=i%4
        r=rng.randint(1,121)
        x=rng.randrange(1,1<<60,2)<<a
        prev=rng.getrandbits(62)<<a
        v=16*x-r*prev
        for z in (prev<<q,v<<q):
            tests.extend((z>>(32*j))%2**32 for j in range(5))
        b=rng.randint(1,10)+11*rng.randrange(1000000)
        c=rng.randrange(11**8)
        d=rng.randrange(14)
        tests.extend([b,c,d,r,q])
        y=(N//4)**2*prev
        h=(y>>a)*pow(x>>a,-1,8192)%8192
        u=c*pow(b,-1,11)%11
        expected.append(table[((a*8192+h)*11+u)*14+d])
    out=device.alloc(4*len(expected))
    device.launch(kernel,(len(expected)//256,1,1),[put(tests),put(data),put(table),out])
    copy=(U*len(expected))()
    device.call("cuMemcpyDtoH_v2",copy,out,C.c_size_t(4*len(expected)))
    assert list(copy)==expected
    print("Pole GPU comparisons",len(copy),sum(v==INF for v in copy),flush=True)


def val4(n):
    return (n & -n & 15).bit_length()-1 if n&15 else 4


def parity_masks():
    # At least one run remains. bit i+2*j records parity of excess
    # sum in the next and other alternating classes respectively.
    masks=[0]*25
    for m in range(1,MAXK+1):
        for a in range(5):
            for b in range(5):
                mask=0
                for r in range(1,17):
                    d=(r-1)&1
                    if m==1:
                        if a==0 and b==val4(r+N):
                            mask|=1<<d
                        continue
                    if b!=min(4,a+val4(r)):
                        continue
                    for a1 in range(5):
                        nxt=masks[25*(m-1)+5*a1+a]
                        for i in range(4):
                            if nxt & (1<<i):
                                mask|=1<<((i//2^d)+2*(i%2))
                masks.append(mask)
    return masks


def parity_control():
    masks=parity_masks()
    assert len(masks)==25*(MAXK+1)
    modulus=1<<16
    inv=pow((N//4)**2,-1,modulus)
    total=0
    def visit(m,u,v,i,j,odd):
        nonlocal total
        assert masks[25*m+5*val4(u)+val4(v)] & (1<<(i+2*j))
        assert not v%2 or (u%2 and odd)
        total+=1
        if m>=5:return
        x=v*inv%modulus
        for r in range(1,17):
            visit(m+1,x,(16*u-r*x)%modulus,(j+r-1)%2,i,odd and r%2)
    for r in range(1,17):
        visit(1,1,(-r-N)%modulus,(r-1)%2,0,r%2)
    assert total==sum(16**i for i in range(1,6))
    print("Dyadic reverse controls",total,"ten-run table",masks[250:275],flush=True)


def projection_control():
    from arc import words,alternating
    count=cuts=oldfail=0
    for s in range(1,9):
        M=2*s
        for w in words(s,s):
            a,d,j,_=alternating(w)
            A,E=-2*a,2*s**3-6*d
            J=6*s*A-12*j
            u=t=e=z=0
            count+=1
            for i,letter in enumerate(w):
                R=M-i
                diff=A-u
                center=J-t-3*(M+i)*diff
                gap=4*R**3*(E-e)-center**2
                assert gap>=3*R*R*diff**2
                oldfail+=gap<9*R*R*diff**2
                assert 3*(diff-z*abs(z))**2<=4*(R-abs(z))*(E-e-abs(z)**3)
                cuts+=1
                sign=1 if letter=='X' else -1
                y=z+sign
                u+=z+y
                t+=3*(2*i+1)*(y+z)+sign
                e+=sign*(y**3-z**3)
                z=y
            assert (u,t,e,z)==(A,J,E,0)
    print("Projection controls",count,cuts,"old inequality failures",oldfail,flush=True)
