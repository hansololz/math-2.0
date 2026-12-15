"""Run rectangular batches. If a thread reports excessive work, discard
all partial results for its input pair and rescan the entire pair with
extra independent progressions. Revisited pairs are batched on the GPU.
"""
import ctypes as C
from time import monotonic
import struct
from band_cuda import U,Q


def prepare(src,lanes,step,depth,use_tail):
    if use_tail:
        i=src.index('extern "C"')
        j=src.index('    L a1=')
        # Include the inserted geometry test for the first letter.
        j=src.index('Z x0=',i,j)
        guard='if(++work>3000000U){atomicOr(o+1,2U);return;}'
        src=src.replace('atomicOr(o+1,1U)','atomicOr(fail,1U)').replace('atomicAdd(o,1U)','atomicAdd(out,1U)')
        for ii in range(1,7):
            src=src.replace(f'o[{ii+1}+6*slot]',f'out[{ii}+6*slot]')
        src=src.replace('blockIdx.z%split4','layer%t4').replace('split4*step4','t4*step4')
        src=src.replace('blockIdx.z/split4','layer/t4').replace('(gridDim.z/split4)','t5')
        src=src.replace(f'(threadIdx.x%{lanes})*step3','shift*step3').replace(f'r3+={lanes}*step3','r3+=jump*step3')
        core=src[j:].replace('U work=0;','')
        sig='typedef U I;'
        head=src[:i]
    else:
        i=src.index('extern "C"')
        j=src.index('    I work=0;',i)+len('    I work=0;')
        guard='if(++work>guard){atomicOr(fail+1+blockIdx.y*(right-left+1)+r2-left,1U);atomicOr(fail,2U);return;}'
        src=src.replace(f'd3*(threadIdx.x%{lanes})','d3*shift').replace(f'r3+=d3*{lanes}','r3+=d3*jump')
        src=src.replace('blockIdx.z%t4','layer%t4').replace('blockIdx.z/t4','layer/t4')
        core=src[j:]
        sig='typedef I U;'
        head=src[:i]
    assert core.count(guard)==depth-2
    assert 'blockIdx.z' not in core and 'threadIdx.x' not in core and 'shift' in core and 'jump' in core
    core=core.replace(guard,'if(++work>guard){atomicOr(fail+1+index,1U);atomicOr(fail,2U);return;}')
    return head+sig+r"""
extern "C" __global__ void table(I first,I left,I right,I *out,I *fail,I t3,I t4,I t5,I guard,I *keys,I count){
""" + f"""
    const {'U' if use_tail else 'J'} s=SUBTOTAL;
    I col=(blockIdx.x*blockDim.x+threadIdx.x)/{lanes}U;
    if(col>=count)return;
    I index=blockIdx.y*count+col;
    I r1=first?first+blockIdx.y*{step}U:keys[2*col];
    I r2=first?left+col:keys[2*col+1];
    if(r2>s-DIGITS)return;
    I shift=threadIdx.x%{lanes}+{lanes}*(blockIdx.z%t3);
    I jump={lanes}*t3;
    I layer=blockIdx.z/t3;
    I work=0;
""" +core


class Table:
    MAX=1100000
    def __init__(self,dev,code,lanes,step,s,k,depth,use_tail=False):
        src=prepare(code,lanes,step,depth,use_tail).replace('SUBTOTAL',str(s)).replace('DIGITS',str((k-2)//2))
        self.dev=dev
        self.fn=dev.build(src,'table')
        self.lanes=lanes
        self.step=step
        self.depth=depth
        self.buf=dev.alloc(4*(1+self.MAX*depth))
        self.flags=dev.alloc(4*2000001)
        self.keys=dev.alloc(4*4000000)
        self.levels=[(1,1,1,4096),(1,8,2,12000),(4,32,4,24000),
                     (4,64,16,68000),(4,128,64,250000),(8,128,32,2000000)]
        self.retries=[0]*len(self.levels)
    def emit(self,a,num,l,r,stop,level=0,pending=None):
        if monotonic()>stop:raise TimeoutError((a,num,l,r,level))
        t3,t4,t5,guard=self.levels[level]
        dev=self.dev
        step,depth=self.step,self.depth
        buf,flags,keys=self.buf,self.flags,self.keys
        if pending:
            width=len(pending)
            rows=1
            data=(U*(width*2))(*(v for pair in pending for v in pair))
            dev.call('cuMemcpyHtoD_v2',keys,data,C.c_size_t(8*width))
        else:
            width=r-l+1
            rows=num
        pairs=width*rows
        assert 1<=pairs<=2000000 and rows<=65535 and t3*t4*t5<=65535
        dev.call('cuMemsetD32_v2',buf,0,C.c_size_t(1))
        dev.call('cuMemsetD32_v2',flags,0,C.c_size_t(pairs+1))
        dev.launch(self.fn,((width*self.lanes+255)//256,rows,t3*t4*t5),
                   [U(0 if pending else a),U(l),U(r),buf,flags,U(t3),U(t4),U(t5),U(guard),keys,U(width)])
        size,bad=U(),U()
        dev.call('cuMemcpyDtoH_v2',C.byref(size),buf,C.c_size_t(4))
        dev.call('cuMemcpyDtoH_v2',C.byref(bad),flags,C.c_size_t(4))
        count,err=size.value,bad.value
        assert err<4,(a,num,l,r,level,err)
        if err&1:
            if pending and len(pending)>1:
                mid=len(pending)//2
                yield from self.emit(a,num,l,r,stop,level,pending[:mid])
                yield from self.emit(a,num,l,r,stop,level,pending[mid:])
            elif not pending and num>1:
                mid=num//2
                yield from self.emit(a,mid,l,r,stop)
                yield from self.emit(a+step*mid,num-mid,l,r,stop)
            elif not pending and l<r:
                mid=(l+r)//2
                yield from self.emit(a,num,l,mid,stop)
                yield from self.emit(a,num,mid+1,r,stop)
            else:raise OverflowError((a,num,l,r,level,pending))
            return
        assert count<=self.MAX
        redo=set()
        if err&2:
            bits=(U*pairs)()
            dev.call('cuMemcpyDtoH_v2',bits,Q(flags.value+4),C.c_size_t(pairs*4))
            for j,value in enumerate(bits):
                if value:
                    p=pending[j] if pending else (a+step*(j//width),l+j%width)
                    redo.add(p)
            assert redo and level+1<len(self.levels),(a,num,l,r,level,len(redo),min(redo) if redo else None)
        if count:
            data=(U*(depth*count))()
            dev.call('cuMemcpyDtoH_v2',data,Q(buf.value+4),C.c_size_t(count*depth*4))
            for w in struct.iter_unpack('='+depth*'I',data):
                assert a<=w[0]<a+step*num and (w[0]-a)%step==0 and l<=w[1]<=r
                if w[:2] not in redo:yield w
        if redo:
            retry=sorted(redo)
            self.retries[level+1]+=len(retry)
            u,v,w,_=self.levels[level+1]
            batch=max(1,20000000//(u*v*w*self.lanes))
            for j in range(0,len(retry),batch):
                yield from self.emit(a,num,l,r,stop,level+1,retry[j:j+batch])

def main():
    import os
    from pathlib import Path
    from channels import get_rows,choice,kernel,processor,Device
    from tail_depth import build,B,z,check,cuts,valid,s as subtotal
    mode=os.environ['BF_TABLE']
    assert mode in ('tail','channels') and __debug__
    k=int(os.environ['BF_LENGTH'])
    b=int(os.getenv('BF_CASE','7644'))
    assert k in (11,12)
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','300'))
    base=Path(__file__).parent
    rows=get_rows(base/'meet-12-220-100000.jsonl',12,220,100000)
    assert rows==get_rows(base/'hash-12-220-100000.jsonl',12,220,100000)
    [(bb,s,lo,hi,Z)]=[item for item in rows if item[0]==b and item[2]<=k<=item[3]]
    sg,dep,lanes,strength=choice(b,s,k)
    lanes=int(os.getenv('BF_LANES',str(lanes)))
    assert 1<=lanes<=256 and 256%lanes==0
    if mode=='tail':
        assert b==B and subtotal==s and z==dict(Z)
        step=1
        dep=6
        strength=1
        prog=build(k,lanes)
    else:
        dep=int(os.getenv('BF_DEPTH_TO',str(dep)))
        strength=int(os.getenv('BF_GATE',str(strength)))
        assert 3<=dep<=8 and 0<=strength<=2
        prog,step=kernel(b,s,k,dict(Z),sg,dep,lanes,strength)
    orig=(-sg*b*(b+1))%step or step
    first=int(os.getenv('BF_FROM','1'))
    last=int(os.getenv('BF_TO',str(s//2)))
    up=int(os.getenv('BF_UPTO',str(s)))
    budget=int(os.getenv('BF_CHUNK','150000'))
    assert 1<=first<=last<=s//2 and 1<=up<=s and 1<=budget<=2000000
    d=cuts(b,k,dict(Z),sg)[:dep]
    dev=Device()
    try:
        table=Table(dev,prog,lanes,step,s,k,dep,mode=='tail')
        lim=(2,500) if (b,k)==(7644,11) else ((1,5) if b==7644 else (orig+2*step,100))
        _,control=processor(b,s,k,dict(Z),sg,dep,stop,rect=lim,strength=strength)
        test=sorted(table.emit(orig,1+(lim[0]-orig)//step,1,lim[1],stop))
        assert control==test,(len(control),len(test))
        print('Control',mode,b,s,k,dep,lanes,step,strength,lim,len(test),flush=True)
        a=first+(orig-first)%step
        def show(iterator):
            for w in iterator:
                print('Word',w,flush=True)
                yield w
        cnt=[0]*k
        before=tm=monotonic()
        while a<=last:
            num=min(65535,1+(last-a)//step,max(1,budget//up))
            result=table.emit(a,num,1,up,stop)
            if os.getenv('BF_PRINT'):result=show(result)
            if mode=='tail':
                _,here,_=check(B,s,k,z,sg,d,stop,words=result)
            else:
                here,_=processor(b,s,k,dict(Z),sg,dep,stop,stream=result,strength=strength)
            cnt=[x+y for x,y in zip(cnt,here)]
            a+=step*num
            if monotonic()-before>20:
                before=monotonic()
                print('Progress',b,k,a-step,cnt[dep:],table.retries,round(before-tm,2),flush=True)
        print('Completed table',mode,b,s,k,sg,dep,first,last,up,cnt[dep:],table.retries,round(monotonic()-tm,3),flush=True)
    finally:dev.close()
