import os
from pathlib import Path
import json
from time import monotonic
from three_fast import test


def main():
    target=Path(__file__).with_name("retry.jsonl")
    rows=list(map(json.loads,Path(__file__).with_name("three.jsonl").read_text().splitlines()))
    for row in rows:
        if 'first' not in row:
            continue
        p,e,si,t,w=[row[x] for x in ('p','e','sign','typ','center')]
        if os.getenv("BF_RETRY") not in ("all",f"{p},{e},{si}"):
            continue
        start=monotonic()
        c,f=test(p,e,si,t,tuple(w),seconds=int(os.getenv("BF_SEC","15")),nodes=50000000)
        row=dict(p=p,e=e,sign=si,typ=t,center=w,c=c,front=f,sec=round(monotonic()-start,2))
        with target.open("a") as file:
            file.write(json.dumps(row,separators=(',',':'))+'\n')
        print(p,e,si,t,w,c['nodes'],c['depth'],f and f[0],row['sec'],flush=True)
