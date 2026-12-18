"""Look for individual missing exponents in the 101 tail table.
Candidate generation only. No coverage claim is based on missing hits.
"""
from datetime import datetime,timezone
from sys import argv
from time import monotonic
import ctypes as ct
import json

from check_tails101_orders import CASES,OUT,witnesses
from memory_guard import check_memory,GIB
from stream_records import HERE,WORK

N=1<<22


def cases(deep):
    groups=witnesses(OUT)
    items=[]
    for (m,p),tests in sorted(groups.items()):
        for k in range(CASES[m,p],101):
            if all(k%t!=r for r,t in tests):
                items.append((p,k,m))
                if deep:
                    break
    return sorted(items)


def run(mode,until):
    check_memory(GIB)
    if mode=='outer':
        from front_limit import survivors
        rows=sorted((p,k,m) for m,p,k in survivors())
    else:
        rows=cases(mode=='deep')
    if mode in ('rest','tip'):
        done={(p,k,m) for m,p,k,*_ in json.loads((WORK/'tail-hits.json').read_text())}
        rows=[r for r in rows if r not in done]
        assert len(rows)==120
    assert len(rows)>=13 and max(m for p,k,m in rows)<210000
    cap=1458200000 if mode=='tip' else 1370000000 if mode!='early' else 50000000
    if mode=='outer':
        cap=2**32-1
    from prime_screen import idle
    from band_cuda import Device,U,S
    assert idle()
    t=monotonic()
    g=Device()
    try:
        f=g.build((HERE/'tail_front.cu').read_text(encoding='ascii'),'find_tail')
        params=(U*(3*len(rows)))(*(a for row in rows for a in row))
        src=g.alloc(ct.sizeof(params))
        g.call('cuMemcpyHtoD_v2',src,params,S(ct.sizeof(params)))
        out=g.alloc(4*131073)
        def batch(lo,n):
            g.call('cuMemsetD32_v2',out,U(0),S(1))
            g.launch(f,((n+255)//256,1,1),[U(lo),U(n),U(len(rows)),src,out])
            cnt=U()
            g.call('cuMemcpyDtoH_v2',ct.byref(cnt),out,S(4))
            assert cnt.value<=65536
            buf=(U*(2*cnt.value+1))()
            g.call('cuMemcpyDtoH_v2',buf,out,S(ct.sizeof(buf)))
            pairs=[(*rows[buf[2*j+1]],buf[2*j+2]) for j in range(cnt.value)]
            assert all(lo<=e<lo+n and pow(p,k,e)*m%e==1 for p,k,m,e in pairs)
            return sorted(pairs)
        for lo in (2,cap-4095):
            t1=monotonic()
            hits=batch(lo,4096)
            t2=monotonic()
            same=sorted((p,k,m,e) for p,k,m in rows for e in range(lo,lo+4096)
                        if (m*p**k-1)%e==0)
            assert hits==same
            print('Control',lo,len(hits),'GPU+copy',round(t2-t1,5),'CPU',round(monotonic()-t2,5),flush=True)
        results=[]
        start=1370000001 if mode=='tip' else 50000001 if mode=='rest' else 2
        if mode=='outer':
            start=1458200001
        for low in range(start,cap+1,N):
            check_memory(GIB)
            if datetime.now(timezone.utc)>=until:
                raise TimeoutError
            results.extend(batch(low,min(N,cap+1-low)))
        print('Cases',len(rows),'divisors',len(results),'through',cap,
              'seconds',round(monotonic()-t,2),flush=True)
        data=json.dumps(sorted(results),separators=(',',':'))+'\n'
        dest=WORK/(f'tail-{mode}.json' if mode in ('rest','tip') else f'tail-front-{cap}.json')
        if not dest.exists():
            with dest.open('xb') as file:
                file.write(data.encode('ascii'))
        assert dest.read_text()==data
    finally:
        g.close()


if __name__=='__main__':
    assert __debug__ and argv[1] in ('early','deep','rest','tip','outer')
    run(argv[1],datetime.fromisoformat(argv[2]))
