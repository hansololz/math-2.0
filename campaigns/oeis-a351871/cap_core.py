"""Intersect exact congruence obstructions on the two recurrent mark components.
Keep only strongly connected components admitting a nonperiodic label tail.
"""
from cap_language import words,matrices
from collections import Counter
def components(graph):
    # Kosaraju, iterative postorder
    seen=set()
    order=[]
    rev=[[] for _ in graph]
    for i,row in enumerate(graph):
        for j,w in row:rev[j].append(i)
        if i in seen:continue
        todo=[(i,False)]
        while todo:
            j,post=todo.pop()
            if post:order.append(j)
            elif j not in seen:
                seen.add(j)
                todo.append((j,True))
                todo.extend((k,False) for k,w in graph[j] if k not in seen)
    assert len(order)==len(graph)
    while order:
        i=order.pop()
        if i not in seen:continue
        s={i}
        todo=[i]
        seen.remove(i)
        while todo:
            j=todo.pop()
            for k in rev[j]:
                if k in seen:
                    seen.remove(k)
                    s.add(k)
                    todo.append(k)
        yield s

def compress(graph):
    for s in components(graph):
        adj={i:[(k,w) for k,w in graph[i] if k in s] for i in s}
        branches={i for i in s if len(adj[i])>1}
        if not branches:continue
        ids={i:j for j,i in enumerate(sorted(branches))}
        out=[[] for i in ids]
        for i in ids:
            for k,w in adj[i]:
                while k not in branches:
                    [(k,v)]=adj[k]
                    w+=v
                out[ids[i]].append((ids[k],w))
        yield out

def lift(graph,g,p):
    assert len(graph)*p*p<2000000
    tables=matrices(g,p)
    big=[[] for i in range(len(graph)*p*p)]
    for i,row in enumerate(graph):
        for k,w in row:
            for j in range(1,p*p):
                h=j
                for b in w:
                    h=tables[int(b)][h]
                    if h<0:break
                if h>=0:big[i*p*p+j].append((k*p*p+h,w))
    return big

def check(g,primes):
    graphs=[[[(0,'0'),(0,'1')]]]
    for p in primes:
        graphs=[h for t in graphs for h in compress(lift(t,g,p))]
        print('group',g,'prime',p,'remaining',Counter(len(t) for t in graphs),
              'lengths',Counter(len(w) for t in graphs for row in t for j,w in row).most_common(10),flush=True)
        if sum(len(t) for t in graphs)<6:print(graphs,flush=True)
        if not graphs:break
    return graphs
if __name__=='__main__':
    check(20,[5,7,11,13,17,19,23,29,31,37])
