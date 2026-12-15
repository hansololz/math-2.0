from pathlib import Path
s=Path('density_test.py').read_text().replace('(1.,1.)','(1.,1.,"")').replace('for x,y in','for x,y,w in').replace('max(z)','max(z[:2])').replace('D[j].append((x,y))','D[j].append((x,y,w))')
L=iter('AA531EX')
def rep(l):
    return l[:-2]+',w+"'+next(L)+'"))' if '.append((' in l and 'S[' in l else l
s='\n'.join(map(rep,s.splitlines())).replace('if i%50==0 or mx<1:print(i,mx,sum(map(len,D.values())))','if i==100:print(max((max(x,y),w) for L in D.values() for x,y,w in L))')
Path('density_word.py').write_text(s)
