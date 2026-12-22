"""Check compiled modules with a second invocation of the installed kernel.
Run through lake env in the matching .local/mathlib. Never use --fresh on
the Mathlib root. --fresh on a small Init module is a separate optional test.
"""
from batch import stamp,gate,digest,p,home,deadline
import csv,sys,json,time,subprocess,shutil,psutil,re,os
from pathlib import Path
os.environ['RAYON_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
def manifest(path):
    return {row['module']:row['SHA256'] for row in csv.DictReader(path.read_text('utf8').splitlines(),delimiter='\t')}
def filecheck(name,sha):
    assert re.fullmatch('[a-zA-Z0-9_]+',name)
    f=p/(name+'.lean')
    obj=f.with_suffix('.olean')
    assert digest(f)==sha and obj.stat().st_size>0
    assert not Path(str(obj)+'.private').exists() and not Path(str(obj)+'.server').exists()
    h=digest(obj)
    done=f.with_suffix('.ok.json')
    if done.exists():
        j=json.loads(done.read_bytes())
        assert j['status']==0 and j['olean']==h
    return h
def runner(tool,label,keys,shas,limit):
    assert tool in ['leanchecker','lean4lean','replayFromImports']
    direct=tool=='replayFromImports'
    driver=home/'ReplayOne.lean'
    exe=Path(shutil.which('lean'))
    if not direct:exe=exe.with_name(tool+'.exe')
    assert exe.exists(),exe
    rev=digest(exe)
    if direct:rev+=':'+digest(driver)+':'+digest(exe.parent.parent/'lib'/'lean'/'LeanChecker.olean')
    output=p/'replay'/tool
    output.mkdir(parents=True,exist_ok=True)
    def check(name):
        sha=shas[name]
        h=filecheck(name,sha)
        out=output/(name+'.txt')
        meta=out.with_suffix('.json')
        if meta.exists():
            d=json.loads(meta.read_bytes())
            assert (d['status'],d['source'],d['olean'],d['tool'],d['exe'],d['output'])==(0,sha,h,tool,rev,digest(out))
            return None
        if name in ('Connect218','GreenFourteen','ViaPrefix','Count217','Finite217'):
            stamp(f'{tool} Mathlib module {name}, {gate(16)}.')
        span=min(limit,deadline-time.time()-120)
        assert span>40
        t=time.monotonic()
        peak=0
        command=[str(exe),'-j1',str(driver)] if direct else [str(exe),'-v',name]
        env=dict(os.environ,GREEN14_REPLAY_MODULE=name)
        with out.open('wb')as log:
            job=psutil.Popen(command,cwd=p,env=env,stdout=log,stderr=subprocess.STDOUT)
            try:
                while job.poll() is None:
                    try:
                        peak=max(peak,job.memory_info().peak_wset)
                        if time.monotonic()-t>span or peak>9*2**30 or job.memory_info().private>15*2**30:
                            raise TimeoutError(name)
                        job.wait(timeout=1)
                    except psutil.NoSuchProcess:break
                    except psutil.TimeoutExpired:pass
            finally:
                if job.poll() is None:job.kill()
                code=job.wait()
        sec=round(time.monotonic()-t,3)
        msg=out.read_text('utf8','replace').strip()
        print(tool,name,code,sec,peak,msg[:172],flush=True)
        assert code==0 and msg=='replaying '+name,(name,code,msg[:220])
        assert filecheck(name,sha)==h
        d=dict(name=name,tool=tool,exe=rev,status=code,seconds=sec,peak=peak,source=sha,olean=h,output=digest(out))
        meta.write_text(json.dumps(d,sort_keys=True)+'\n','utf8',newline='\n')
        return d
    n=0
    sec=0
    when=0
    for name in keys:
        if time.monotonic()>when:
            stamp(f'{tool} {label}, {n} new accepted, next {name}. {gate(10)}.')
            when=time.monotonic()+240
        r=check(name)
        if r:
            n+=1
            sec+=r['seconds']
    stamp(f'{tool} {label} passed, {len(keys)} modules, {n} new in {sec:.2f}s.')
def main(argv):
    tool,tag,*args=argv
    rows=manifest(home/'sources.tsv')
    if tag.startswith('prefix'):
        rows=manifest(home/'sources217.tsv')
    if tag in ('directRange','prefixRange'):
        i,j=map(int,args)
        assert 0<=i<j<=len(rows)
        keys=list(rows)[i:j]
        label=f'{tag} [{i},{j})'
        limit=1100
    elif tag in ('direct','prefix'):
        start,k=map(int,args)
        assert 0<=start<k<=4
        keys=list(rows)[start::k]
        label=f'{tag} {start}/{k}'
        limit=1100
    else:
        assert tag in ('pilot','prefix_pilot')
        limit=int(args[0])
        keys=args[1:]
        assert keys
        label=tag+' '+','.join(keys)
    runner(tool,label,keys,rows,limit)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions')
    try:main(sys.argv[1:])
    except Exception as exc:
        stamp('Compiled module replay tool interruption '+type(exc).__name__+' '+str(exc)[:200])
        raise
