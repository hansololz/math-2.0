"""Bounded discovery, retaining only the first candidate per divisor and row."""
from array import array
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd
from sys import argv
from time import monotonic
import ctypes as ct
import json
from factor14243 import survivors,F,D,B,CACHE,HERE,value,records,check_memory,GIB
from prime_screen import Device,U,S,idle
from stream_records import WORK

def run(limit,top,until):
    assert 1<=limit<=500 and 101<=top<=10000000
    def guard():
        check_memory(2*GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    start=monotonic()
    x=int(json.loads((HERE/'shared-23.json').read_text())['terms'][str(23*101**4)],16)
    y=int(json.loads((HERE/'adjacent-3017.json').read_text())['terms'][str(D)],16)
    assert y%F==0 and x%F!=0
    ys={m:array('I',ks) for m,ks in survivors(top)}
    refs=records('verification')
    primitive=[]
    tests=0
    hits=[]
    dest=WORK/f'factor14243-{limit}-{top}.jsonl'
    assert not dest.exists()
    assert idle()
    g=Device()
    try:
        t=monotonic()
        f=g.build((HERE/'test_witnesses.cu').read_text(encoding='ascii'),'first_hit')
        out=g.alloc(4)
        ptr={}
        for m,a in ys.items():
            assert a.itemsize==4 and len(a)>100
            ptr[m]=g.alloc(len(a)*4)
            g.call('cuMemcpyHtoD_v2',ptr[m],ct.c_void_p(a.buffer_info()[0]),S(4*len(a)))
        def test(m,e):
            g.call('cuMemsetD32_v2',out,U(top+1),S(1))
            n=len(ys[m])
            g.launch(f,((n+255)//256,1,1),[U(m),U(e),ptr[m],U(n),out])
            v=U()
            g.call('cuMemcpyDtoH_v2',ct.byref(v),out,S(4))
            return v.value
        controls=[(667,5),(24679,616961),(667,616961),(667,1162537),(24679,8030879)]
        actual=[test(m,e) for m,e in controls]
        t1=monotonic()
        assert actual==[next((k for k in ys[m] if m*pow(101,k,e)%e==1),top+1)
                        for m,e in controls]
        print('Pilot',actual,'GPU startup and transfers',t1-t,'CPU',monotonic()-t1,flush=True)
        assert monotonic()-t1>t1-t
        for i in range(limit):
            guard()
            buf=(CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(buf).hexdigest()==refs[i]['sha256']
            candidates=[]
            for e in range(i*B+1,(i+1)*B+1):
                a=value(buf,e)
                if a%F or any(e%v==0 for v in primitive):
                    continue
                primitive.append(e)
                if gcd(x,a)==1 and e%101:
                    candidates.append(e)
            del buf
            for e in candidates:
                for m in ys:
                    if gcd(e,m)>1:
                        continue
                    guard()
                    if idle():
                        k=test(m,e)
                    else:
                        k=next((v for v in ys[m] if m*pow(101,v,e)%e==1),top+1)
                    tests+=1
                    if k<=top:
                        assert m*pow(101,k,e)%e==1 and k in ys[m]
                        hits.append([m,k,e])
                        with dest.open('a',encoding='ascii') as file:
                            file.write(json.dumps(hits[-1])+'\n')
            if (i+1)%50==0:
                print(i+1,len(primitive),tests,len(hits),round(monotonic()-start,2),flush=True)
    finally:
        g.close()

if __name__=='__main__':
    assert __debug__
    run(int(argv[1]),int(argv[2]),datetime.fromisoformat(argv[3]))
