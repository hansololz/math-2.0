"""Replay a closure of exported Lean declarations with the bundled checker.
Use compiled local objects. Limit process commit, running time and export size.
"""
from batch import stamp,gate,digest,p,home,deadline
from pathlib import Path
import sys,json,re,os,shutil,psutil,time,subprocess,hashlib
def checked(cmd,folder,out,err,cap,limit,mem):
    start=time.monotonic()
    span=min(limit,deadline-time.time()-200)
    assert span>30
    rss=priv=0
    with out.open('wb')as stdout,err.open('wb')as stderr:
        proc=psutil.Popen(cmd,cwd=p,stdout=stdout,stderr=stderr)
        try:
            while proc.poll() is None:
                try:
                    info=proc.memory_info()
                    priv=max(priv,info.private)
                    rss=max(rss,info.peak_wset)
                    if time.monotonic()-start>span or priv>mem*2**30 or out.stat().st_size>cap*2**20:
                        raise TimeoutError((cmd[0],priv,rss,out.stat().st_size))
                    proc.wait(timeout=0.4)
                except psutil.NoSuchProcess:break
                except psutil.TimeoutExpired:pass
        finally:
            if proc.poll() is None:proc.kill()
            code=proc.wait()
    if code or err.stat().st_size:
        print(err.read_text('utf8','replace')[:390],flush=True)
    assert code==0 and not err.stat().st_size,(code,err)
    data=dict(status=code,rss=rss,commit=priv,wall=round(time.monotonic()-start,3),bytes=out.stat().st_size)
    print(Path(cmd[0]).name,data,flush=True)
    return data

def run(mod,keys):
    params=[mod]+keys
    assert all(re.fullmatch('[A-Za-z0-9_.]+',x)for x in params) and keys
    folder=p/'exports'
    folder.mkdir(exist_ok=True)
    bin_dir=Path(shutil.which('lean')).parent
    os.environ['RAYON_NUM_THREADS']='1'
    os.environ['OMP_NUM_THREADS']='1'
    txt=folder/(mod+'.ndjson')
    report=folder/(mod+'.accepted.json')
    log=folder/(mod+'.log')
    err=folder/(mod+'.err')
    exe=bin_dir/'leanexport.exe'
    alt=bin_dir/'leanchecker-paranoid.exe'
    assert exe.exists() and alt.exists()
    big=mod in ['GreenFourteen','ViaPrefix','Finite217']
    lib=big or mod in ['Connect218','Count217']
    mem=17 if big else 13 if lib else 5
    state=gate(mem+2)
    stamp(f'Export {mod} '+','.join(keys)+' for closure replay. '+state)
    assert not report.exists()
    hashes={f.name:digest(f) for f in [exe,alt,p/(mod+'.olean'),p/(mod+'.lean')]}
    x=checked([str(exe),mod,'--',*keys],folder,txt,err,2400 if big else 350,1500 if big else 400,mem)
    from export_audit import evidence
    audit=evidence(txt,keys)
    checksum=audit['sha']
    header=audit['meta']
    state=gate(mem+2)
    stamp(f'Export {mod} ready, {x["bytes"]} bytes. Replay in fresh kernel. '+state)
    y=checked([str(alt),'--from-export',str(txt)],folder,log,err,2,2800 if big else 680,mem)
    line=log.read_text('utf8').strip()
    print(line[:225],flush=True)
    assert line=='Lean default kernel accepts the solution',line[:190]
    report.write_text(json.dumps(dict(module=mod,keys=keys,hashes=hashes,meta=header,
        sha=checksum,export=x,check=y,output=line,axioms=audit['axioms'],proofs=audit['proofs']),sort_keys=True,indent=2)+'\n','utf8',newline='\n')
    stamp(f'Export replay passed {mod}, {x["wall"]}s export, {y["wall"]}s check. SHA-256 {checksum}.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    try:run(sys.argv[1],sys.argv[2:])
    except Exception as exc:
        stamp('Export tool interruption '+type(exc).__name__+' '+str(exc)[:205])
        raise
