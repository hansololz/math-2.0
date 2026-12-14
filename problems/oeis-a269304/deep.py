from witness import largest
from hashlib import sha256
from pathlib import Path
from time import perf_counter
import json
def run():
    state=Path('deep-state.json')
    if state.exists():
        i,x,y=json.loads(state.read_text())
    else:
        i=0
        x,y=json.loads(Path('continuation-end.txt').read_text())
    start=perf_counter()
    digest=sha256()
    print('start',i,x,y,flush=True)
    while x!=y and min(x,y)<10**18 and i<8000000:
        n=min(x,y)
        p=largest(n)
        digest.update(f'{n} {p}\n'.encode())
        m=n+n//p+1
        if x<y:x=m
        else:y=m
        i+=1
        if i%100000==0:
            print('step',i,x,y,digest.hexdigest(),perf_counter()-start,flush=True)
            tmp=Path('deep-tmp.json')
            tmp.write_text(json.dumps([i,x,y]))
            tmp.replace(state)
    print('end',i,x,y,digest.hexdigest(),perf_counter()-start,flush=True)
    Path('deep-end.json').write_text(json.dumps([i,x,y]))
if __name__=='__main__':run()
