"""Cut the large color search into first-red splits, preserving every branch.
No subcase is a site target unless its own parent reduction has landed.
"""
from generate import home,temp,inputs,build
from estimate import split_tree
from split import plan
from pathlib import Path
import json,sys,hashlib

def emit(path,b):
    if path.exists():assert path.read_bytes()==b,path
    else:path.write_bytes(b)

def cascade(i,cap):
    assert i in (42,43,44,45)
    source=(temp/f'case{i}.bin').read_bytes()
    parts={tuple(path):(n,a,b) for path,n,a,b in split_tree(i,cap)}
    stages={}
    def rec(prefix,key,level):
        if prefix in parts:
            n,a,b=parts[prefix]
            emit(temp/f'case{key}.bin',source[a:b])
            stages[key]=[level,n,list(prefix)]
            return
        path=prefix
        cells=[]
        while len(cells)<3 and path not in parts:
            choices={p[len(path)] for p in parts if p[:len(path)]==path}
            assert len(choices)==2 and min(choices)==-max(choices) and 0<max(choices)<217
            c=max(choices)
            cells.append(c)
            path+=(-c,)
        kids=plan(key,cells,number=2 if level==0 else 1)
        stages[key]=[level,0,list(prefix)]
        for t,k in enumerate(kids):
            sub=prefix+tuple(-x for x in cells[:t])
            if t<len(cells):sub+=(cells[t],)
            rec(sub,int(k),level+1)
    rec((),i,0)
    assert sum(n for l,n,q in stages.values())==source.count(255)
    out=home/'groups'/str(i)/'stages.json'
    emit(out,(json.dumps(stages,indent=1)+'\n').encode())
    print(i,'levels',max(l for l,n,q in stages.values()),'reductions',len(stages)-len(parts),'proofs',len(parts),'terminals',source.count(255),flush=True)
    print(' '.join(f'{k}={n}' for k,(l,n,q) in stages.items() if n))

def tasks(i):
    return {int(k):v for k,v in json.loads((home/'groups'/str(i)/'stages.json').read_bytes()).items()}

if __name__=='__main__':
    for k in sys.argv[1:]:cascade(int(k),330000)
