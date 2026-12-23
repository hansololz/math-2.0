"""Diagonal quotient slices of the saved successor map.
Check projection estimates, low density and pairwise growth biases.
"""
from compress import C,U,P,S,Device,sys,perf_counter,data
from collections import Counter

source=r"""
extern "C" __global__ void slice_stats(unsigned *f,unsigned *out,unsigned n,unsigned q){
    unsigned d=threadIdx.x+blockIdx.x*blockDim.x;
    unsigned M=(1u<<n)-1,h=1u<<(n-q);
    if(d>=h)return;
    unsigned x=f[M-d], y=f[M-(d+h)];
    unsigned a=x>>n,b=y>>n;
    unsigned bad=(x<=y || (x&M)>d || (y&M)>d+h || ((M-d)&x) || ((M-d-h)&y));
    unsigned cat=(a>=q)+(b>=q)*2u+(a>q)*4u+(b>q)*8u;
    // When the projected quotient is q, both candidate remainders are below h.
    if(a==q && b==q && (y&M)>=h)bad++;
    if(bad)atomicAdd(out+16,1);
    if(b==q && (y&M)==d+h)atomicAdd(out+17,1);
    if(a==q && (x&M)==d)atomicAdd(out+18,1);
    atomicAdd(out+cat,1);
}
"""
def cpu(f,n,q):
    M=(1<<n)-1
    H=1<<(n-q)
    t=[0]*19
    for i in range(H):
        x=f[M-i]
        y=f[M-i-H]
        a=x>>n
        b=y>>n
        t[(a>=q)+2*(b>=q)+4*(a>q)+8*(b>q)]+=1
        assert x>y and (x&(M-i))==(y&(M-i-H))==0
        t[17]+=int(y==(q<<n)+i+H)
        t[18]+=int(x==(q<<n)+i)
    return t

def run(end):
    assert 1<=end<=27
    start=perf_counter()
    f=data(end)
    device=Device()
    try:
        fn=device.build(source,'slice_stats')
        src=device.alloc(4<<end)
        out=device.alloc(4*19)
        device.call('cuMemcpyHtoD_v2',src,P(f.buffer_info()[0]),S(4<<end))
        for n in range(1,end+1):
            W=[];low=(1,0);odd=(1,0);slash=[];quarter=[];double=[]
            for q in range(1,n+1):
                H=1<<(n-q)
                buf=(U*19)()
                device.call('cuMemsetD32_v2',out,U(0),S(19))
                device.launch(fn,((H+255)//256,1,1),[src,out,U(n),U(q)])
                device.call('cuMemcpyDtoH_v2',C.byref(buf),out,S(19*4))
                assert not buf[16] and sum(buf[:16])==H and not any(buf[i] for i in set(range(16))-{0,1,3,5,7,15})
                if n<=15 or H<=128:assert list(buf)==cpu(f,n,q)
                w=buf[1]+2*buf[3]+buf[5]+2*(buf[7]+buf[15])
                d=buf[5]+buf[7]+buf[15]
                c=buf[1]+2*buf[3]
                assert w<=2*d+c and w+buf[5]==2*d+c
                if W:assert W[-1][1]==w
                W.append((w,d))
                print('slice',n,q,2*H,w,d,c,buf[5],buf[17],buf[18])
                low=min(low,(w/(2*H),q))
                if q%2:odd=min(odd,(w/(2*H),q))
                if q<n and w>3*d:slash.append(q)
                if 2*w<H:quarter.append(q)
                if q>2 and W[-3][0]>4*w:double.append(q-2)
            print('summary',n,'min',low,'odd',odd,'below1/4',quarter,'drops',slash,'two-step',double,flush=True)
            assert perf_counter()-start < 240
    finally:
        device.close()

if __name__=='__main__':run(int(sys.argv[1]))
