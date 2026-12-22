"""Recheck the submitted files with complete parent reduction modules.
Run in the local 4.36.0 Mathlib environment with one child at a time.
No requests to GitHub or the site. Reviewed upstream sources are pinned.
"""
import json,os,re,csv,sys,zipfile,hashlib,time
from pathlib import Path
import lean
from batch import gate,stamp,digest,home,deadline
work=lean.p
dst=work/'integration'
reports=dst/'reports'
lean.p=dst
search=os.environ['LEAN_PATH'].split(os.pathsep)
assert search[0]==str(work)
os.environ['LEAN_PATH']=os.pathsep.join([str(dst),*search[1:]])
root='Green14.W_3_15.R1'
def write(f,b):
    f.parent.mkdir(exist_ok=True,parents=True)
    if f.exists():assert f.read_bytes()==b,f
    else:f.write_bytes(b)
def sha(s):return hashlib.sha256(s).hexdigest()
def tag(k):return 'R_'+k.replace('.','_')
def target(k):
    rid,h=k.rsplit('.',1)
    return 'OMA.'+tag(rid)+'.'+h
def inputs():
    parents=home/'parents.json'
    assert digest(parents)=='87253e4b5bb678d49d151ccb0d6e1833b5aaad07a872fa30d9618fc9c5778b83'
    review=json.loads(parents.read_bytes())
    modules={}
    jobs={}
    for k,d in review['files'].items():
        raw=(dst/'upstream'/(k+'.lean')).read_bytes()
        assert sha(raw)==d['sha']
        assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==d['git']
        if k==root:
            raw=(home/'RootReduction.lean').read_bytes()
            assert sha(raw)=='fdefb97c81e6e7ade91553dc7731a51a47967fdcd8ca9bfb2c9704a03a8920c6'
        modules[k]=('upstream',raw)
    assert len(modules)==27
    name='Green14-route23-stage1'
    table=list(csv.reader((home.parent/(name+'.tsv')).read_text('utf8').splitlines(),delimiter='\t'))[1:]
    with zipfile.ZipFile(work.parent/'bundles'/(name+'.zip'))as z:
        assert sorted(z.namelist())==sorted(r[2]for r in table)
        for case,_,path,size,h,sec,*_ in table:
            s=z.read(path)
            assert len(s)==int(size)<=524288 and sha(s)==h
            k=path.split('/')[1][:-5]
            if path.startswith('proofs/'):
                jobs[case]=(k,s,float(sec))
            else:
                assert path.startswith('reductions/')and k not in modules
                modules[k]=('submitted',s)
    assert len(modules)==41 and len(jobs)==42
    return modules,jobs
def audited(key,stem,kind,src,extra,dependency,report,expected):
    f=dst/(stem+'.lean')
    obj=f.with_suffix('.olean')
    log=f.with_suffix('.log')
    rec=reports/(key+'.json')
    if dependency is None:
        deps={n:digest(dst/(n+'.olean'))for n in ('Kernel218','Connect218')}
    else:
        depfile=reports/(dependency+'.json')
        dep=json.loads(depfile.read_bytes())
        assert dep['status']==0 and dep['object']==digest(dst/(dep['stem']+'.olean'))
        deps={dependency:digest(depfile)}
    write(f,src+extra.encode('utf8'))
    data=dict(key=key,stem=stem,kind=kind,source=sha(src),combined=digest(f),deps=deps,report=report,expected=expected)
    if rec.is_file():
        d=json.loads(rec.read_bytes())
        assert all(d[k]==v for k,v in data.items())
        assert d['status']==0 and d['object']==digest(obj) and d['log']==digest(log)
        return
    span=2400 if kind=='proof' else 480
    stamp(f'Integration check {kind} {key}, {gate(15)}.')
    status,wall,peak=lean.check(stem,span)
    assert status==0 and obj.stat().st_size,key
    msg=log.read_text('utf8')
    assert not re.search('sorry|failed|error:|declaration uses',msg),key
    names=re.findall(r"^'"+re.escape(report)+r"' depends on axioms: \[([^\]]+)\]",msg,re.M)
    assert len(names)==1 and set(names[0].split(', '))<={'propext','Classical.choice','Quot.sound'},(key,names)
    out=' '.join(msg.split())
    assert 'theorem '+report+' : '+expected+' :=' in out,(key,expected,out[-340:])
    warnings=[line[:154]for line in msg.splitlines()if 'warning:'in line]
    data.update(warnings=warnings,status=0,object=digest(obj),log=digest(log),wall=round(wall,3),
                peak=peak,axioms=names[0])
    write(rec,(json.dumps(data,indent=1,sort_keys=True)+'\n').encode())
    stamp(f'Integration accepted {key}, exact type, {names[0]}, {len(warnings)} warnings, {wall:.2f}s, peak {peak} bytes.')
def main(args):
    modules,jobs=inputs()
    reports.mkdir(exist_ok=True)
    for n in ('Kernel218','Connect218'):
        for ext in ('lean','olean'):
            filename=n+'.'+ext
            if ext=='lean':assert (home/filename).read_bytes()==(work/filename).read_bytes()
            write(dst/filename,(work/filename).read_bytes())
    for k in sorted(modules,key=lambda x:(len(x),x)):
        kind,src=modules[k]
        ns='OMA.'+tag(k)
        text=src.decode('utf8')
        assert 'namespace '+ns+'\n'in text
        hs=re.findall(r'^def (H\d) : Prop :=',text,re.M)
        assert 2<=len(hs)<=4 and hs==['H'+str(i+1)for i in range(len(hs))]
        if k==root:
            dep=None
            tail='W 3 15 = 218'
            extra=''
        else:
            parent,number=k.rsplit('.',1)
            dep=parent.rsplit('.',1)[0]
            tail=target(parent)
            assert text.startswith('import OMAReductions.'+tag(dep)+'\n')
            extra='\n'+''.join('#print '+ns+'.'+h+'\n' for h in hs)+'#print '+ns+'.main\n#print axioms '+ns+'.main\n'
        want=' → '.join([ns+'.'+h for h in hs]+[tail])
        audited(k,'OMAReductions/'+tag(k),kind,src,extra,dep,ns+'.main',want)
    stamp('Full parent chain accepted for 27 upstream and 14 submitted reductions, pinned local definitions.')
    if args==['parents']:return
    for case in args or sorted(jobs,key=lambda k:jobs[k][2]):
        k,src,_=jobs[case]
        dep=k.rsplit('.',1)[0]
        assert src.startswith(('import OMAReductions.'+tag(dep)+'\n').encode())
        assert src.count(('theorem OMA.solution : '+target(k)+' :=').encode())==1
        extra='\n#print '+target(k)+'\n#print OMA.solution\n#print axioms OMA.solution\n'
        audited('Case'+case,'Case'+case,'proof',src,extra,dep,'OMA.solution',target(k))
    stamp('Integration proof checks complete for requested jobs.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    try:main(sys.argv[1:])
    except Exception as exc:
        stamp('Integration tooling or check interruption '+type(exc).__name__+' '+str(exc)[:205])
        raise
