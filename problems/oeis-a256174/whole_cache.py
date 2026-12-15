"""Exact speedup for whole.py at 7644. Build and verify the entire table
for each modulus, including 30830800. No CRT or factor splitting.
"""
import ctypes as C
from band_cuda import Device,U


INIT=r"""
using U=unsigned;
using T=unsigned long long;
extern "C" __global__ void initTable(T *memo,U *error,U m,U off){
    U x=blockIdx.x*blockDim.x+threadIdx.x;
    if(x>=m)return;
    U a=x,b=m;
    int u=1,v=0;
    while(b){
        U q=a/b;
        int n=u-int(q)*v;
        u=v;v=n;
        U r=a-q*b;
        a=b;b=r;
    }
    U d=m/a;
    U c=U(u<0?u+int(d):u);
    if(m%a||x%a||c>=d||(T(x)*c+m-a)%m)atomicOr(error,1U);
    memo[off+x]=(T(c)<<32)|a;
}
"""


ADD=r"""
template<U m> FN U remSmall(Whole x){
    T r=x.a[0];
    constexpr T b=(1ULL<<32)%m;
    constexpr T b2=b*b%m,b3=b2*b%m;
    r+=b*x.a[1]+b2*x.a[2]+b3*x.a[3];
    return U(r%m);
}

template<U m,U off> FN U entry(const T *memo,Whole x,Whole y,T &period){
    T val=memo[off+remSmall<m>(x)];
    U g=U(val),a=U(val>>32);
    U z=remSmall<m>(y);
    if(z%g)return 0;
    U d=m/g;
    period=d;
    U r=m<65536?(z/g*a)%d:U((T(z/g)*a)%d);
    return r?r:d;
}
"""


class Indexed(Device):
    def build(self,src,name):
        assert name=='table' and 'const Z s=5302;' in src
        # Whole coordinate bounds in whole.main ensure that the fifth
        # limb is zero in this specialization, even before division.
        mods=(22,1936,9680,30830800)
        assert 4*max(mods)*2**32<2**64
        fn=super().build(INIT,'initTable')
        self.memo=self.alloc(8*sum(mods))
        guard=self.alloc(4)
        self.call('cuMemsetD32_v2',guard,0,C.c_size_t(1))
        at=src.index('extern "C"')
        src=src[:at]+ADD+src[at:]
        key='U *keys,U count){'
        assert src.count(key)==1
        src=src.replace(key,'U *keys,U count,const T *memo){')
        offset=0
        for i,m in enumerate(mods,3):
            super().launch(fn,((m+255)//256,1,1),[self.memo,guard,U(m),U(offset)])
            old=f'roots<{m}ULL,false>('
            assert src.count(old)==1
            src=src.replace(old,f'entry<{m}U,{offset}U>(memo,')
            offset+=m
        flag=U()
        self.call('cuMemcpyDtoH_v2',C.byref(flag),guard,C.c_size_t(4))
        assert flag.value==0
        print('Checked full residue table',offset,flush=True)
        # Retain whole.py's independent arithmetic and final Euclidean test.
        return super().build(src,name)
    def launch(self,fn,grid,args):
        super().launch(fn,grid,args+[self.memo])
