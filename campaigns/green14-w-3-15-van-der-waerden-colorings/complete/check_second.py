"""Rebuild local parent interface, exact Stage 1 and all new modules in dependency order."""
import second as gen
from second import work,stage,inputs,write,parent_info,gate,stamp,digest
from lean import check,deadline
import os,json,re,time,sys
from pathlib import Path
logs=stage/'reports'
logs.mkdir(exist_ok=True)
(work/'OMAReductions').mkdir(exist_ok=True)
groups=gen.home.parent/'groups'
allowed={'propext','Classical.choice','Quot.sound'}
def load(f):return json.loads(f.read_bytes())
def test(tag,stem,source,extra,report,expected,parents,limit):
    f=work/(stem+'.lean')
    write(f,source+extra)
    o=f.with_suffix('.olean')
    dest=logs/(tag+'.json')
    log=f.with_suffix('.log')
    deps={t:digest(logs/(t+'.json'))for t in parents}
    if dest.exists():
        old=load(dest)
        assert digest(f)==old['source'] and digest(o)==old['olean'] and digest(log)==old['log']
        assert old['tag']==tag and old['deps']==deps and old['status']==0
        return
    state=gate(11)
    stamp(f'Check {tag}, local Mathlib 4.36.0, limit {limit}s. {state}.')
    status,elapsed,peak=check(stem,limit)
    assert status==0 and o.stat().st_size>0,tag
    msg=log.read_text('utf8')
    assert not re.search(r'sorry|error:|failed|declaration uses',msg),tag
    if report:
        ax=re.findall(r"^'"+re.escape(report)+r"' depends on axioms: \[([^\]]+)\]",msg,re.M)
        assert len(ax)==1 and set(ax[0].split(', '))<=allowed,(tag,msg[-200:])
        printed=' '.join(msg.split())
        assert 'theorem '+report+' : '+expected+' :=' in printed,(tag,expected,printed[:300])
    else:
        ax=[]
        assert 'def '+expected+' : Prop :=' in msg
    warnings=[s[:160]for s in msg.splitlines() if 'warning:' in s]
    d=dict(tag=tag,stem=stem,source=digest(f),olean=digest(o),log=digest(log),deps=deps,
           status=status,report=report,expected=expected,axioms=ax,seconds=round(elapsed,3),peak=peak,warnings=warnings)
    write(dest,json.dumps(d,indent=1,sort_keys=True)+'\n')
    stamp(f'{tag} exact statement, {ax}, {len(warnings)} warnings, peak {peak} bytes, {elapsed:.2f}s.')
def base(prefix):
    i=int(prefix)
    j,ns,h,prop,*_=inputs(i)
    stem=j['module'].replace('.','/')
    code=f'import Mathlib\n\nnamespace {ns}\n\ndef {h} : Prop :=\n  {prop}\n\nend {ns}\n'
    old=work.parent/('forest'+prefix)/(stem+'.lean')
    assert code.split()==old.read_text('utf8').split()
    target=ns+'.'+h
    test('Base'+prefix,stem,code,f'\n#print {target}\n',None,target,[],230)
    source=(groups/prefix/'reductions'/(j['id']+'.R2.lean')).read_text('utf8')
    par='OMA.R_'+(j['id']+'.R2').replace('.','_')
    assert 'namespace '+par in source
    lines=re.findall(r'(?m)^def (H\d+) : Prop :=',source)
    main=par+'.main'
    stem='OMAReductions/'+par[4:]
    expected=' → '.join([par+'.'+h for h in lines]+[target])
    test('Parent'+prefix,stem,source,f'\n#print {main}\n#print axioms {main}\n',main,expected,['Base'+prefix],240)
def reduction(code):
    if not (logs/('Parent'+code[:2]+'.json')).exists():base(code[:2])
    i,info,j,parent,h,prop,body,pairs,paths,prefix=parent_info(code)
    children=load(stage/('group'+code+'.json'))
    rid=j['id']+'.R1'
    source=(stage/'reductions'/(rid+'.lean')).read_text('utf8')
    par='OMA.R_'+rid.replace('.','_')
    main=par+'.main'
    stem='OMAReductions/'+par[4:]
    assert source.startswith("import "+j['module']+'\n')
    expected=' → '.join([par+'.H'+str(child['k'])for child in children]+[parent+'.'+h])
    extra='\n'+''.join('#print '+par+'.H'+str(child['k'])+'\n'for child in children)
    test('Reduce'+code,stem,source,extra+f'#print {main}\n#print axioms {main}\n',main,expected,['Parent'+code[:2]],260)

def solution(key):
    code=key[:3]
    if not (logs/('Reduce'+code+'.json')).exists():reduction(code)
    child=load(stage/('group'+code+'.json'))[int(key[3])-1]
    par='OMA.'+child['module'].split('.')[1]
    name='H'+str(child['k'])
    target=par+'.'+name
    source=(stage/'proofs'/(child['id']+'.lean')).read_text('utf8')
    assert source.startswith("import "+child['module']+'\n')
    assert source.count('theorem OMA.solution : '+target+' := Compact218.finish')==1
    declared=(stage/'reductions'/(child['reduction']+'.lean')).read_text('utf8').split('def '+name+' : Prop :=')[1].split('\n\n')[0]
    assert declared.split()==child['statement'].split()
    test('Proof'+key,'Submit'+key,source,f'\n#print {target}\n#print OMA.solution\n#print axioms OMA.solution\n','OMA.solution',target,['Reduce'+code],1790)
if __name__=='__main__':
    try:
        for k in sys.argv[1:]:
            if len(k)==2:base(k)
            elif len(k)==3:reduction(k)
            elif len(k)==4:solution(k)
            else:raise ValueError(k)
    except Exception as e:
        stamp('Second batch tool or verification interruption: '+str(e)[:300])
        raise
