from tree import progress
from witness import largest
from pathlib import Path
def advance():
    state=Path('nine-state.txt')
    if not state.exists():state=Path('wide-state.txt')
    S=set(map(int,state.read_text().split()))
    for _ in range(6):
        out=progress(S,10**15,1000000,largest)
        tmp=Path('nine-tmp.txt')
        tmp.write_text(''.join(str(x)+'\n' for x in out))
        tmp.replace('nine-state.txt')
        print('remaining',out,flush=True)
        if len(out)<=2 or out[0]>=10**15:break
if __name__=='__main__':advance()
