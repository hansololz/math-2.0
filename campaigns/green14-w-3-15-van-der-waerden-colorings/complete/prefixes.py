"""A second approach to the 218 obstruction via *all* 217-cell prefixes."""
from pathlib import Path
import hashlib,json,sys,ctypes as c,time,os,itertools,subprocess
from batch import p as work,gate,stamp,deadline,digest
from lower import red_example,rows
import psutil
prefix=work/'prefix'
prefix.mkdir(exist_ok=True)
sym=c.CDLL(str(work/'prefix217.dll')).prefixes
sym.argtypes=[c.c_char_p,c.c_void_p,c.c_int,c.c_void_p,c.c_int,c.c_void_p]
N=217
def valid_red(red):
    r=set(red)
    return not any(2*y-x in r for x in r for y in r if x<y)
def cases217(depth=4):
    out={}
    def go(word,r,b):
        if not valid_red(r):return
        if len(word)==depth+1:
            out['E'+word]=r,b
            return
        i=108-len(word);j=216-i
        if valid_red(r+[i]):out['D'+word]=r+[i],b+[j]
        go(word+'0',r,b+[i,j])
        go(word+'1',r+[i,j],b)
    go('0',[],[108])
    go('1',[108],[])
    return out

def verify_solution(val,r,b):
    assert 0<val<1<<217
    red={p for p in range(217)if val>>p&1}
    assert set(r)<=red and not set(b)&red
    assert valid_red(red)
    assert all(any(a-1 in red for a in line) for line in rows(217,15))
    blockR=[d for d in range(1,109) if 217-d in red and 217-2*d in red]
    blockB=[d for d in range(1,16) if all(217-t*d not in red for t in range(1,15))]
    return blockR,blockB

def run(red,blue,cap,num):
    assert 0<cap<=180000000 and 1<=num<=100000
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    assert psutil.virtual_memory().available>11*2**30
    assert sorted(set(red+blue))==sorted(red+blue)
    assert all(0<=p<217 for p in red+blue)
    cols=bytes(1 if i in red else 2 if i in blue else 0 for i in range(N))
    data=(c.c_uint32*cap)()
    solutions=(c.c_ubyte*(32*num))()
    info=(c.c_int*5)()
    t=time.monotonic()
    result=sym(cols,data,cap,solutions,num,info)
    seconds=time.monotonic()-t
    if result<0:return result,list(info),[],None,seconds
    assert result==info[4]==2*(info[0]+info[1])-1+info[2]
    values=[int.from_bytes(bytes(solutions[k:k+32]),'little')for k in range(0,32*info[0],32)]
    assert len(set(values))==len(values)
    for x in values:
        blockers=verify_solution(x,red,blue)
        assert all(blockers),(x,blockers)
    return result,list(info),values,memoryview(data).cast('B')[:4*result],seconds

def controls():
    orig={q-1 for q in red_example()}
    reflected={216-q for q in orig}
    allcells=set(range(217))
    for r in [orig,reflected]:
        b=allcells-r
        result,st,values,tape,sec=run(list(r),list(b),2,1)
        assert result==1 and st[:3]==[1,0,0] and values==[sum(1<<x for x in r)]
        assert bytes(tape)==b'\xff'*4
        for q in [0,108,216,*sorted(r)]:
            rr=list(r-{q});bb=list(b-{q})
            _,st,v,_,_=run(rr,bb,12,2)
            assert v==values
        print('endpoint checks',verify_solution(values[0],list(r),list(b)))
    assert run([0,1,2],[],3,1)[0]==-11
    assert run([],list(range(217)),2,1)[1][:3]==[0,1,0]
    assert run([],[],1,1)[0]==-1
    print('prefix classes',len(cases217()))
    for x in [orig,reflected]:
        print([name for name,(r,b)in cases217().items()if set(r)<=x and not set(b)&x])

def search(key):
    r,b=cases217()[key]
    f=prefix/(key+'.raw')
    meta=f.with_suffix('.json')
    assert not meta.exists()
    cap=180000000 if len(r)<2 else 85000000
    n,st,vals,tape,t=run(r,b,cap,50000)
    if n<0:raise RuntimeError((key,n,st))
    m=dict(key=key,red=r,blue=b,wins=[hex(v)for v in vals],stats=st,seconds=round(t,3),
        hash=hashlib.sha256(tape).hexdigest())
    print(key,st,m['seconds'],len(vals),flush=True)
    f.write_bytes(tape)
    meta.write_text(json.dumps(m,sort_keys=True)+'\n','utf8')

def invoke(key):
    assert key in cases217()
    f=prefix/(key+'.raw')
    meta=f.with_suffix('.json')
    if meta.exists():
        m=json.loads(meta.read_bytes())
        with f.open('rb')as r:assert hashlib.file_digest(r,'sha256').hexdigest()==m['hash']
        return
    state=gate(3)
    stamp(f'217 prefix class {key} CPU search. {state}.')
    assert deadline-time.time()>1600
    subprocess.run([sys.executable,__file__,'--one',key],timeout=1260,check=True)
    m=json.loads(meta.read_bytes())
    stamp(f'217 prefix {key} closed. Stats (colorings, conflicts, forced, depth, nodes) {m["stats"]}. {m["seconds"]}s. Lean still required.')

if __name__=='__main__':
    if '--one'in sys.argv:search(sys.argv[-1])
    elif '--controls'in sys.argv:controls()
    else:
        try:
            for k in (sys.argv[1:]or list(cases217())):invoke(k)
        except Exception as e:
            stamp('Prefix search interruption '+str(e)[:220])
            raise
