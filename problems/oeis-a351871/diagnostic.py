from segment import *
def diagnose(i,s=6):
    S=list(combinations(range(1,12),s))[i]
    G0=tuple(int(j in S) for j in range(12))
    print('mask',S,flush=True)
    t0=perf_counter()
    for j,(v,G,t) in enumerate(partition(G0,3)):
        if v and min(v)>100000 or j>=500000:
            print(j,v,G,t,perf_counter()-t0,flush=True)
            break
    else:print('end',j,perf_counter()-t0)
if __name__=='__main__':
    for i in (424,417,426,235):diagnose(i)
