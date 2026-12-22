"""Rebuild the exact dead ends selected by alternatives.py, then generate Lean."""
from array import array
import sys,ctypes as c
from generate import temp,inputs,build
from time import perf_counter
def compact(i,two=False,root=temp):
    orig=root/f'base{i}.bin'
    new=temp/f'case{i}.bin'
    data=(orig if orig.exists() else new).read_bytes()
    if not orig.exists():orig.write_bytes(data)
    j,ns,h,body,pairs,r,b=inputs(i)
    colors=bytes(1 if x in r else 2 if x in b else 0 for x in range(218))
    info=array("i",(root/f'node{i}.dat').read_bytes())
    width=4 if two else 1
    res=(root/f'options{i}_{width}.dat').read_bytes()
    if two:res=memoryview(res).cast('I')
    n=len(info)//3
    assert n*224==len(res) and data.count(255)==n+1
    k=0
    decisions=bytearray()
    while k<n:
        opts=res[k*224:(k+1)*224]
        old=data[info[3*k]]
        assert old<218
        if two and any(opts):
            best=100000
            bestcode=None
            for p,z in enumerate(opts):
                if not z:continue
                r0,b0=(z&255)-1,((z>>8)&255)-1
                size=1+(r0>=0)+(b0>=0)
                if size>info[3*k+2]-k:continue
                rank=(z>>25)&63
                cost=(z>>16)&511
                score=5000*size+rank*3+cost*4+5*(p>108)
                if score<best:
                    best=score
                    bestcode=bytes(x for x in (p,r0,b0) if x>=0)
            if bestcode:
                decisions.extend(bestcode)
                k=info[3*k+2]
            else:
                decisions.append(old)
                k+=1
        elif any(opts):
            p=min((p for p,x in enumerate(opts) if x),key=lambda p:opts[p]*6+abs(2*p-217))
            decisions.append(p)
            k=info[3*k+2]
        else:
            decisions.append(old)
            k+=1
    print('decisions',n,len(decisions),flush=True)
    arr=c.create_string_buffer(2*len(data))
    db=c.create_string_buffer((218*218+1590)*32+218*25*8)
    dll=c.CDLL(str(temp/'alternatives.dll'))
    n=dll.rebuild(colors,bytes(decisions),len(decisions),arr,len(arr),db)
    assert n>0,n
    data=arr.raw[:n]
    print('leaves',data.count(255),'forced',data.count(254),flush=True)
    trace=temp/f'trace{i}.dat'
    if trace.exists() and new.read_bytes()!=data:
        backup=temp/f'priortrace{i}_{trace.stat().st_mtime_ns}.dat'
        trace.rename(backup)
    new.write_bytes(data)
    build(i,localfile=temp/f'test{i}.lean',destination=temp/'small')
if __name__=='__main__':compact(int(sys.argv[1]),'two' in sys.argv,temp/sys.argv[3] if len(sys.argv)>3 else temp)
