"""Short tests for coverage, endpoint arithmetic and corrupted hints."""
from itertools import combinations
from pathlib import Path
import json,re
from replay import N,through,forbidden,high,get_tree,verify

home=Path(__file__).resolve().parent

def check_board():
    assert N==218
    triples={(a,b,c) for a,b,c in combinations(range(N),3) if a+c==2*b}
    assert len(triples)==11772
    for x,y in combinations(range(N),2):
        possible={z for z in (2*x-y,2*y-x) if 0<=z<N}
        if (x+y)%2==0:possible.add((x+y)//2)
        assert forbidden[x][y]==forbidden[y][x]==sum(1<<(4*q) for q in possible)
        assert all(tuple(sorted((x,y,z))) in triples for z in possible)
    masks=[0]*N
    seen=set()
    ending=[]
    for a,e in combinations(range(N),2):
        if (e-a)%14:continue
        d=(e-a)//14
        ps=list(range(a,e+1,d))
        assert len(ps)==15
        j=(d-1)*N+e
        assert j not in seen
        seen.add(j)
        for p in ps:masks[p]|=1<<(4*j+3)
        if e==217:
            assert ps[:-1]==[217-(14-t)*d for t in range(14)]
            assert all(0<=p<217 for p in ps[:-1])
            ending.append(d)
    assert sorted(ending)==list(range(1,16))
    assert len(seen)==1590 and sum(1<<(4*j+3) for j in seen)==high
    assert masks==through

def check_start(j,src):
    t=' '.join(j['statement'].split())
    if t.startswith('∀ c : ℕ → Bool,'):
        pre,post=t.split('∃ (b : Bool)',1)
        fixed=[(int(n),b=='true') for n,b in re.findall(r'c (\d+) = (true|false)',pre)]
        assert '108 < p → p < 121 → c p = false' in pre
        fixed.extend((p,False) for p in range(109,121))
        assert 'a + (if b then 2 else 14) * d < 218' in post
        assert 't.val ≤ (if b then 2 else 14) → c (a + t.val * d) = b' in post
        assert (217,False) in fixed and len(dict(fixed))==len(fixed)
        return check_mask(sorted(p for p,b in fixed if b),sorted(p for p,b in fixed if not b),src)
    assert t.startswith('∀ r : Fin 217 → Bool, r 108 = ')
    pre,t=t.split('(∀ a d : Fin 217,',1)
    fixed=[(int(n),b=='true') for n,b in re.findall(r'r (?:\(Fin.ofNat 217 )?(\d+)\)? = (true|false)',pre)]
    first=int(re.search(r'108 < i.val → i.val < (\d+) → r i = false',pre)[1])
    assert fixed[0][0]==108 and fixed[1]==(first,True)
    fixed.extend((p,False) for p in range(109,first))
    assert all(p<217 for p,_ in fixed)
    fixed.append((217,False))
    assert len(dict(fixed))==len(fixed)
    red=sorted(p for p,b in fixed if b)
    blue=sorted(p for p,b in fixed if not b)
    assert all(x+z!=2*y for x,y,z in combinations(red,3))
    assert '0 < d.val → a.val + 2 * d.val < 217' in t
    assert '0 < d.val → a.val + 14 * d.val < 217' in t
    assert t.endswith('∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14, r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false')
    check_mask(red,blue,src)

def check_mask(red,blue,src):
    m=int(re.search(r'private def blankMask : Nat := (0x\w+)',src)[1],16)
    assert m==sum(1<<(5*q) for q in range(218) if q not in blue)
    start=re.search(r'private def start := (.+)',src)[1]
    assert red==[int(x) for x in re.findall(r' (\d+)\)',start)]
    choices=get_tree(src)
    assert choices
    # Mutate the first split to choose a known blue cell as red.
    choices[0]=217
    try:verify(red,blue,choices)
    except AssertionError as e:
        assert str(e)=='cannot mark 217 red'
    else:raise AssertionError('accepted a branch on the known blue endpoint')

if __name__=='__main__':
    check_board()
    db=json.loads((home/'targets.json').read_text('utf8'))
    for k,j in db.items():
        check_start(j,(home/j['proofFile']).read_text('utf8'))
    print('11772 triples, 1590 blue rows, 15 endpoints, masks and negative controls:',len(db))
