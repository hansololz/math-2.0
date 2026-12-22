"""Run in lake env with the Windows Lean 4.36.0 Mathlib checkout and affinity 15.

'prepare' builds only the exact upstream interface and all the LOCAL splits.
'prove' uses those imports unchanged. No networking, submissions or installations.
Each invocation must use the same local Mathlib checkout.
"""
from datetime import datetime,timezone
import contextlib,hashlib,json,os,sys,re,psutil,time,subprocess,shutil
from module_check import run
from cascade import home,temp,inputs,build,tasks,emit
from controls import check_board,check_start
from replay import verify,get_tree

def sha(data):
    return hashlib.sha256(data).hexdigest()

def norm(st):
    st=re.sub(r'(\w+)\.val',r'↑\1',st)
    st=re.sub(r'∀ (\w+)( \w+)? : Fin (\d+)( → Bool)?,',lambda m:'∀ ('+m[1]+(m[2] or '')+' : Fin '+m[3]+(m[4] or '')+'),',st)
    st=st.replace('∃ d : Fin 16,','∃ d,')
    return ''.join(st.split())

def showdef(text,k):
    j,ns,h,body,*_=inputs(k)
    tag='def '+ns+'.'+h+' : Prop :='
    assert text.count(tag)==1,tag
    printed=re.split(r'\n(?:theorem |def |end |[A-Za-z_]|[\'"])',text.split(tag)[1],maxsplit=1)[0]
    expected=norm(body)
    if j.get('pathBlock'):
        # Lean omits these redundant groupings by precedence: ∧ binds
        # more tightly than ∨, and ∨ more tightly than the implication.
        prefix,suffix=expected.split('→((r(Fin.ofNat217',1)
        tests,rest=suffix.split('))→(∀(ad:Fin217)',1)
        disj='r(Fin.ofNat217'+tests.replace(')∨(','∨')
        assert all(re.fullmatch(r'r\(Fin\.ofNat217\d+\)=(?:true|false)',token)
                   for token in re.split('[∨∧]',disj))
        expected=prefix+'→'+disj+'→(∀(ad:Fin217)'+rest
    assert norm(printed)==expected,(tag,printed[-130:])

def validate_split(k,metadata):
    if metadata[k][2] and isinstance(metadata[k][2][0],list):
        from balanced import validate
        return validate(k,metadata)
    j,ns,h,body,*_=inputs(k)
    folder=home/'groups'/str(k)
    parent=json.loads((folder/'parent.json').read_bytes())
    assert all(j[key]==v for key,v in parent.items())
    children=json.loads((folder/'targets.json').read_bytes())
    assert 2<=len(children)<=4
    pre,post=body.split('(∀ a d',1)
    expected=[]
    for x,child in enumerate(children.values(),1):
        c=k*10+x
        assert c in metadata and inputs(c)[0]==child
        assert child['id']==j['id']+('.R2' if k<100 else '.R1')+'.H'+str(x)
        header,tail=child['statement'].split('(∀ a d',1)
        assert tail==post and header.startswith(pre)
        extra=header[len(pre):]
        conditions=re.findall(r'r \(Fin.ofNat 217 (\d+)\) = (true|false) →\s*',extra)
        assert ''.join(f'r (Fin.ofNat 217 {p}) = {v} →\n    ' for p,v in conditions)==extra
        if x<len(children):
            assert conditions[:-1]==expected and conditions[-1][1]=='true'
            q=conditions[-1][0]
            assert 0<int(q)<217 and q not in [p for p,v in expected]
            expected.append((q,'false'))
        else:assert conditions==expected
        path=metadata[k][2]+[int(p) if val=='true' else -int(p) for p,val in conditions]
        assert metadata[c][2]==path and metadata[c][0]==metadata[k][0]+1
    return folder,children

def configure(i):
    path=temp/f'forest{i}'
    (path/'OMAReductions').mkdir(exist_ok=True,parents=True)
    os.environ['LEAN_PATH']=str(path)+os.pathsep+os.environ['LEAN_PATH']
    os.environ['LEAN_NUM_THREADS']='1'
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    assert b'version 4.36.0' in subprocess.check_output([shutil.which('lean'),'--version'])
    return path

def guard():
    # Host and device checks also run from the launcher before each batch.
    assert psutil.virtual_memory().available>18*(1<<30)
    assert time.time()+2100<float(os.environ['FOREST_STOP'])

def sources(i):
    metadata=tasks(i)
    j,ns,h,body,*_=inputs(i)
    header=f'import Mathlib\n\nnamespace {ns}\n\ndef {h} : Prop :=\n  {body}\n\nend {ns}\n'
    yield i,j['module'],header.encode()
    for k,(level,n,prefix) in metadata.items():
        if n:continue
        folder,children=validate_split(k,metadata)
        first=children[str(k*10+1)]
        code=(folder/'reductions'/(first['reduction']+'.lean')).read_bytes()
        assert len(code)<=524288 and code.startswith(('import '+inputs(k)[0]['module']+'\n').encode())
        yield k*10+1,first['module'],code

def prepare(i):
    path=configure(i)
    metadata=tasks(i)
    audit=[]
    index={}
    for k,module,data in sources(i):
        guard()
        stem=module.replace('.','/')
        file=path/(stem+'.lean')
        emit(file,data)
        obj=path/(stem+'.olean')
        if not obj.exists():run(path,['-o',stem+'.olean',stem+'.lean'],path/f'stage{k}.log')
        index[stem]=[sha(data),sha(obj.read_bytes())]
        if k!=i:
            audit.append(f'import {module}')
    for k in metadata:
        j,ns,h,*_=inputs(k)
        audit.append(f'#print {ns}.{h}')
        if k!=i and k%10==1:
            audit.extend([f'#print {ns}.main',f'#print axioms {ns}.main'])
    (path/'Audit.lean').write_text('\n'.join(audit)+'\n',encoding='utf8')
    run(path,['Audit.lean'],path/'audit.log')
    output=(path/'audit.log').read_text('utf8')
    for k in metadata:
        showdef(output,k)
        if k==i or k%10!=1:continue
        j,ns,*_=inputs(k)
        parent,pns,ph,*_=inputs(k//10)
        children=json.loads((home/'groups'/str(k//10)/'targets.json').read_bytes())
        expected=' → '.join([ns+'.H'+str(x+1) for x in range(len(children))]+[pns+'.'+ph])
        theorem=output.split('theorem '+ns+'.main :')[1].split(':=')[0]
        assert norm(expected)==norm(theorem),(expected,theorem)
        assert "'"+ns+".main' depends on axioms: [propext]" in output,ns
    folder=home/'groups'/str(i)
    (folder/'reductions.log').write_bytes((path/'audit.log').read_bytes())
    index['audit']=sha((path/'audit.log').read_bytes())
    (path/'index.json').write_text(json.dumps(index,indent=1))
    print('Verified all split definitions, types and axiom lists for',i,flush=True)

def prove(i,keys):
    path=configure(i)
    index=json.loads((path/'index.json').read_bytes())
    assert index['audit']==sha((home/'groups'/str(i)/'reductions.log').read_bytes())
    for k,module,data in sources(i):
        stem=module.replace('.','/')
        assert index[stem]==[sha(data),sha((path/(stem+'.olean')).read_bytes())]
    check_board()
    for k in keys:
        guard()
        level,n,prefix=tasks(i)[k]
        assert n>0
        j,ns,h,body,pairs,red,blue=inputs(k)
        group=home/'groups'/str(k//10)
        report=group/'checks'/f'{k}.txt'
        assert not report.exists(),report
        raw=(temp/f'case{k}.bin').read_bytes()
        assert n==raw.count(255)
        target=temp/'small'/j['proofFile']
        if not target.exists():
            build(k,localfile=temp/f'test{k}.lean',destination=temp/'small')
        data=target.read_bytes()
        assert len(data)<=524288 and data.startswith(('import '+j['module']+'\n').encode())
        src=data.decode('utf8')
        check_start(j,src)
        counts=verify(red,blue,get_tree(src))
        assert counts[0]==n
        print('replay',k,counts,len(data),flush=True)
        inspect=f'\n#print {ns}.{h}\n#print OMA.solution\n#print axioms OMA.solution\n#check {ns}.main\n#print axioms {ns}.main\n'
        trial=path/f'Trial{k}.lean'
        trial.write_bytes(data+inspect.encode())
        log=path/f'trial{k}.log'
        timing=path/f'run{k}.txt'
        guard()
        with timing.open('w',encoding='utf8') as out,contextlib.redirect_stdout(out):
            run(path,[trial.name],log)
        text=log.read_text('utf8')
        assert 'theorem OMA.solution : '+ns+'.'+h+' :=' in text
        assert "'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]" in text
        assert "'"+ns+".main' depends on axioms: [propext]" in text
        showdef(text,k)
        sec,peak=re.search(r'\.log 0 ([0-9.]+) seconds, peak WS (\d+)',timing.read_text('utf8')).groups()
        digest=index[j['module'].replace('.','/')][0]
        dt=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
        summary=f"""{j['proofFile']}
SHA-256 {sha(data)}
Reduction SHA-256 {digest}
{dt}, Windows, Lean and Mathlib 4.36.0, exit code 0, {sec} seconds.
Exact published definition via a local interface and all local ancestors. Peak working set {peak} bytes.
Upstream Lean 4.33.1 has not been run.
Independent replay {counts[0]} terminal contradictions. Invalid first hint rejected.

"""
        report.parent.mkdir(exist_ok=True)
        (group/'proofs').mkdir(exist_ok=True)
        emit(group/j['proofFile'],data)
        emit(report,(summary+text[text.rindex('def '+ns+'.'+h+' : Prop'):]).encode())
        print('PASS',k,len(data),sec,peak,sha(data)[:12],flush=True)

if __name__=='__main__':
    i=int(sys.argv[2])
    if sys.argv[1]=='prepare':prepare(i)
    elif sys.argv[1]=='prove':prove(i,list(map(int,sys.argv[3:])))
    else:raise ValueError(sys.argv[1])
