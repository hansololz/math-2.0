"""Compare alternative last splits on the GPU against the same exact CPU control.
Use from the project root after building alternatives.dll. Supply a case number.
"""
import ctypes as c, time, sys, os
from generate import home,temp,inputs
from pathlib import Path
from collections import Counter
import psutil
assert len(psutil.Process().cpu_affinity())<=4
sys.path.insert(0,str(home.parent/'oeis-a351871-gcd-recurrence'))
from cuda_local import init,Kernel,Buffer,driver,U,check
def now():return time.perf_counter()
def run(i,full,two=False,root=temp):
    width=4 if two else 1
    j,ns,h,body,pairs,r,b=inputs(i)
    colors=bytes(1 if x in r else 2 if x in b else 0 for x in range(218))
    base=root/f'base{i}.bin'
    data=(base if base.exists() else root/f'case{i}.bin').read_bytes()
    count=data.count(255)-1
    assert 0<count<=2400000 and len(data)<30000000
    dbbytes=(218*218+1590)*32+218*25*8
    records=c.create_string_buffer(count*296)
    meta=(c.c_int*(3*count))()
    table=c.create_string_buffer(dbbytes)
    dll=c.CDLL(str(temp/'alternatives.dll'))
    t=now()
    ret=dll.extract(colors,data,len(data),table,records,count,meta)
    print('extract',ret,count,now()-t,flush=True)
    assert ret==count
    init()
    kernel=Kernel((home/'alternatives.c').read_text(),'pairs' if two else 'both')
    cap=1024 if two else 16384
    charts=Buffer(dbbytes//8)
    tasks=Buffer(cap*37)
    output=Buffer(cap*28*width)
    def gpu(base,n):
        assert n<=cap and base+n<=count
        c.memmove(tasks.data,c.addressof(records)+base*296,n*296)
        tasks.send()
        kernel.run((n*224+127)//128,128,charts.address,tasks.address,n,output.address)
        check(driver.cuMemcpyDtoH_v2(output.data,U(output.address),U(n*224*width)))
        return c.string_at(output.data,n*224*width)
    n=min(count,cap)
    cpu=c.create_string_buffer(n*224*width)
    t=now()
    (dll.testpairs if two else dll.testall)(table,records,c.c_uint64(n),cpu)
    ts=now()-t
    t=now()
    c.memmove(charts.data,table,dbbytes)
    charts.send()
    buf=gpu(0,n)
    tg=now()-t
    assert buf==cpu.raw
    print('CPU/GPU exact',n,ts,tg,'including transfers',flush=True)
    if not full:return
    if tg>=ts:
        cpu=c.create_string_buffer(count*224*width)
        (dll.testpairs if two else dll.testall)(table,records,c.c_uint64(count),cpu)
        allres=cpu.raw
    else:
        parts=[buf]
        for k in range(cap,count,cap):
            parts.append(gpu(k,min(count-k,cap)))
            if two:time.sleep(0.012)
        allres=b''.join(parts)
    print('total test time',now()-t,'s',flush=True)
    (root/f'options{i}_{width}.dat').write_bytes(allres)
    (root/f'node{i}.dat').write_bytes(bytes(meta))
    if two:return
    print('alternatives',Counter(224-allres.count(b'\0',k,k+224) for k in range(0,len(allres),224)).most_common(9))
if __name__=='__main__':
    run(int(sys.argv[1]),'full' in sys.argv,'two' in sys.argv,temp/sys.argv[4] if len(sys.argv)>4 else temp)
