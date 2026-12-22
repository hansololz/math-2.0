"""One exact CPU search per reflection class. This only discovers proof hints.
A valid coloring of 218 cells can be reversed. Examine mirrored pairs in a
fixed order. At the first disagreement choose the orientation with left red.
Until that marker, pairs agree. The all-equal residual cases allow either.
"""
import sys,itertools,time,hashlib,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from check import temp,visit
from datetime import datetime,timezone
import psutil
work=temp/'full24'
work.mkdir(exist_ok=True)
limit=datetime(2026,12,23,5,48,44,tzinfo=timezone.utc).timestamp()

def valid(red):
    return not any(2*y-x in red for x in red for y in red if y>x)

def cases(depth):
    cases={}
    def go(p,r,b):
        if not valid(r):return
        if len(p)==depth:
            cases['T'+p]=(r,b)
            return
        x=108-len(p)
        y=217-x
        if valid(r+[x]):cases['L'+p]=(r+[x],b+[y])
        go(p+'1',r+[x,y],b)
        go(p+'0',r,b+[x,y])
    go('',[],[])
    return cases

def compute(name,red,blue,cap,ratio=23,bias=12):
    assert valid(red) and not set(red)&set(blue)
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    assert time.time()<limit-1350
    assert psutil.virtual_memory().available > 9*2**30
    fn=work/(name+'.bin')
    assert not fn.exists()
    t=time.monotonic()
    result=visit(red,blue,ratio,bias,cap,'full24/'+name)
    if result<0:
        raise RuntimeError((name,result))
    a=fn.read_bytes()
    assert result==len(a)
    s=dict(red=red,blue=blue,length=len(a),leaves=a.count(255),forced=a.count(254),
        sha256=hashlib.sha256(a).hexdigest(),seconds=time.monotonic()-t,ratio=ratio,bias=bias)
    assert 2*s['leaves']-1+s['forced']==len(a)
    fn.with_suffix('.json').write_text(json.dumps(s)+'\n','utf8')
    return s

if __name__=='__main__':
    depth,cap=map(int,sys.argv[1:3])
    for k in sys.argv[3:]:
        r,b=cases(depth)[k]
        print(k,r,b,flush=True)
        compute(k,r,b,cap)
