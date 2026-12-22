"""Create local stage archives and check import prerequisites.
This is only an integrity audit of already completed work. No publishing.
The full audit with search replay is in forest_bundle.py and group_check.py.
"""
import argparse
from collections import defaultdict
from bundle import collect,write,home,digest,temp
from forest_bundle import collect as forest
from generate import inputs
import json,csv,zipfile

def assemble(hold,stem):
    large=[42,43,44,45]
    groups=[46,47,49,50,52,53,54,55,56,58,59,61,63,64]
    direct=json.loads((home/'targets.json').read_bytes())
    public={**{int(k):v['id'] for k,v in direct.items()},
            **{k:inputs(k)[0]['id'] for k in groups+large}}
    assert set(hold)<=set(public)
    local,original=collect(groups,hold)
    stages=defaultdict(list)
    stages[1].extend((r,original[r[2]]) for r in local)
    for i in large:
        if i not in hold:
            for d,ls in forest(i).items():stages[d].extend(ls)
    paths=set()
    deployed=set()
    for level,ls in sorted(stages.items()):
        rows=[row for row,b in ls]
        files={row[2]:b for row,b in ls}
        assert 0<len(rows)==len(files)<=200 and not paths.intersection(files)
        for row,data in ls:
            k,root,path,n,sig,*_=row
            j=inputs(int(k))[0]
            assert n==len(data) and digest(data)==sig
            assert data.startswith(('import '+j['module']+'\n').encode())
            assert root in public.values()
            if path.startswith('proofs/'):
                assert j['proofFile']==path
            else:assert path.startswith('reductions/'+j['id']+'.R')
            if j['id'] in public.values():assert root==j['id'] and level==1
            else:
                assert j['id'].startswith(root+'.R')
                parent='reductions/'+j['reduction']+'.lean'
                if path.startswith('proofs/'):assert parent in files
                else:assert parent in paths
            deployed.add(root)
        paths.update(files)
        name=stem+'-stage'+str(level)
        write(rows,files,name)
        print(level,len(files),'files',sum(p.startswith('proofs/') for p in files),'proofs',
              max(len(b) for b in files.values()),'max bytes',
              sum(int(r[7] or 0) for r in rows),'terminal conflicts')
    assert deployed=={p for k,p in public.items() if k not in hold}
    checks=[r for rows in stages.values() for r,b in rows if r[2].startswith('proofs/')]
    print('Local targets',len(deployed),'files',len(paths),'proofs',len(checks),
          'terminal conflicts',sum(r[7] for r in checks),
          'longest trial',max(r[5] for r in checks),'peak WS',max(r[6] for r in checks))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--hold',type=int,nargs='*',default=[])
    p.add_argument('--write',required=True)
    args=p.parse_args()
    assemble(args.hold,args.write)
