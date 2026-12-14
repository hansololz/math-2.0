from tree import progress
from sympy import factorint
from pathlib import Path
def largest(n):
    return max(factorint(n))
if __name__=='__main__':
    S=set(map(int,Path('pending1000000000.txt').read_text().split()))
    out=progress(S,10**17,8000000,largest)
    Path('continuation-end.txt').write_text(str(out))
