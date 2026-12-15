"""Bounded cofactor-three experiments. Run through check.py."""
from pathlib import Path
from time import monotonic
import json
import os

from cofactor import search, table

BOUND = {7:4,13:5,17:3,19:13,53:3,109:7,11:18}


def main():
    start=monotonic()
    target=Path(__file__).with_name('three.jsonl')
    old=set()
    if target.exists():
        for line in target.read_text().splitlines():
            row=json.loads(line)
            old.add((row['p'],row['sign'],row['typ'],tuple(row['center']),row['e']))
    for p,B in BOUND.items():
        if os.getenv('BF_THREE') not in ('all',str(p)):
            continue
        for sign in (1,-1):
            for typ,w in table(3,sign)[p]:
                for e in [None]+list(range(1,B)):
                    if (p,sign,typ,w,e) in old:
                        continue
                    E=B if e is None else 128
                    C,F=search(3,p,sign,typ,w,E,e=e,cap=500000)
                    row=dict(p=p,sign=sign,typ=typ,center=w,e=e,E=E,counts=C)
                    if F:
                        row['first']=str(F[0])
                    with target.open('a',encoding='utf8') as file:
                        file.write(json.dumps(row,separators=(',',':'))+'\n')
                    if F or e is None or e==B-1:
                        print('three',p,sign,typ,w,e,'nodes',C['nodes'],'open',
                              C['open'],'limit',C['limit'],'sec',round(monotonic()-start,2),flush=True)
                    if monotonic()-start>240:
                        print('Batch timed out, resume pending rows.')
                        return


if __name__=='__main__':
    main()
