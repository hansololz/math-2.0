"""Audit the local reports and assemble a deterministic review archive.
No network, publishing, lint verdict, or recompilation. Run check.py and
group_check.py separately to replay the search trees in full.
"""
import argparse
import hashlib
import json
import re
import zipfile
from check import home,temp
from group_check import check_group
from generate import inputs
from replay import get_tree

def digest(b):
    return hashlib.sha256(b).hexdigest()

def collect(groups,hold=()):
    contents={}
    rows=[]
    def add(name,data):
        assert name not in contents and 0<len(data)<=524288
        assert re.fullmatch(r'(?:proofs|reductions)/Green14\.W_3_15(?:\.[RH]\d+)+\.lean',name)
        assert not re.search(rb'\b(?:sorry|admit|axiom|native_decide|unsafe)\b',data)
        assert b'\r' not in data
        contents[name]=data
    def proof(root,k,parent):
        j,ns,h,_,_,_,_=inputs(int(k))
        path=j['proofFile']
        data=(root/path).read_bytes()
        add(path,data)
        src=data.decode('utf8')
        assert src.startswith('import '+j['module']+'\n')
        assert src.count('theorem OMA.solution : '+ns+'.'+h+' :=')==1
        log=(root/'checks'/(k+'.txt')).read_text('utf8')
        assert log.startswith(path+'\nSHA-256 '+digest(data)+'\n')
        assert 'theorem OMA.solution : '+ns+'.'+h+' :=' in log
        assert "'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]" in log
        sec=float(re.search(r'exit code 0, ([\d.]+) seconds',log)[1])
        measurement=re.search(r'Peak working set (\d+) bytes',log)
        if not measurement:
            assert 'Exact definition substituted for the upstream import.' in log
            print(k,'first check used an inline definition, no peak recorded')
        peak=int(measurement[1]) if measurement else ''
        assert 0<sec<=1800
        leaves=len(get_tree(src))+1
        rows.append((k,parent,path,len(data),digest(data),sec,peak,leaves))
    db=json.loads((home/'targets.json').read_text('utf8'))
    db={k:v for k,v in db.items() if int(k) not in hold}
    groups=[n for n in groups if n not in hold]
    for k in sorted(db,key=int):
        proof(home,k,db[k]['id'])
    for num in sorted(groups):
        check_group(num,replay=False)
        root=home/'groups'/str(num)
        j=json.loads((root/'parent.json').read_text('utf8'))
        children=json.loads((root/'targets.json').read_text('utf8'))
        filename='reductions/'+next(iter(children.values()))['reduction']+'.lean'
        data=(root/filename).read_bytes()
        add(filename,data)
        rows.append((num,j['id'],filename,len(data),digest(data),'','',''))
        for k in children:
            proof(root,k,j['id'])
    assert len(set(row[1] for row in rows))==len(db)+len(groups)
    assert len(contents)==len(rows)<=200
    print('Public targets',len(db)+len(groups),'files',len(rows),'reductions',len(groups),
          'leaves',sum(row[7] or 0 for row in rows),'max bytes',max(r[3] for r in rows),
          'max seconds',max(r[5] or 0 for r in rows),'max WS',max(r[6] or 0 for r in rows))
    return rows,contents

def write(rows,contents,stem):
    assert re.fullmatch(r'[a-zA-Z0-9-]+',stem)
    out=temp/'bundles'
    out.mkdir(exist_ok=True,parents=True)
    archive=out/(stem+'.zip')
    manifest=home/(stem+'.tsv')
    header='Case\tPublic target\tArchive path\tBytes\tSHA-256\tLocal proof seconds\tPeak working set bytes\tTerminal contradictions'
    text=header+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows)
    if not archive.exists():
        with zipfile.ZipFile(archive,'x') as z:
            for path,data in sorted(contents.items()):
                entry=zipfile.ZipInfo(path)
                entry.create_system=3
                entry.external_attr=0o100644 << 16
                z.writestr(entry,data,compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(archive,'r') as z:
        assert z.namelist()==sorted(contents)
        for path,data in contents.items():
            assert z.read(path)==data
    if manifest.exists():assert manifest.read_bytes()==text.encode('utf8')
    else:manifest.write_bytes(text.encode('utf8'))
    print(archive.name,archive.stat().st_size,digest(archive.read_bytes()))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('groups',nargs='*',type=int)
    parser.add_argument('--hold',nargs='+',type=int,default=[],help='omit overlapping public targets by local number')
    parser.add_argument('--write',help='write archive in scratch and TSV in campaign')
    args=parser.parse_args()
    rows,contents=collect(args.groups,args.hold)
    if args.write:write(rows,contents,args.write)
