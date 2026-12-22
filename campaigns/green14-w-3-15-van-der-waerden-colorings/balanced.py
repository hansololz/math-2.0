"""Balance the reduction depth while retaining all the terminal search subtrees.
A signed position x assigns red if x > 0 and blue otherwise. No split at 0.
The first split partitions a complete binary decision tree into blocks. The
other two splits eliminate disjunctions, ending at actual individual cases.
"""
from cascade import inputs,home,temp,emit,split_tree
import json,sys,math

def atom(x):
    return f"r (Fin.ofNat 217 {abs(x)}) = "+('true' if x>0 else 'false')

def proposition(body,paths):
    pre,post=body.split('(∀ a d',1)
    if len(paths)==1:
        tests=[atom(x) for x in paths[0]]
    else:
        tests=['('+' ∨\n     '.join('('+' ∧ '.join(map(atom,p))+')' for p in paths)+')']
    return pre+''.join(t+' →\n    ' for t in tests)+'(∀ a d'+post

def inject(size,k,proof):
    s=proof if k==size-1 else '(Or.inl '+proof+')'
    for _ in range(k):s='(Or.inr '+s+')'
    return s

def distribute(paths,d):
    n=len(paths)
    parts=math.ceil(n/4**(2-d))
    assert 2<=parts<=4
    return [paths[k*n//parts:(k+1)*n//parts] for k in range(parts)]

def create(i):
    assert i in (42,43)
    root,_,_,body,pairs,red,blue=inputs(i)
    oldargs=['h'+str(n) for n,v in pairs]
    oldargs.insert(2,'gap')
    hs=' '.join(oldargs)
    original=(temp/f'case{i}.bin').read_bytes()
    pieces={tuple(path):(n,a,b) for path,n,a,b in split_tree(i,330000)}
    levels={}
    def emit_group(k,depth,paths,j):
        if depth==3:
            assert len(paths)==1
            n,a,b=pieces[tuple(paths[0])]
            emit(temp/f'case{k}.bin',original[a:b])
            levels[k]=[depth,n,paths[0]]
            return
        levels[k]=[depth,0,paths]
        blocks=distribute(paths,depth)
        split=j['id']+('.R2' if not depth else '.R1')
        namespace='R_'+split.replace('.','_')
        parentns='OMA.'+j['module'].split('.')[1]
        folder=home/'groups'/str(k)
        (folder/'reductions').mkdir(exist_ok=True,parents=True)
        text=f"""import {j['module']}

-- Split by the colors observed along a finite decision tree.
-- Each alternative fixes the cells on one path. The blocks group
-- consecutive paths so each smaller case can be checked independently.
namespace OMA.{namespace}

"""
        children={}
        for pos,part in enumerate(blocks,1):
            cid=split+'.H'+str(pos)
            step=proposition(body,part)
            child={'id':cid,'module':'OMAReductions.'+namespace,'k':pos,'statement':step,
                'proofFile':'proofs/'+cid+'.lean','reduction':split,'origin':'local split'}
            if len(part)>1:child['pathBlock']=True
            children[k*10+pos]=child
            text+=f'def H{pos} : Prop :=\n  {step}\n\n'
        intro=' '.join('p'+str(x) for x in range(1,len(blocks)+1))
        text+='theorem main : '+''.join(f'H{x} → ' for x in range(1,len(blocks)+1))+parentns+'.H'+str(j['k'])+' := by\n'
        text+=f'  intro {intro} r {hs} '+('covered ' if depth else '')+'noRed noBlue\n'
        def exact(path,conj):
            pos=next(x for x,b in enumerate(blocks,1) if path in b)
            block=blocks[pos-1]
            test=inject(len(block),block.index(path),conj)
            return f'exact p{pos} r {hs} {test} noRed noBlue\n'
        def walk(prefix,subset,indent):
            if prefix in subset:
                assert len(subset)==1
                tup='⟨'+', '.join('q'+str(x+1) for x in range(len(prefix)))+'⟩'
                return indent+exact(prefix,tup)
            a=len(prefix)
            points={abs(path[a]) for path in subset}
            assert len(points)==1 and 0<min(points)<217
            x=min(points)
            code=indent+f'cases q{a+1} : r (Fin.ofNat 217 {x}) with\n'
            for switch,val in [('false',-x),('true',x)]:
                narrowed=[p for p in subset if p[a]==val]
                assert narrowed
                code+=indent+'| '+switch+' =>\n'+walk(prefix+[val],narrowed,indent+'  ')
            return code
        if depth==0:
            text+=walk([],paths,'  ')
        else:
            text+='  rcases covered with '+' | '.join('u' for _ in paths)+'\n'
            for m,path in enumerate(paths):
                if depth==1:text+='  · '+exact(path,'u')
                else:
                    names=['c'+str(x+1) for x in range(len(path))]
                    text+='  · rcases u with ⟨'+', '.join(names)+'⟩\n'
                    text+=f"    exact p{m+1} r {hs} {' '.join(names)} noRed noBlue\n"
        text+=f'\nend OMA.{namespace}\n'
        for f,o in [('parent',j),('targets',children)]:
            emit(folder/(f+'.json'),(json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode())
        emit(folder/'reductions'/(split+'.lean'),text.encode())
        for (num,child),part in zip(children.items(),blocks):
            emit_group(num,depth+1,part,child)
    p={k:root[k] for k in ['id','module','k','statement','reduction','reduction_pr','reduction_by','points','proofFile']}
    emit_group(i,0,[list(q) for q in pieces],p)
    assert sum(s[1] for s in levels.values())==original.count(255)
    emit(home/'groups'/str(i)/'stages.json',(json.dumps(levels,indent=1)+'\n').encode())
    print(i,len(levels)-len(pieces),'reductions',len(pieces),'proofs',original.count(255),'terminal contradictions',flush=True)
    print(' '.join(f'{k}={n}' for k,(d,n,q) in levels.items() if n))

def validate(k,metadata):
    """Verify the block cover and read the actual branch predicates."""
    i=int(str(k)[:2])
    j,ns,h,body,pairs,red,blue=inputs(i)
    level,n,paths=metadata[k]
    assert not n and 0<=level<=2
    if not level:
        # An independent check: no repeated prefix, and equality in Kraft's
        # inequality with two complementary colors at every internal node.
        assert sum(1<<(217-len(p)) for p in paths)==1<<217
        trie={}
        for p in paths:
            assert len(set(map(abs,p)))==len(p)
            assert all(0<abs(q)<217 and abs(q) not in red+blue for q in p)
            for idx,q in enumerate(p):
                key=tuple(p[:idx])
                assert trie.setdefault(key,abs(q))==abs(q)
            assert tuple(p) not in trie
            trie[tuple(p)]=None
    folder=home/'groups'/str(k)
    parent=json.loads((folder/'parent.json').read_bytes())
    assert all(inputs(k)[0][s]==v for s,v in parent.items())
    children=json.loads((folder/'targets.json').read_bytes())
    assert 2<=len(children)<=4
    merged=[]
    for x,(name,child) in enumerate(children.items(),1):
        c=int(name)
        assert c==k*10+x and inputs(c)[0]==child
        assert child['id']==parent['id']+('.R2' if level==0 else '.R1')+'.H'+str(x)
        l,count,block=metadata[c]
        assert l==level+1 and bool(count)==(l==3)
        if count:block=[block]
        assert block and bool(child.get('pathBlock'))==(len(block)>1)
        assert child['statement']==proposition(body,block)
        merged+=block
    assert merged==paths
    return folder,children

if __name__=='__main__':
    for k in sys.argv[1:]:create(int(k))
