"""Independently match the full-import test results to the reviewed proposal.
The upstream root uses RootReduction.lean. The submitted bytes precede the
#print commands. Network-free. Never creates a public issue or request.
"""
import re,json,sys,csv,hashlib
from integration import root,inputs,digest,write,sha,tag,target,home,work,dst,reports
from batch import gate,stamp
from distribute import csvbytes
allowed={'propext','Classical.choice','Quot.sound'}

def check(k,raw,kind,stem,dep,report,want):
    path=reports/(k+'.json')
    if not path.exists():return None
    d=json.loads(path.read_bytes())
    assert [d[x] for x in ('kind','key','source','stem','status','report','expected')]==[kind,k,sha(raw),stem,0,report,want]
    assert d['wall']>0
    m=dst/(stem+'.lean')
    o=m.with_suffix('.olean')
    log=m.with_suffix('.log')
    assert o.stat().st_size and digest(o)==d['object']and digest(log)==d['log']
    assert digest(m)==d['combined']
    data=m.read_bytes()
    assert data[:len(raw)]==raw
    commands=data[len(raw):].decode('utf8')
    for s in commands.strip().splitlines():
        assert re.fullmatch(r'#print (?:axioms )?OMA\.[A-Za-z_0-9.]+',s)
    if k==root:
        assert data==(home/'RootReduction.lean').read_bytes()
        deps={}
        for name in ('Kernel218','Connect218'):
            assert digest(dst/(name+'.olean'))==digest(work/(name+'.olean'))
            deps[name]=digest(dst/(name+'.olean'))
    else:
        deps={dep:digest(reports/(dep+'.json'))}
        assert raw.startswith(('import OMAReductions.'+tag(dep)+'\n').encode())
    assert deps==d['deps']
    text=log.read_text('utf8')
    assert not re.search('error:|failed|sorry|declaration uses',text)
    assert 'theorem '+report+' : '+want+' :=' in ' '.join(text.split())
    ax=re.findall(r"^'"+re.escape(report)+r"' depends on axioms: \[([^\]]+)\]",text,re.M)
    assert ax==[d['axioms']] and set(ax[0].split(', '))<=allowed
    warnings=[l[:154]for l in text.splitlines()if 'warning:' in l]
    assert warnings==d['warnings']
    if k==root:assert len(warnings)==2 and all('<;>' in l for l in warnings)
    else:assert all(re.search(r'if_(?:pos|neg|false|true).*has been deprecated',l)for l in warnings),warnings[:2]
    return d

def audit(final=False):
    stamp('Check full import chain evidence. '+gate(2))
    modules,jobs=inputs()
    rows=[]
    for k in sorted(modules,key=lambda x:(len(x),x)):
        kind,raw=modules[k]
        ns='OMA.'+tag(k)
        hs=re.findall(r'^def (H\d+) : Prop :=',raw.decode(),re.M)
        if k==root:dep=None;expected='W 3 15 = 218'
        else:
            parent=k.rsplit('.',1)[0]
            dep=parent.rsplit('.',1)[0]
            expected=target(parent)
        want=' → '.join([ns+'.'+h for h in hs]+[expected])
        d=check(k,raw,kind,'OMAReductions/'+tag(k),dep,ns+'.main',want)
        assert d
        rows.append(d)
    for case,(k,raw,sec) in jobs.items():
        dep=k.rsplit('.',1)[0]
        assert 'def '+k.split('.')[-1]+' : Prop :=' in modules[dep][1].decode()
        assert raw.count(('theorem OMA.solution : '+target(k)+' :=').encode())==1
        d=check('Case'+case,raw,'proof','Case'+case,dep,'OMA.solution',target(k))
        if d:rows.append(d)
    proof=[d for d in rows if d['kind']=='proof']
    assert len(rows)==41+len(proof)
    stamp(f'Integrated evidence: {len(proof)}/42 submitted proofs, 14 submitted reductions, 27 merged parents. {sum(d["wall"] for d in proof):.2f}s proof checks, {sum(d["wall"]>1800 for d in proof)} over 1800s, {max([0]+[d["peak"]for d in proof])} bytes peak working set.')
    if not final:return
    assert len(proof)==42
    table=csvbytes(['Kind','Local label','Original source SHA-256','Checked declaration','Type','Axioms','Wall seconds','Peak working set','Warnings','Combined source SHA-256','Object SHA-256','Report SHA-256'],
                   [[d['kind'],d['key'],d['source'],d['report'],d['expected'],d['axioms'],d['wall'],d['peak'],len(d['warnings']),d['combined'],d['object'],d['log']]for d in rows])
    write(home/'integration.tsv',table)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    try:audit(sys.argv[1:]==['--final'])
    except Exception as exc:
        stamp('Import audit interruption '+type(exc).__name__+' '+str(exc)[:190])
        raise
