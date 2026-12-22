"""GPU pilot of short implicit subtrees, comparing all bytes with a CPU control.
Local tools only. No proof verdict is inferred from the performance measurements.
"""
import ctypes as c,sys,time,os,json,hashlib
from pathlib import Path
from batch import gate,stamp,deadline
from mirror import work
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parents[1]/'oeis-a351871-gcd-recurrence'))
from cuda_local import init,Kernel,Buffer,driver,U,check
sys.path.pop(0)
from generate import inputs
import psutil
now=time.perf_counter
def data_of(key):
    if key.startswith('x'):
        info=json.loads((work/(key+'.index.json')).read_bytes())
        data=(work/(key+'.bin')).read_bytes()
        assert hashlib.sha256(data).hexdigest()==info['input']
        red,blue=info['red'],info['blue']
    else:
        i=int(key)
        j,_,_,_,pairs,red,blue=inputs(i)
        data=(work.parent/f'case{i}.bin').read_bytes()
    return red,blue,data

def run(key,full):
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    state=gate(3)
    assert float(state.split('free ')[1].split(' GiB')[0].split('/')[2])>=5
    stamp(f'Implicit-split cost pilot on {key}, full={full}. {state}.')
    red,blue,data=data_of(key)
    colors=bytes(1 if x in red else 2 if x in blue else 0 for x in range(218))
    count=data.count(255)-1
    assert 32<count<=1800000 and len(data)<10500000
    dbbytes=(218*218+1590)*32+218*25*8
    records=c.create_string_buffer(count*296)
    meta=(c.c_int*(3*count))()
    table=c.create_string_buffer(dbbytes)
    dll=c.CDLL(str(work/'implicit.dll'))
    dll.estimate.argtypes=[c.c_void_p,c.c_void_p,U,c.c_void_p,U,c.c_void_p]
    t=now()
    ret=dll.extract(colors,data,len(data),table,records,count,meta)
    print('extract',ret,count,round(now()-t,3),flush=True)
    assert ret==count and meta[2]==count
    ranks=c.create_string_buffer(count)
    assert dll.center_codes(records,U(count),meta,data,ranks)==0
    (work/(key+'.ranks')).write_bytes(ranks.raw)
    if key=='43111':
        from replay import verify
        control=bytearray()
        def trace(free,p):
            if p<109:i=((free>>(4*(p+1)))&((1<<(4*(108-p)))-1)).bit_count()
            else:i=109+((free>>(4*109))&((1<<(4*(p-109)))-1)).bit_count()
            control.append(i)
        verify(red,blue,bytes(b for b in data if b<218),trace)
        assert control==ranks.raw
        stamp(f'Central ranks match independent Python replay on {count} split points.')
    init()
    text=(home/'implicit.c').read_text('ascii').replace('#include "../alternatives.c"',(home.parent/'alternatives.c').read_text('ascii'))
    kernel=Kernel(text,'estimate')
    cap=8192
    charts=Buffer(dbbytes//8)
    tasks=Buffer(cap*37)
    info=Buffer(cap*3//2)
    output=Buffer(3*cap)
    def gpu(base,n):
        assert n<=cap and base+n<=count
        c.memmove(tasks.data,c.addressof(records)+base*296,n*296)
        c.memmove(info.data,c.addressof(meta)+base*12,n*12)
        tasks.send();info.send()
        kernel.run((n*3+127)//128,128,charts.address,tasks.address,n,info.address,base,output.address)
        check(driver.cuMemcpyDtoH_v2(output.data,U(output.address),U(n*24)))
        return c.string_at(output.data,n*24)
    def cpu(base,n):
        b=c.create_string_buffer(n*24)
        dll.estimate(table,c.addressof(records)+base*296,n,c.addressof(meta)+base*12,base,b)
        return b.raw
    n=min(count,cap)
    t=now()
    sample=cpu(0,n)
    ts=now()-t
    t=now()
    c.memmove(charts.data,table,dbbytes);charts.send()
    buf=gpu(0,n)
    tg=now()-t
    assert buf==sample
    stamp(f'Automatic splits {key} CPU/GPU all bytes agree on {3*n} alternatives, CPU {ts:.4f}s versus GPU {tg:.4f}s incl transfers.')
    if not full:return
    selected=gpu if tg<ts else cpu
    parts=[buf]
    for k in range(n,count,cap):
        if time.time()>deadline-600:raise TimeoutError('budget')
        if k%(16*cap)==0:
            state=gate(2)
            assert float(state.split('free ')[1].split(' GiB')[0].split('/')[2])>=5
        vals=selected(k,min(count-k,cap))
        if selected==gpu:
            assert vals[:24*16]==cpu(k,min(16,count-k))
            time.sleep(.02)
        parts.append(vals)
    code=b''.join(parts)
    assert len(code)==count*24
    (work/(key+'.costs')).write_bytes(code)
    (work/(key+'.nodes')).write_bytes(bytes(meta))
    (work/(key+'.dp.json')).write_text(json.dumps({suffix:hashlib.sha256((work/(key+suffix)).read_bytes()).hexdigest()for suffix in ['.nodes','.ranks','.costs']}|{'input':hashlib.sha256(data).hexdigest()},sort_keys=True)+'\n','utf8')
    stamp(f'{key} {selected.__name__} {count} nodes x 3 modes, costs generated in {now()-t:.3f}s. Control at every batch.')
if __name__=='__main__':
    try:
        for key in sys.argv[1:]:
            if key.startswith('--'):continue
            if key.startswith('g'):
                groups=json.loads((home.parent/'groups'/key[1:3]/'stages.json').read_bytes())
                keys=[k for k,v in groups.items() if k.startswith(key[1:]) and v[1]]
                assert keys and '--full' in sys.argv
            else:keys=[key]
            for name in keys:
                done=work/(name+'.dp.json')
                if done.exists():
                    hashes=json.loads(done.read_bytes())
                    assert hashes.pop('input')==hashlib.sha256(data_of(name)[2]).hexdigest()
                    for suffix,h in hashes.items():
                        assert hashlib.sha256((work/(name+suffix)).read_bytes()).hexdigest()==h
                    continue
                run(name,'--full' in sys.argv)
    except Exception as e:
        stamp('Implicit pilot tool error: '+str(e)[:220])
        raise
