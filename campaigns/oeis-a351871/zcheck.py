from z3 import Reals,SolverFor,unsat,get_version_string
def verify(name,h,claim):
    s=SolverFor("QF_NRA")
    s.add(*h)
    s.add(~claim)
    result=s.check()
    print(name,result)
    assert result==unsat
print('Z3',get_version_string())
N,g,x,y,M,k,r,h,X,Y,A,B,U,V,Q,L=Reals('N g x y M k r h X Y A B U V Q L')
verify('large gcd contraction',[N>=6,g>=3,2*g<=N],g*g+2*N<=g*(3+2*N/3))
verify('block factor',[20*(k+1)+48<=M,N==M+2*(k+1)],5*N/6+4<=11*M/12)
verify('peak',[M>=15,h>=4,2*h<=M-1],h*(M-3-h)-(M-1)>M)
verify('earlier output',[M>=15,A==M-9,g>=2,g<=A],g*g+M+A<g*(M-1))
verify('last gcd bound',[X>=1,h>0,M>=h,h<=X*(M-h),h*(M-h)<=M*L],h<=L*(X+1))
verify('nonzero determinant growth',[L>=1,U>=0,V>=0,Q>=1,U<=L,V<=L,Q<=L,g>=1,g<=L*L],U+V+Q*g*g<=4*L**5)
verify('proportional growth',[L>=1,U>=0,U<=L,A>=1,A<=L,B>=1,B<=L,Q>=1,Q<=L,g>=1,g<=L],g*g*U+A*Q*(A+B)<=4*g*L**5)
