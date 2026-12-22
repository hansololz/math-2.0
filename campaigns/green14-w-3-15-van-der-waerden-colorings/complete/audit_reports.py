"""Re-check hashes, exact statement fields and proof dependencies in the local case reports.
This never treats a search tree, trial build or open reduction as a proved root.
"""
from pathlib import Path
import sys,re,json,hashlib,itertools,os
from mirror import cases,work
from batch import paths,done,digest,expected
home=Path(__file__).resolve().parent
labels=cases(4)

def printed_state(text,name):
    # The printer uses numeric literals for the fields and the selected cell.
    start=text.index('theorem '+name+' : ')
    # In deep case paths Lean wraps even the first field assignment
    # ("candidates :=" followed by a newline). Require the end of the
    # state expression before splitting the theorem from its proof.
    sig,_=re.split(r'(?<=[)}])\s*:=\s*\n',text[start:].split(' Closed',1)[1],maxsplit=1)
    sig=' '.join(sig.split())
    assert '...' not in sig and '⋯' not in sig
    g=re.search(r'\{\s*candidates := (\d+),\s*reflected := 0,\s*doubled := 0,\s*evenHalf := 0,\s*oddHalf := 0\s*\}',sig)
    assert g,(name,sig[:800])
    steps=re.findall(r'\b(choose|erase)\b',sig[:g.start()])[::-1]
    cells=list(map(int,re.findall(r'\d+',sig[g.end():])))
    assert len(cells)==len(steps)
    return int(g[1]),list(zip(steps,cells))

def stated_state(expr):
    init=int(re.search(r'⟨(0x[0-9a-f]+),0,0,0,0⟩',expr)[1],16)
    steps=re.findall(r'\b(choose|erase)\b',expr)[::-1]
    cells=list(map(int,re.findall(r' (\d+)\)',expr)))
    assert len(cells)==len(steps)
    return init,list(zip(steps,cells))

def piece(tag,target,sha):
    src,obj,log,ok=paths(tag)
    assert done(tag,sha)
    name='W218.'+tag+('.done' if tag.startswith('P') else '')
    msg=log.read_text('utf8')
    assert printed_state(msg,name)==stated_state(target),(tag,printed_state(msg,name),stated_state(target))
    assert "'"+name+"' depends on axioms: "+expected in msg
    return json.loads(ok.read_bytes())

def inspect(k,require=True):
    f=work/(k+'.index.json')
    if not f.exists():
        assert not require
        return
    m=json.loads(f.read_bytes())
    if k in labels:assert labels[k]==(m['red'],m['blue'])
    assert len(m['records'])>0 and m['main']=='C'+k
    mask=(1<<218)-1-sum(1<<q for q in m['blue'])
    assert stated_state(m['target'])==(mask,[('choose',v)for v in sorted(m['red'])])
    t=0
    leaves=0
    n=0
    peak=0
    last=0
    for i,r in enumerate(m['records']):
        tag=r['tag']
        assert tag=='P'+k+'N'+str(i)
        assert last<=r['start']<r['end']<=m['stats'][3]
        last=r['end']
        assert r['sha']==digest(paths(tag)[0])
        if not paths(tag)[3].exists():
            assert not require,tag
            continue
        audit=piece(tag,r['target'],r['sha'])
        n+=1
        leaves+=r['leaves']
        t+=audit['seconds']
        peak=max(peak,audit['peak'])
    joined=paths(m['main'])[3].exists()
    assert joined or not require
    if joined:
        assert n==len(m['records']) and leaves==m['stats'][0]
        audit=piece(m['main'],m['target'],m['sha'])
        t+=audit['seconds']
        peak=max(peak,audit['peak'])
    print(k,n,'/',len(m['records']),leaves,'/',m['stats'][0],round(t,1),'s',peak,'max bytes','joined' if joined else 'incomplete',flush=True)
    return (k,len(m['records']),m['stats'][0],m['stats'][1],m['stats'][2],n,leaves,round(t,2),peak,joined)

if __name__=='__main__':
    keys=[k for k in sys.argv[1:]if not k.startswith('-')]or list(labels)
    for k in keys:inspect(k,'--progress' not in sys.argv)
