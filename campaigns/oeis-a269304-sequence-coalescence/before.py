from tree import crossing,progress
from sympy import factorint
S=crossing(336798559)
print('start',len(S),flush=True)
out=progress(S,10**12,2000000,lambda n:max(factorint(n)))
print(out[:5])
assert len(out)==1 and out[0]<=10**12
