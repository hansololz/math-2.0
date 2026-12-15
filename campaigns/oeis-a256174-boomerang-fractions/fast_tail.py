"""Six cuts at 7644/12 with cached inverses, progressions and one look-ahead."""
from math import gcd,prod
from time import monotonic
import ctypes as C
import os
from channels import PRE,processor
from tail_depth import B,z,s,N,build,cuts,check,valid
from reschedule import Table
from band_cuda import Device,U

def seven():
    # Intersect the possible next digit with each prime-power cut.
    powers={7:(2,6),13:(1,3),2:(13,17),5:(3,5),11:(7,9)}
    d=cuts(B,12,z,-1)
    for j in [6,7]:
        assert prod(p**a[j-6] for p,a in powers.items())==prod(d[:j])
    code="""
    if(gate){
        T rem7=s-r1-r3-r5-2;
        T c7=0,d7=1;
    """
    for p,(i,j) in powers.items():
        m=p**j
        den=p**i
        assert m<2**32
        c=N**2%m
        code+=f"""
        {{
            T u=1,v=({N}ULL-r1)%{m}ULL;
        """
        for idx in range(2,7):
            code+=f"""    {{
                T w=({c}ULL*u%{m}ULL+{m}ULL-r{idx}*v%{m}ULL)%{m}ULL;
                u=v; v=w;
            }}
"""
        code+=f"""
            T b={c}ULL*u%{m}ULL;
            if(b%{den}ULL||v%{den}ULL){{ atomicOr(fail,4U);return; }}
            if(!intersect<{m//den}ULL>(c7,d7,{m//den}ULL-v/{den}ULL,b/{den}ULL))continue;
            if((c7?c7:d7)>rem7)continue;
        }}
"""
    return code+'    }\n'


def inverse_data():
    out=[]
    for m in (22,1936,9680,48400):
        for x in range(m):
            g=gcd(x,m)
            d=m//g
            i=pow(x//g,-1,d)
            assert 0<=i<65536 and 0<d<65536 and (x*i-g)%m==0
            out.append((i<<16)|d)
    return out


def optimize(src):
    assert 'const U s=5302;' in src
    i=src.index('template<U d,int sg>')
    j=src.index('__device__ __forceinline__ Z au',i)
    code=r"""
template<U m,U off> __device__ __forceinline__ U fast(const U *keys,L x,L y,U &step){
    U item=keys[off+x%m];
    U d=item&65535U;
    U coef=item>>16;
    U g=m/d;
    U v=y%m;
    if(v%g)return 0;
    step=d;
    U start=(coef*(v/g))%d;
    return start?start:d;
}
"""
    src=PRE+src[:i]+code+src[j:]
    src=src.replace('I *keys,I count){','I *keys,I count,I *lookup,I gate){')
    offset=0
    for i,m in enumerate((22,1936,9680,48400),3):
        key=f'solve<{m}U,-1>(a{i-1},b{i},step{i})'
        x=f'a{i-1}' if i<6 else '(a5%48400ULL)*need'
        assert src.count(key)==1
        src=src.replace(key,f'fast<{m}U,{offset}U>(lookup,{x},b{i},step{i})')
        offset+=m
        # A failed prefix bound applies even to a cut inside a longer run.
        old=f'h{i},area{i},eng{i}))continue;'
        assert src.count(old)==1
        src=src.replace(old,old.replace('continue','break'))
    src=src.replace('U step6,f6=','U need=(q5%13==0?1U:13U)*(q5%49==0?1U:(q5%7==0?7U:49U)); U step6=0,f6=')
    src=src.replace('for(U r6=f6;', 'for(U r6=f6*need;').replace('r6+=step6','r6+=step6*need')
    src=src.replace('if(q6)continue;', 'if(q6){atomicOr(fail,4U);return;}\n'+seven())
    return src


class Cached(Device):
    def build(self,src,name):
        assert name=='table'
        data=inverse_data()
        values=(U*len(data))(*data)
        self.lookup=self.alloc(4*len(data))
        self.call('cuMemcpyHtoD_v2',self.lookup,values,C.c_size_t(4*len(data)))
        self.gate=0
        return super().build(optimize(src),name)
    def launch(self,fn,grid,args):
        return super().launch(fn,grid,args+[self.lookup,U(self.gate)])


def has_next(w):
    x=y=1
    for r in w:x,y=N*y-r*x,N*x
    mod=prod(cuts(B,12,z,-1)[:7])
    g=gcd(mod,x)
    if N*y%g:return False
    step=mod//g
    first=(N*y//g*pow(x//g,-1,step))%step or step
    return first<=s-sum(w[::2])-2


def main():
    assert __debug__
    stop=monotonic()+int(os.getenv('BF_SEC','300'))
    lanes=int(os.getenv('BF_LANES','64'))
    budget=int(os.getenv('BF_CHUNK','12000'))
    first=int(os.getenv('BF_FROM','1'))
    last=int(os.getenv('BF_TO',str(s//2)))
    up=int(os.getenv('BF_UPTO',str(s)))
    gate=int(os.environ['BF_FAST'])
    assert gate in (1,2) and 1<=lanes<=256 and not 256%lanes and 1<=budget<=2000000
    assert 1<=first<=last<=s//2 and 1<=up<=s
    d=cuts(B,12,z,-1)[:6]
    dev=Cached()
    try:
        table=Table(dev,build(12,lanes),lanes,1,s,12,6,True)
        lim=(1,5)
        _,control=processor(B,s,12,z,-1,6,stop,rect=lim,strength=1)
        for dev.gate in (0,1):
            ref=[w for w in control if not dev.gate or has_next(w)]
            gpu=sorted(table.emit(1,lim[0],1,lim[1],stop))
            assert ref==gpu,(dev.gate,len(ref),len(gpu))
            print('Control',dev.gate,len(gpu),flush=True)
        dev.gate=gate-1
        tm=prev=monotonic()
        counts=[0]*12
        actual=0
        div7=prod(cuts(B,12,z,-1)[:7])
        def count7(iterator):
            nonlocal actual
            for w in iterator:
                x=y=1
                for r in w:x,y=N*y-r*x,N*x
                g=gcd(div7,x)
                assert N*y%g==0
                step=div7//g
                start=(N*y//g*pow(x//g,-1,step))%step or step
                for dig in range(start,s-sum(w[::2])-1,step):
                    if valid(w+(dig,)):
                        actual+=1
                        if os.getenv('BF_PRINT'):print('Word',w+(dig,),flush=True)
                yield w
        a=first
        while a<=last:
            num=min(last-a+1,max(1,budget//up))
            stream=table.emit(a,num,1,up,stop)
            if dev.gate:stream=count7(stream)
            raw,cnt,_=check(B,s,12,z,-1,d,stop,words=stream)
            assert raw==cnt[6] and (not dev.gate or raw<=cnt[7])
            counts=[x+y for x,y in zip(counts,cnt)]
            a+=num
            if monotonic()-prev>20:
                prev=monotonic()
                print('Progress',a-1,counts[6:],actual,table.retries,round(prev-tm,3),flush=True)
        print('Completed cached',gate,first,last,up,counts[6:],actual,table.retries,round(monotonic()-tm,3),flush=True)
    finally:dev.close()
