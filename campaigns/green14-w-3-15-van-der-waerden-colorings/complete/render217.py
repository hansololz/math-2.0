"""Render a verified-by-Lean family of enumeration obligations from traversal data.

Every successful endpoint is identified by a separately proved equality of
finite colorings. All unsuccessful endpoints are refuted by row witnesses.
The data are never imported as compiled objects or treated as proved claims.
Python 3.11+, standard library only.
"""
from array import array
import re,hashlib,json
from pathlib import Path

WIN=0xffffffff
def initial(red,blue):
    board=(1<<217)-1-sum(1<<q for q in blue)
    state=f'(⟨{hex(board)},0,0,0,0⟩ : State)'
    for p in sorted(red):state=f'(choose {state} {p})'
    return state

def scan(tok,values):
    n=len(tok)
    assert 1<=n<=180000000
    ends=array('I',[0])*n
    wins=[]
    for i in range(n-1,-1,-1):
        x=tok[i]
        if x==WIN:
            ends[i]=i+1;wins.append(i)
        elif x&255==255:ends[i]=i+1
        elif x>255:ends[i]=ends[i+1]
        else:ends[i]=ends[ends[i+1]]
    assert ends[0]==n and len(wins)==len(values)
    return ends,dict(zip(reversed(wins),values))

def render(key,red,blue,tok,ends,wins,save,*,cap=1210,chunk=28500,outer=565000):
    assert re.fullmatch(r'D[01]{1,4}|E[01]{5}',key)
    records=[]
    def step(i,s,child):
        x=tok[i]
        if x==WIN:
            assert i in wins and ends[i]==i+1
            return f'(identify {wins[i]} (by decide +kernel) (by decide +kernel) (by decide +kernel))'
        p=x&255
        assert p<217
        left=child(i+1,f'(choose {s} {p})')
        if x>255:
            assert ends[i+1]==ends[i]
            right=f'(fromBlock 0x1{x:05x} (by decide +kernel))'
        else:
            j=ends[i+1]
            assert ends[j]==ends[i]
            right=child(j,f'(erase {s} {p})')
        return f'(both {p} {left} {right})'
    def small(i,s):
        if ends[i]-i>cap or any(i<=q<ends[i]for q in wins):
            return step(i,s,small)
        hint=''.join(f'{x:05x}'if x>255 else f'{x:03x}'for x in reversed(tok[i:ends[i]]))
        return '(fromBlock 0x1'+hint+' (by decide +kernel))'
    def theorem(label,s,term):
        return ('set_option maxHeartbeats 80000000 in\nset_option maxRecDepth 8192 in\n'
            +f'theorem {label} : Accounted catalogue {s} :=\n  {term}\n\n')
    def module(i,s):
        name='U'+key+'V'+str(len(records))
        code=['import Catalogue217\n\nnamespace W217.'+name+'\n\n']
        def mid(k,state):
            if ends[k]-k>chunk:return step(k,state,mid)
            label='c'+str(len(code))
            code.append(theorem(label,state,small(k,state)))
            return label
        joined=mid(i,s)
        code.append(theorem('done',s,joined))
        code.append(f'#print done\n#print axioms done\nend W217.{name}\n')
        lines=''.join(code).encode('utf8')
        sha=hashlib.sha256(lines).hexdigest()
        save(name,lines)
        records.append(dict(tag=name,target=s,start=i,end=ends[i],sha=sha,bytes=len(lines),
                    wins=sum(i<=q<ends[i]for q in wins)))
        return name+'.done'
    def top(i,s):
        if ends[i]-i>outer:return step(i,s,top)
        return module(i,s)
    start=initial(red,blue)
    proof=top(0,start)
    name='A'+key
    lines=''.join('import '+r['tag']+'\n' for r in records)
    lines+='\nnamespace W217\n'+theorem(name,start,proof)
    lines+=f'#print {name}\n#print axioms {name}\nend W217\n'
    data=lines.encode('utf8')
    save(name,data)
    return dict(key=key,records=records,main=name,sha=hashlib.sha256(data).hexdigest(),
                target=start,bytes=len(data),wins=len(wins))

def trial_path(tok,red,blue,values):
    """Follow exactly one path to the first success in preorder."""
    i=0
    path=[]
    win=tok.tolist().index(WIN) if len(tok)<10000 else next(i for i,v in enumerate(tok) if v==WIN)
    # Forward scans skip a failed child if its last node precedes WIN.
    s=initial(red,blue)
    while i<win:
        x=tok[i]
        p=x&255
        assert p<217
        i+=1
        if x<217:
            j=i;need=1
            while j<win and need:
                v=tok[j];j+=1
                need+=1 if v<217 else -1 if v&255==255 else 0
            if not need:
                s=f'(erase {s} {p})'
                i=j
                continue
        s=f'(choose {s} {p})'
    m=values[0]
    return f"""import Core217
namespace W217.Pilot
abbrev sample (q : Nat) := q = {m}

set_option maxRecDepth 8192 in
set_option maxHeartbeats 80000000 in
theorem recovered : Accounted sample {s} :=
  identify {m} (by decide +kernel) (by decide +kernel) (by decide +kernel)
#print recovered
#print axioms recovered
end W217.Pilot
"""
