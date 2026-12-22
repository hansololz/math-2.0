"""Plan the residual exact searches and package modules on a single CPU.
The search itself is sequential. It never executes the generated material.
"""
from mirror import work,cases,compute,sys,time,hashlib,json
from pack import make
from batch import gate,stamp,deadline
import subprocess,os
tasks=cases(4)
def collect(key,cap):
    assert key in tasks
    s=gate(6)
    assert deadline-time.time()>1500
    out=work/(key+'.bin')
    if out.exists():
        m=json.loads(out.with_suffix('.json').read_bytes())
        assert m['sha256']==hashlib.sha256(out.read_bytes()).hexdigest()
    else:
        stamp(f'CPU visit class {key} bounded by {cap} bytes, single worker. {s}.')
        t=time.monotonic()
        x=subprocess.run([sys.executable,str(__file__).replace('generate_all.py','mirror.py'),'4',str(cap),key],timeout=min(1250,deadline-time.time()-120))
        assert x.returncode==0,(key,x.returncode)
        m=json.loads(out.with_suffix('.json').read_bytes())
        stamp(f"{key} search {m['leaves']} leaves, {m['forced']} forced, {m['seconds']:.1f}s. SHA256 {m['sha256']}.")
    idx=work/(key+'.index.json')
    if idx.exists():
        x=json.loads(idx.read_bytes())
        assert x['input']==m['sha256'] and x['stats'][0]==m['leaves']
        return
    s=gate(6)
    t=time.monotonic()
    j=make(key)
    stamp(f"{key} {len(j['records'])} parts and {j['blocks']} blocks, depth {j['stats'][2]} in {time.monotonic()-t:.1f}s. {s}.")
if __name__=='__main__':
    try:
        for key in (sys.argv[1:] or sorted(tasks,key=lambda k:(len(tasks[k][0]),len(tasks[k][1])))):
            collect(key,120000000 if len(tasks[key][0])<=1 else 50000000)
    except Exception as e:
        stamp('Search interruption '+str(e)[:245])
        raise
