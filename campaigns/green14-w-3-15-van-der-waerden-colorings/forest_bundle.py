"""Check and group the local solutions by submission order, without publishing.
Pass --replay to independently recompute every terminal contradiction.
--partial only inspects the completed files. It never builds a partial archive.
"""
import argparse
from collections import defaultdict
from forest_check import home,temp,sha,inputs,tasks,sources,check_board,check_start,showdef,norm,get_tree,verify,re,json,emit
from bundle import write

def collect(i,partial=False,replay=False):
    root=home/'groups'/str(i)
    t=tasks(i)
    index=root/'fingerprints.json'
    if not index.exists():
        records=json.loads((temp/f'forest{i}'/'index.json').read_bytes())
        records={k:v[0] if isinstance(v,list) else v for k,v in records.items()}
        emit(index,(json.dumps(records,indent=1)+'\n').encode())
    hashes=json.loads(index.read_bytes())
    audit=(root/'reductions.log').read_bytes()
    assert hashes['audit']==sha(audit)
    output=audit.decode('utf8')
    stage=defaultdict(list)
    public=inputs(i)[0]['id']
    nodes={i}
    assert t[i][:2]==[0,0]
    if t[i][2]:
        assert i in (42,43)
        assert t[i][2]==[path for level,n,path in t.values() if n]
    else:
        assert i in (44,45)
    for k,module,data in sources(i):
        stem=module.replace('.','/')
        assert hashes[stem]==sha(data)
        if k==i:continue
        group=home/'groups'/str(k//10)
        children=json.loads((group/'targets.json').read_bytes())
        for key in map(int,children):
            assert key not in nodes
            nodes.add(key)
        j,ns,*_=inputs(k)
        parent,pns,ph,*_=inputs(k//10)
        expected=' → '.join([ns+'.H'+str(x+1) for x in range(len(children))]+[pns+'.'+ph])
        theorem=output.split('theorem '+ns+'.main :')[1].split(':=')[0]
        assert norm(theorem)==norm(expected)
        assert "'"+ns+".main' depends on axioms: [propext]" in output
        path='reductions/'+j['reduction']+'.lean'
        stage[t[k][0]].append(((k//10,public,path,len(data),sha(data),'','',''),data))
    assert nodes==set(t)
    closed=[]
    pending=[]
    for k,(level,n,prefix) in t.items():
        showdef(output,k)
        if not n:continue
        j,ns,h,body,pairs,red,blue=inputs(k)
        folder=home/'groups'/str(k//10)
        path=j['proofFile']
        report=folder/'checks'/f'{k}.txt'
        if not report.exists() and partial:
            pending.append(k)
            continue
        log=report.read_text('utf8')
        raw=(folder/path).read_bytes()
        assert log.startswith(path+'\nSHA-256 '+sha(raw)+'\nReduction SHA-256 '+hashes[j['module'].replace('.','/')]+'\n')
        showdef(log,k)
        assert 'theorem OMA.solution : '+ns+'.'+h+' :=' in log
        assert "'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]" in log
        assert "'"+ns+".main' depends on axioms: [propext]" in log
        sec=float(re.search(r'exit code 0, ([\d.]+) seconds',log)[1])
        peak=int(re.search(r'Peak working set (\d+) bytes',log)[1])
        assert 0<sec<=1800 and 0<peak<7_000_000_000
        src=raw.decode('utf8')
        assert src.startswith('import '+j['module']+'\n')
        assert src.count('theorem OMA.solution : '+ns+'.'+h+' :=')==1
        check_start(j,src)
        tree=get_tree(src)
        assert len(tree)+1==n
        if replay:
            assert verify(red,blue,tree)[0]==n
            print('replayed',k,n,flush=True)
        stage[level].append(((k,public,path,len(raw),sha(raw),sec,peak,n),raw))
        closed.append(k)
    print('Root',i,'leaves checked',len(closed),'terminal conflicts',sum(t[k][1] for k in closed),'pending',pending,flush=True)
    for lvl in stage:
        for row,b in stage[lvl]:
            assert 0<len(b)<=524288 and b'\r' not in b
            assert not re.search(rb'\b(?:sorry|admit|axiom|native_decide|unsafe)\b',b)
    return stage

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('roots',nargs='+',type=int)
    parser.add_argument('--replay',action='store_true')
    parser.add_argument('--partial',action='store_true')
    parser.add_argument('--write')
    args=parser.parse_args()
    assert not (args.write and args.partial)
    check_board()
    layers=defaultdict(list)
    for i in args.roots:
        for lvl,entries in collect(i,args.partial,args.replay).items():
            layers[lvl]+=entries
    prior=set()
    for lvl,entries in sorted(layers.items()):
        rows=[r for r,b in entries]
        contents={r[2]:b for r,b in entries}
        assert len(contents)==len(rows)<=200 and not prior.intersection(contents)
        for r,b in entries:
            key=r[0]
            j=inputs(key)[0]
            req='reductions/'+j['reduction']+'.lean'
            if r[2].startswith('proofs/'):assert req in contents
            elif lvl>1:assert req in prior
            else:assert key in args.roots
        prior.update(contents)
        print('Stage',lvl,len(contents),'files, max bytes',max(r[3] for r in rows),
            'max seconds',max(r[5] or 0 for r in rows),'max WS',max(r[6] or 0 for r in rows))
        if args.write:write(rows,contents,args.write+'-stage'+str(lvl))
