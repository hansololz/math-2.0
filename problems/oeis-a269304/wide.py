from tree import crossing,progress
from sympy import factorint
from pathlib import Path
from time import perf_counter
def run():
    B=10**11
    path=Path('wide-state.txt')
    if path.exists():
        S=set(map(int,path.read_text().split()))
    else:
        tic=perf_counter()
        S=crossing(B)
        print('initial',B,len(S),min(S),max(S),perf_counter()-tic,flush=True)
    assert S
    for _ in range(8):
        out=progress(S,10**13,5000000,lambda n:max(factorint(n)))
        tmp=Path('wide-tmp.txt')
        tmp.write_text(''.join(str(x)+'\n' for x in out))
        tmp.replace(path)
        if len(out)==1 or out[0]>=10**13:break
    print('residual',len(S),out[:10],flush=True)
if __name__=='__main__':run()
