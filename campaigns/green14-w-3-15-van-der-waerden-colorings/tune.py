"""One-thread local decision tree optimization. Args case, output directory tag,
min and max leaves to consider, alternative count, decision-depth stride."""
from generate import inputs,temp
import ctypes as c,sys,time
def run(i,tag,lo,hi,width,step):
    j,ns,h,body,pairs,r,b=inputs(i)
    colors=bytes(1 if x in r else 2 if x in b else 0 for x in range(218))
    out=c.create_string_buffer(7500000)
    info=(c.c_int*6)()
    assert tag.isalnum()
    root=temp/tag
    root.mkdir(exist_ok=True)
    dll=c.CDLL(str(temp/'tune.dll'))
    t=time.monotonic()
    n=dll.optimize(colors,out,len(out),info,23,12,lo,hi,width,step)
    print(i,tag,n,'leaves forced depth size improvements saved',*info,round(time.monotonic()-t,2),'s',flush=True)
    assert n>0 and n==info[0]*2-1+info[1]
    data=out.raw[:n]
    assert data.count(255)==info[0] and data.count(254)==info[1]
    (root/f'base{i}.bin').write_bytes(data)
if __name__=='__main__':run(int(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
