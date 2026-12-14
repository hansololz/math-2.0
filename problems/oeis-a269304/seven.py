"""Link the two labelled traversals and continue from all seven first crossings."""
from ast import literal_eval
from pathlib import Path
from time import perf_counter
from hashlib import sha256
from witness import largest
from concurrent.futures import ProcessPoolExecutor
def extract(name):
    path=Path(name)
    s=path.read_bytes()
    row=s.decode('utf16' if s.startswith(b'\xff\xfe') else 'utf8').splitlines()[-1]
    assert row.startswith('out ')
    return dict(literal_eval(row[row.index('['):row.rindex(']')+1]))
def combine():
    first=extract('labels.txt')
    second=extract('labels-final.txt')
    assert list(first)==list(map(int,Path('wide-state.txt').read_text().split()))
    assert list(second)==list(map(int,Path('nine-state.txt').read_text().split()))
    result=[]
    for n,(i,k) in second.items():
        seed,l=first[i]
        print(seed,l+k,n,flush=True)
        result.append((seed,l+k,n))
    return result
def advance(row):
    seed,k,n=row
    t=perf_counter()
    a=sha256()
    with open('path'+str(seed)+'.txt','w') as f:
        for e in (16,17):
            while n<=10**e and k<6000000 and perf_counter()-t<2600:
                p=largest(n)
                a.update(f'{n} {p}\n'.encode())
                n+=1+n//p
                k+=1
                if k%100000==0:print('step',k,n,a.hexdigest(),perf_counter()-t,file=f,flush=True)
            if n<=10**e:break
            print('cut',e,k,n,a.hexdigest(),perf_counter()-t,file=f,flush=True)
    return seed,k,n
if __name__=='__main__':
    rows=combine()
    with ProcessPoolExecutor(7) as pool:
        for r in pool.map(advance,rows):print('end',*r,flush=True)
