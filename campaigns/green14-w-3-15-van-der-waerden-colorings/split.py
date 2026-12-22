"""Locally split a large unproved endpoint step and prepare all its cases.
The parent is an actual site step. Its children have no site status or price.
"""
from generate import inputs,home,temp,build
import json,sys,hashlib
from pathlib import Path

def plan(i,positions,number=1):
    j,ns,h,body,pairs,red,blue=inputs(i)
    assert len(positions) in (1,2,3)
    assert len(set(positions))==len(positions)
    assert all(0<=p<217 and p not in red+blue for p in positions)
    split=j['id']+'.R'+str(number)
    name='R_'+split.replace('.','_')
    root=home/'groups'/str(i)
    (root/'reductions').mkdir(exist_ok=True,parents=True)
    source=f"""import {j['module']}

-- Subdivide the remaining colorings by the first red cell among
-- {', '.join(map(str,positions))}, with a final case if all are blue.
-- Each part suffices to force a fifteen-term blue progression after
-- extending the coloring by blue at 217.
namespace OMA.{name}

"""
    pre,rest=body.split('(∀ a d',1)
    kids={}
    count=len(positions)+1
    for k in range(1,count+1):
        conditions=[(p,'false') for p in positions[:k-1]]
        if k<count:conditions.append((positions[k-1],'true'))
        target=pre+''.join(f'r (Fin.ofNat 217 {p}) = {color} →\n    ' for p,color in conditions)+'(∀ a d'+rest
        cid=split+'.H'+str(k)
        kids[str(i*10+k)]={'id':cid,'module':'OMAReductions.'+name,'k':k,'statement':target,
            'proofFile':'proofs/'+cid+'.lean','reduction':split,'origin':'local split'}
        source+=f'def H{k} : Prop :=\n  {target}\n\n'
    args=['h'+str(x) for x,_ in pairs]
    args.insert(2,'gap')
    given=' '.join(args)
    names=' '.join(f'p{k+1}' for k in range(count))
    source+='theorem main : '+''.join(f'H{k+1} → ' for k in range(count))+f'{ns}.{h} := by\n'
    source+=f'  intro {names} r {given} noRed noBlue\n'
    tail=''
    indent='  '
    for k,p in enumerate(positions,1):
        source+=indent+f'by_cases q{k} : r (Fin.ofNat 217 {p}) = true\n'
        source+=indent+f'· exact p{k} r {given}{tail} q{k} noRed noBlue\n'
        source+=indent+f'have b{k} : r (Fin.ofNat 217 {p}) = false := Bool.eq_false_iff.mpr q{k}\n'
        tail+=f' b{k}'
    source+=f'  exact p{count} r {given}{tail} noRed noBlue\n\nend OMA.{name}\n'
    parent={k:j[k] for k in ['id','module','k','statement','reduction','reduction_pr','reduction_by','points','proofFile','origin'] if k in j}
    for path,text in [(root/'parent.json',json.dumps(parent,ensure_ascii=False,indent=2)+'\n'),
                      (root/'targets.json',json.dumps(kids,ensure_ascii=False,indent=2)+'\n'),
                      (root/'reductions'/(split+'.lean'),source)]:
        if path.exists():assert path.read_text('utf8')==text,path
        else:path.write_text(text,encoding='utf8',newline='\n')
    return kids

def partition(i,positions):
    """Slice a search trace only when the next actual split is the chosen cell."""
    kids=plan(i,positions)
    raw=(temp/f'case{i}.bin').read_bytes()
    k=0
    for n in kids:
        if int(n)%10<=len(positions):
            assert raw[k]==positions[int(n)%10-1]
            k+=1
            start=k;need=1
            while need:
                t=raw[k];k+=1
                need+=1 if t<218 else -1 if t==255 else 0
            sub=raw[start:k]
        else:sub=raw[k:]
        print(n,len(sub),sub.count(255),'leaves',flush=True)
        dest=temp/f'case{n}.bin'
        if dest.exists():assert dest.read_bytes()==sub
        else:dest.write_bytes(sub)
        build(int(n),localfile=temp/f'test{n}.lean',destination=temp/'small')
if __name__=='__main__':partition(int(sys.argv[1]),list(map(int,sys.argv[2:])))
