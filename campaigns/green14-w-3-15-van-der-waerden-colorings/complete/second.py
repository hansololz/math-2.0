"""Generate an alternative single follow-up batch using one level of reductions.
All paths and all Stage 1 parent declarations must match the archived ones.
The original source trees are never changed.
"""
from implicit_lean import *
from generate import inputs
from balanced import inject,atom
from batch import stamp,gate,digest
from array import array
from collections import defaultdict
import csv,sys,json,itertools,math
stage=work/'stage2'
stage.mkdir(exist_ok=True)
def write(f,code):
    f.parent.mkdir(exist_ok=True,parents=True)
    payload=code.encode('utf8')
    if f.is_file() and f.read_bytes()!=payload:
        raise RuntimeError('existing output differs: '+str(f))
    if not f.is_file():f.write_bytes(payload)

def parent_info(code):
    assert re.fullmatch('4[2345][1234]',code)
    i=int(code[:2])
    root,_,_,body,pairs,r,b=inputs(i)
    info=json.loads((home.parent/'groups'/str(i)/'stages.json').read_bytes())
    j,parent,h,prop,*_=inputs(int(code))
    assert parent=='OMA.'+j['module'].split('.')[1]
    assert j['id']==root['id']+'.R2.'+h
    f=home.parent/'groups'/str(i)/'reductions'/(j['reduction']+'.lean')
    listed=list(csv.DictReader((home.parent/'Green14-route23-stage1.tsv').read_text('utf8').splitlines(),delimiter='\t'))
    assert [row['SHA-256']for row in listed if row['Archive path']=='reductions/'+f.name]==[digest(f)]
    assert prop.split()==f.read_text('utf8').split(f'def {h} : Prop :=')[1].split('\n\n')[0].split()
    paths={k:path for k,(d,n,path)in info.items() if k.startswith(code) and n}
    assert len(paths)>=2 and len(set(map(tuple,paths.values())))==len(paths)
    for k,path in paths.items():
        assert all(0<abs(x)<217 and abs(x)not in r+b for x in path)
        assert len(set(map(abs,path)))==len(path)>=2
        ik,_,_,_,ps,rr,bb=inputs(int(k))
        assert ps==pairs+[(abs(v),'true' if v>0 else 'false')for v in path]
        assert rr==sorted(r+[v for v in path if v>0])
        assert bb==sorted(b+[-v for v in path if v<0])
    prefix=info[code][2]
    if i<44:
        assert list(paths.values())==prefix
        assert j['pathBlock']
    else:
        assert all(p[:len(prefix)]==prefix for p in paths.values())
        assert sum(1<<(217-len(p)) for p in paths.values())==1<<(217-len(prefix))
    return i,info,j,parent,h,prop,body,pairs,paths,prefix

def blocks(code):
    _,info,_,_,_,_,_,_,paths,_=parent_info(code)
    pieces=sorted(paths,key=lambda k:(-info[k][1],k))
    out=[[]for _ in range(min(4,len(paths)))]
    for k in pieces:
        part=min(out,key=lambda g:sum(info[v][1] for v in g))
        part.append(k)
    return [sorted(g)for g in out]

def step(body,paths):
    pre,post=body.split('(∀ a d',1)
    test=' ∨\n     '.join('('+' ∧ '.join(map(atom,p))+')' for p in paths)
    return pre+'('+test+') →\n    (∀ a d'+post

def reductions(code,groups):
    i,info,j,parent,h,prop,body,pairs,paths,prefix=parent_info(code)
    assert 2<=len(groups)<=4
    assert sorted(sum(groups,[]))==sorted(paths)
    rid=j['id']+'.R1'
    ns='OMA.R_'+rid.replace('.','_')
    target=parent+'.'+h
    hs=['h'+str(x) for x,_ in pairs];hs.insert(2,'gap')
    hs=' '.join(hs)
    text=f"""-- The alternatives partition the original finite tree by color tests.
-- Each alternative is discharged by a separate proof for its group.
namespace {ns}

"""
    children=[]
    for a,g in enumerate(groups,1):
        propchild=step(body,[paths[k]for k in g])
        child=dict(id=rid+'.H'+str(a),module='OMAReductions.'+ns.split('.')[1],
                   k=a,statement=propchild,reduction=rid,paths=g)
        children.append(child)
        text+=f'def H{a} : Prop :=\n  {propchild}\n\n'
    text+='theorem main : '+''.join(f'H{x} → ' for x in range(1,len(groups)+1))+target+' := by\n'
    intro=' '.join('p'+str(x) for x in range(1,len(groups)+1))
    extras='covered' if i<44 else ' '.join('q'+str(x+1) for x in range(len(prefix)))
    text+=f'  intro {intro} r {hs} {extras} noRed noBlue\n'
    def leaf(k,proof):
        a=next(i for i,g in enumerate(groups,1)if k in g)
        g=groups[a-1]
        return f'exact p{a} r {hs} '+inject(len(g),g.index(k),proof)+' noRed noBlue\n'
    def walk(path,subset,indent):
        if len(subset)==1:
            k=subset[0]
            assert paths[k]==path
            return indent+leaf(k,'⟨'+', '.join('q'+str(a+1)for a in range(len(path)))+'⟩')
        d=len(path)
        xs={abs(paths[k][d])for k in subset}
        assert len(xs)==1
        x=xs.pop()
        s=indent+f'cases q{d+1} : r (Fin.ofNat 217 {x}) with\n'
        for b,v in [('false',-x),('true',x)]:
            side=[k for k in subset if paths[k][d]==v]
            assert side
            s+=indent+'| '+b+' =>\n'+walk(path+[v],side,indent+'  ')
        return s
    if i<44:
        text+='  rcases covered with '+' | '.join('u'for k in paths)+'\n'
        for k in paths:text+='  · '+leaf(k,'u')
    else:text+=walk(prefix,list(paths),'  ')
    text+=f'\nend {ns}\n'
    source=f"import {j['module']}\n\n"+text
    assert len(source.encode())<=524288
    local=f'import Mathlib\n\nnamespace {parent}\n\ndef {h} : Prop :=\n  {prop}\n\nend {parent}\n\n'+text
    local+=f'\n#print {target}\n#print {ns}.main\n#print axioms {ns}.main\n'
    tag='Reduce'+code
    write(work/(tag+'.lean'),local)
    write(stage/'reductions'/(rid+'.lean'),source)
    write(stage/('group'+code+'.json'),json.dumps(children,ensure_ascii=False,indent=1)+'\n')
    print(code,[(child['k'],sum(info[k][1]for k in child['paths']),child['paths'])for child in children],flush=True)
    return children

def get_tape(key,mode,penalty):
    j,ns,h,prop,pairs,red,blue=inputs(int(key))
    meta=json.loads((work/(key+'.dp.json')).read_bytes())
    assert meta.pop('input')==digest(work.parent/f'case{key}.bin')
    for suffix,b in meta.items():assert b==digest(work/(key+suffix))
    st=profile(key)
    data,m,costs,n,left,right,toll=st
    assert n+1==data.count(255)
    b,factor,choices=optimise(st,[mode],penalty)
    syms=(work/(key+'.ranks')).read_bytes()
    assert len(syms)==n
    comp=Compressed(choices,syms,m,0)
    # Original split sizes bound the Lean checks. The implicit leaves can differ.
    total=len(data)
    tok=(c.c_uint32*total)()
    end=(c.c_uint32*total)()
    stats=(c.c_int*4)()
    cols=bytes(1 if i in red else 2 if i in blue else 0 for i in range(218))
    assert dll.annotate(cols,data,total,tok,end,stats)==0
    assert end[0]==total and stats[0]==n+1
    pos=(c.c_uint32*(total+1))()
    for i,x in enumerate(data):pos[i+1]=pos[i]+(x<218)
    assert pos[total]==n
    return red,blue,tok,end,pos,comp,b,factor,stats[0],total

def shared_table(tapes):
    freq=[]
    for red,blue,tok,end,pos,comp,*extra in tapes:
        freq.extend(p for p in comp.tokens if p>=0)
    encode,decoder=pack_codes(freq)
    codes={-1:(1,0)}
    for p in set(freq):
        code=int(encode([p]),16)
        n=code.bit_length()-1
        codes[p]=(n+1,(code^(1<<n))*2+1)
    for t in tapes:t[5].dict=codes
    return decoder

def prove_path(k,ns,tape,cap,chunk):
    red,blue,tok,end,pos,comp,b,factor,leaves,total=tape
    text=f'namespace {ns}\n\n'+start_state(red,blue)
    text+=prove(tok,end,pos,comp,cap=cap,chunk=chunk,encode=comp.encode)
    j,ns0,h,prop,pairs,r,b=inputs(int(k))
    assert red==r and blue==b
    hi=pairs[1][0]
    args=[]
    for q,v in pairs:
        args.append(f'(h{q} : c {q} = {v})')
    text+=f"""theorem close (c : Nat → Bool) (red : NoRedTriples c) (blue : NoBlueRuns c)
    (hEnd : c 217 = false) (gap : ∀ i : Nat, 108 < i → i < {hi} → c i = false)
    {' '.join(args)} : False := by
  have blank : Compatible ⟨blankMask,0,0,0,0,0⟩ c := by
    constructor
    · intro q hq
      apply Classical.byContradiction
      intro missing
      have cover : ∀ t : Fin board, blankMask.testBit (stride*t.val) ≠ true →
          {' ∨ '.join('t.val = '+str(x)for x in blue)} := by decide +kernel
      rcases cover ⟨q,hq.1⟩ missing with {' | '.join('e'for x in blue)}
"""
    for x in blue:
        eq='hEnd' if x==217 else f'h{x}' if x in [p for p,v in pairs] else f'(gap {x} (by decide) (by decide))'
        text+=f"""      · change q = {x} at e
        subst q
        have hf : c {x} = false := {eq}
        exact Bool.false_ne_true (hf.symm.trans hq.2)
"""
    proof='blank'
    for q in sorted(red):proof=f'(choose_compatible {proof} red ⟨by decide, h{q}⟩)'
    text+=f"""    all_goals simp
  have initial : Compatible start c := {proof}
  exact done c red blue initial

end {ns}

"""
    # When the open interval is empty, no proof step references the gap.
    if hi<=109:text=text.replace('(gap :','(_gap :')
    return text

def finish(code,child):
    i,info,j,parent,h,prop,body,pairs,paths,prefix=parent_info(code)
    group=child['paths']
    target='OMA.'+child['module'].split('.')[1]+'.H'+str(child['k'])
    assert child['statement']==step(body,[paths[k]for k in group])
    old=ref[ref.index('private theorem endpoint_blocked_blue'):]
    old=re.sub(r'private theorem finish : .* := by',f'private theorem finish : {target} := by',old)
    args=['h'+str(n)for n,v in pairs];args.insert(2,'gap')
    old=re.sub('  intro r h108 .* noRed noBlue','  intro r '+' '.join(args)+' covered noRed noBlue',old)
    hi=pairs[1][0]
    old+=f"""  have interval (i : Nat) (lo : 108 < i) (up : i < {hi}) : c i = false := by
    exact (agree ⟨i, by omega⟩).trans (gap ⟨i, by omega⟩ lo up)
"""
    base=' '.join(f'((agree {q}).trans h{q})' for q,v in pairs)
    def pat(k):return '⟨'+','.join(f'h{abs(x)}'for x in paths[k])+'⟩'
    old+='  rcases covered with '+' | '.join(pat(k) for k in group)+'\n'
    for a,k in enumerate(group):
        more=' '.join(f'((agree {abs(x)}).trans h{abs(x)})'for x in paths[k])
        old+=f'  · exact S{a}.close c red blue hEnd interval {base} {more}\n'
    old+=f'\nend Compact218\n\ntheorem OMA.solution : {target} := Compact218.finish\n'
    return old

def create(code,a,mode=1,penalty=1.,cap=820,chunk=8500):
    child=json.loads((stage/('group'+code+'.json')).read_bytes())[a-1]
    assert a==child['k']
    tapes=[get_tape(k,mode,penalty)for k in child['paths']]
    decoder=shared_table(tapes)
    body=kernel_implicit(decoder,2,mode)
    for idx,(k,t) in enumerate(zip(child['paths'],tapes)):
        body+=prove_path(k,'S'+str(idx),t,cap,chunk)
    body+=finish(code,child)
    body=re.sub(r'^(def|theorem|structure) (?!OMA\.solution)',r'private \1 ',body,flags=re.M)
    source='import '+child['module']+'\n\n'+body
    ns='OMA.'+child['module'].split('.')[1]
    h='H'+str(a)
    local=f'import Mathlib\n\nnamespace {ns}\n\ndef {h} : Prop :=\n  '+child['statement']+f'\n\nend {ns}\n\n'+body
    tail=f'\n#print {ns}.{h}\n#print OMA.solution\n#print axioms OMA.solution\n'
    tag='Bundle'+code+str(a)
    stats=dict(tag=tag,parts=child['paths'],target=child['id'],bytes=len(source.encode()),
               base_leaves=sum(t[-2]for t in tapes),base_nodes=sum(t[-1] for t in tapes),
               nodes=sum(round(t[-3]*t[-1])for t in tapes),penalty=penalty,mode=mode,cap=cap,chunk=chunk)
    print(stats,flush=True)
    if stats['bytes']<=524288:
        write(stage/'proofs'/(child['id']+'.lean'),source)
        write(work/(tag+'.lean'),local+tail)
        write(stage/(tag+'.json'),json.dumps(stats,sort_keys=True)+'\n')
    return stats

if __name__=='__main__':
    for arg in sys.argv[1:]:
        if len(arg)==3:reductions(arg,blocks(arg))
        else:assert create(arg[:3],int(arg[3]))['bytes']<=524288
