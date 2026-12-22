"""Local audit only. Build a single follow-up ZIP after all checks pass."""
from second import *
from gen_second import codes
from check_second import logs,load,allowed
import zipfile
from pathlib import Path
here=Path(__file__).resolve().parent
deny=r'\b(sorry|admit|axiom|native_decide|ofReduceBool|ofReduceNat|run_tac|unsafe|implemented_by|extern|partial|opaque|elab|meta)\b|^\s*#'
def check_log(tag,parents,source,report,expected,post):
    f=logs/(tag+'.json')
    if not f.exists():return None
    d=load(f)
    stem=work/d['stem']
    assert d['status']==0 and d['tag']==tag
    assert d['deps']=={k:digest(logs/(k+'.json'))for k in parents}
    for ext,key in [('lean','source'),('log','log'),('olean','olean')]:
        file=Path(str(stem)+'.'+ext)
        assert file.stat().st_size and digest(file)==d[key],tag
    assert d['report']==report and d['expected']==expected
    if source is not None:
        assert Path(str(stem)+'.lean').read_bytes()==source+(post+'\n#print '+report+'\n#print axioms '+report+'\n').encode('utf8')
    msg=Path(str(stem)+'.log').read_text('utf8')
    assert not re.search(r'sorry|error:|failed|declaration uses',msg)
    if report:
        assert 'theorem '+report+' : '+expected+' :=' in ' '.join(msg.split()),tag
        ax=re.findall(r"^'"+re.escape(report)+r"' depends on axioms: \[([^\]]+)\]",msg,re.M)
        assert len(ax)==1 and ax==d['axioms'] and set(ax[0].split(', '))<=allowed
    else:
        assert 'def '+expected+' : Prop :=' in msg
    warnings=[s[:160]for s in msg.splitlines() if 'warning:' in s]
    assert warnings==d['warnings']
    assert all('has been deprecated' in s and ('if_true' in s or 'if_false' in s)for s in warnings),warnings
    return d

def audit(final=False,*,review=False):
    stamp('Audit 74-file candidate, final='+str(final)+', '+gate(2))
    checked=played=nodes=leaves=units=0
    package={}
    paths_seen=set()
    data=[]
    def read(folder,name,parent):
        path=folder+'/'+name+'.lean'
        src=(stage/path).read_bytes()
        assert 0<len(src)<=524288 and b'\r' not in src
        txt=src.decode('utf8')
        assert re.findall(r'^import (.*)$',txt,re.M)==[parent]
        assert not re.search(deny,txt,re.M),re.search(deny,txt,re.M)
        assert path not in package
        package[path]=src
        return src
    for prefix in ['42','43','44','45']:
        j,ns,h,prop,*_=inputs(int(prefix))
        target=ns+'.'+h
        interface=f'import Mathlib\n\nnamespace {ns}\n\ndef {h} : Prop :=\n  {prop}\n\nend {ns}\n\n#print {target}\n'
        head=check_log('Base'+prefix,[],None,None,target,'')
        assert head and (work/(head['stem']+'.lean')).read_bytes()==interface.encode('utf8')
        rid=j['id']+'.R2'
        src=(here.parent/'groups'/prefix/'reductions'/(rid+'.lean')).read_bytes()
        par='OMA.R_'+rid.replace('.','_')
        hs=re.findall('(?m)^def (H\\d+) : Prop :=',src.decode())
        expected=' → '.join([par+'.'+v for v in hs]+[target])
        assert check_log('Parent'+prefix,['Base'+prefix],src,par+'.main',expected,'')
    for code in codes:
        i,info,j,parent,h,prop,body,pairs,paths,prefix=parent_info(code)
        children=load(stage/('group'+code+'.json'))
        rid=j['id']+'.R1'
        src=read('reductions',rid,j['module'])
        par='OMA.R_'+rid.replace('.','_')
        assert [c['paths']for c in children]==blocks(code)
        names=[par+'.H'+str(a+1) for a in range(len(children))]
        expected=' → '.join(names+[parent+'.'+h])
        job=check_log('Reduce'+code,['Parent'+code[:2]],src,par+'.main',expected,
               ''.join('\n#print '+name for name in names))
        assert job
        data.append((job,'reductions/'+rid+'.lean',None))
        for a,c in enumerate(children,1):
            key=code+str(a)
            target=names[a-1]
            name='H'+str(a)
            assert c['id']==rid+'.'+name and c['k']==a and c['reduction']==rid
            assert c['module']=='OMAReductions.'+par[4:]
            prop=src.decode().split('def '+name+' : Prop :=')[1].split('\n\n')[0]
            assert prop.split()==c['statement'].split()==step(body,[paths[k]for k in c['paths']]).split()
            assert not paths_seen.intersection(c['paths'])
            paths_seen.update(c['paths'])
            proof=read('proofs',c['id'],c['module'])
            assert proof.decode().count('theorem OMA.solution : '+target+' := Compact218.finish')==1
            job=check_log('Proof'+key,['Reduce'+code],proof,'OMA.solution',target,'\n#print '+target)
            checked+=bool(job)
            bundle=load(stage/('Bundle'+key+'.json'))
            assert bundle['bytes']==len(proof) and bundle['parts']==c['paths'] and bundle['target']==c['id']
            f=stage/'replay2'/(key+'.json')
            r=None
            if f.exists():
                r=load(f)
                assert r['key']==key and r['id']==c['id'] and r['sha']==digest(stage/'proofs'/(c['id']+'.lean'))
                assert r['checker']==digest(here/'replay_second.py')
                assert sorted(r['parts'])==sorted(c['paths'])
                parts=r['parts'].values()
                assert all(v['leaves']==v['auto']+v['explicit']+v['forks']+1 for v in parts)
                n=sum(v['units']+2*v['leaves']-1 for v in parts)
                extra=sum(v['forced_forks']for v in parts)
                assert n==bundle['nodes']+extra,(key,n,bundle['nodes'],extra)
                leaves+=sum(t['leaves']for t in parts)
                units+=sum(t['units']for t in parts)
                nodes+=n
                played+=1
            data.append((job,'proofs/'+c['id']+'.lean',r))
    assert len(package)==len(data)==74 and len(paths_seen)==144
    assert set(package)=={f.relative_to(stage).as_posix() for f in stage.glob('*/*.lean')}
    stamp(f'Candidate source and dependency comparison passed. 15 reductions, {checked}/59 proofs checked in Lean, {played}/59 replayed. {nodes} replayed nodes, {leaves} conflicts, {units} forced moves.')
    if not final:return
    assert checked==played==59
    # --review produces the same audited bytes outside any publication queue.
    outdir=work/'review74' if review else work.parent/'bundles'
    outdir.mkdir(exist_ok=True)
    dest=outdir/'Green14-followup74.zip'
    if not dest.exists():
        tmp=dest.with_suffix('.partial')
        with zipfile.ZipFile(tmp,'w')as z:
            for path,v in sorted(package.items()):
                z.writestr(zipfile.ZipInfo(path),v,compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
        tmp.rename(dest)
    with zipfile.ZipFile(dest) as z:
        assert sorted(z.namelist())==sorted(package)
        for path,v in package.items():assert z.read(path)==v
    table=['Archive path\tBytes\tSHA-256\tDeclaration\tType\tAxioms\tSeconds\tPeak bytes\tWarnings\tContradictions\tForced moves\tCompilation log SHA-256']
    for d,path,r in data:
        totals=[sum(t[k] for t in r['parts'].values())for k in ['leaves','units']] if r else ['','']
        table.append('\t'.join(map(str,[path,len(package[path]),digest(stage/path),d['report'],d['expected'],d['axioms'][0],d['seconds'],d['peak'],len(d['warnings']),*totals,d['log']])))
    write((outdir if review else here)/'followup74.tsv','\n'.join(table)+'\n')
    stamp(f'ZIP readback {dest.name}, {dest.stat().st_size} bytes, SHA-256 {digest(dest)}, largest module {max(map(len,package.values()))} bytes. All local. No site checks implied.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    args=sys.argv[1:]
    if args not in ([],['--final'],['--review']):raise SystemExit('Use --review for a private archive, --final for the shared archive.')
    try:audit(bool(args),review=args==['--review'])
    except Exception as exc:
        stamp('Candidate file audit interruption '+type(exc).__name__+' '+str(exc)[:160])
        raise
