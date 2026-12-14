from tree import crossing,progress
from sympy import factorint
from pathlib import Path
from time import perf_counter
tic=perf_counter()
for B in (10**10,):
    S=crossing(B)
    print(B,len(S),min(S),max(S),perf_counter()-tic,flush=True)
    out=progress(S,10**12,10000000,lambda n:max(factorint(n)))
    Path('big-end.txt').write_text(str(out))
    print(out[:10],flush=True)
