// Variant of Peak.cs: split on the excess after crediting eligible high runs.
using System;
using System.Diagnostics;
using System.IO;
using System.Collections.Generic;
using System.Numerics;

public sealed class Window {
    readonly int N,p,T,s,M,rho,lim,seconds,rhoNet,baseFee;
    readonly int[] primes,needs,inv,isolated,partial;
    readonly int sizeCap;
    readonly int rigid,rigidSign;
    readonly int[] bounds;
    readonly int[] span;
    readonly int[,,] gains, aligned;
    readonly long floorTrace;
    readonly int[][] input;
    readonly int[,] maxC,maxE,maxS;
    readonly int[] price;
    readonly int[,] minGain,minNet;
    readonly int[][] credit;
    readonly int[] digitNet, moduli, tinv;
    readonly bool closeCheck,allDigits;
    readonly int[] atEquality;
    readonly bool runArc=Environment.GetEnvironmentVariable("BF_RUN_ARC")=="1";
    readonly bool widthArc=Environment.GetEnvironmentVariable("BF_WIDTH")=="1";
    readonly bool compact=Environment.GetEnvironmentVariable("BF_COMPACT")=="1";
    readonly bool early13=Environment.GetEnvironmentVariable("BF_EARLY13")=="1";
    readonly bool near7=Environment.GetEnvironmentVariable("BF_NEAR7")=="1";
    readonly bool useContext=Environment.GetEnvironmentVariable("BF_CONTEXT")=="1";
    int[] context;
    readonly Stopwatch timer=Stopwatch.StartNew();
    long calls,offers,accepted,ints,atoms,peaks,saved,joins;
    int next;
    const int INF=999999;
    enum Kind { A,I,R,P,G }
    struct Cache {
        public int z,area,energy,a,b,d,e;
        public long moment;
    }
    Cache recent;
    struct Node {
        public readonly string w;
        public readonly int m,j,c,g,sign,key;
        public int net;
        public Cache q;
        public readonly BigInteger a,b,d,e;
        public Node(string word,int mass,BigInteger A,BigInteger B,BigInteger D,BigInteger E,int ray,int gain,int end) {
            q=default(Cache);
            net=0;w=word; m=mass; j=w.Length; c=m-j; g=gain; sign=end; key=ray;
            a=A; b=B; d=D; e=E;
        }
    }
    readonly List<Node> A=new List<Node>(),I=new List<Node>(),R=new List<Node>(),P=new List<Node>(),G=new List<Node>();
    readonly List<Node>[] byI,byG;
    readonly List<Node>[] agenda;
    readonly List<Kind>[] kinds;
    bool stream;

    static int[] Parse(string line) {
        return Array.ConvertAll(line.Split(' '),int.Parse);
    }
    public Window(int B,int prime,int sec,string path) {
        seconds=sec;
        N=B*(B+1); p=prime; T=N/p;
        if(p*T!=N||T%p==0||B>1000||p>100||B<4)throw new ArgumentException();
        inv=new int[p];
        for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
        string[] lines=File.ReadAllLines(path);
        primes=Parse(lines[0]); needs=Parse(lines[1]);
        input=new int[lines.Length-2][];
        if(input.Length!=1)throw new Exception("single row only");
        sizeCap=int.Parse(Environment.GetEnvironmentVariable("BF_NODES")??"3000000");
        isolated=new int[primes.Length];
        partial=Parse(Environment.GetEnvironmentVariable("BF_PARTIAL"));
        if(partial.Length!=primes.Length)throw new Exception("partial");
        for(int i=0;i<primes.Length;i++) {
            int q=primes[i],a=2;
            while(q%a!=0)++a;
            isolated[i]=q*a;
            if(input.Length!=1||q>10000)throw new Exception("prime power");
        }
        for(int i=0;i<input.Length;i++) {
            int[] r=Parse(lines[i+2]);
            input[i]=r; s=Math.Max(s,r[0]); lim=Math.Max(lim,2*r[0]-r[1]);
        }
        if(input.Length==1&&input[0].Length==primes.Length+5)
            for(int i=0;i<primes.Length;i++) {
                int n=input[0][5+i];
                if(Math.Abs(n)+1==input[0][2] && n!=0) {
                    bool primePower=false;
                    for(int k=2;k*k<=primes[i];k++)if(primes[i]%k==0)primePower=true;
                    if(!primePower){rigid=primes[i]; rigidSign=Math.Sign(n);}
                }
            }
        M=2*s;
        if(near7&&(B!=272||prime!=17||lines[0]!="3 7 13 16 17"||
            s!=243||input[0][3]!=-18||input[0][6]!=-50||input[0][7]!=50))
            throw new Exception("near7 row");
        string extra=Environment.GetEnvironmentVariable("BF_PROJECTION");
        if(!string.IsNullOrEmpty(extra)) {
            if(input.Length!=1)throw new Exception("projection needs one row");
            bounds=Parse(extra);
            span=new int[M+1];
            gains=new int[2,M+1,M+1];aligned=new int[2,M+1,M+1];
            span[0]=gains[0,0,0]=gains[1,0,0]=1;
            floorTrace=4L*s*s*s*s-48L*bounds[0];
        }
        // Minimal resonant excess from the unanchored ratio zero.
        int[] dist=new int[p+1];
        for(int i=1;i<=p;i++)dist[i]=INF;
        for(int h=0;h<p;h++)for(int x=0;x<p;x++)for(int r=p;r<=s;r+=p) {
            int u=(x+r/p*inv[T%p])%p;
            int y=u==0?p:inv[u];
            dist[y]=Math.Min(dist[y],dist[x]+r-1);
        }
        rho=dist[p];
        credit=new int[s+1][];
        for(int r=1;r<=s;r++) {
            credit[r]=new int[primes.Length];
            int k=-1,total=r-1;
            for(int i=0;i<primes.Length;i++)if(r%primes[i]==0) {
                k=i;credit[r][i]=primes[i]-1;total-=primes[i]-1;
            }
            if(total<0)throw new Exception("bad allocation");
            if(k>=0)credit[r][k]+=total;
        }
        string caps=Environment.GetEnvironmentVariable("BF_DISCOUNTS");
        string alloc=Environment.GetEnvironmentVariable("BF_ALLOC");
        if(!string.IsNullOrEmpty(alloc)) {
            if(!((B==272&&prime==17)||(B==220&&prime==13))||!string.IsNullOrEmpty(caps))
                throw new Exception("allocation");
            allDigits=true;
            if(Environment.GetEnvironmentVariable("BF_TIGHT")=="1") {
                if(lines[0]!=(B==272?"3 7 13 16 17":"4 5 11 13 17"))throw new Exception("powers");
                atEquality=new int[primes.Length];
                int[] row=input[0];
                for(int i=0;i<primes.Length;i++){
                    int q=primes[i],k=row[1],n=Math.Abs(row[5+i]);
                    atEquality[i]=q==16?Math.Max(15,4*k-n+11):
                        q==4?Math.Max(3,2*k-n+1):(q-1)*Math.Max(1,k-n);
                    if(early13&&q==13) {
                        if(B!=272||s!=243||k<52||row[2]>53||row[5+i]!=50||needs[i]!=48)
                            throw new Exception("13 endpoint");
                        continue;
                    }
                    if(atEquality[i]<needs[i])throw new Exception("equality fees");
                }
            }
            int[] a=Parse(alloc);
            if(a.Length!=s*needs.Length)throw new Exception("allocation length");
            for(int r=1;r<=s;r++) {
                int left=r-1;
                for(int i=0;i<needs.Length;i++){
                    int fee=a[(r-1)*needs.Length+i];
                    if(fee<0)throw new Exception("negative fee");
                    credit[r][i]=fee;left-=fee;
                }
                if(left<0)throw new Exception("overlap");
            }
        }
        digitNet=new int[s+1];
        moduli=new int[needs.Length]; tinv=new int[needs.Length];
        if(!string.IsNullOrEmpty(caps)) {
            closeCheck=true;
            int[] amounts=Parse(caps);
            if(amounts.Length!=(s+1)*needs.Length)throw new Exception("amounts");
            for(int i=0;i<needs.Length;i++) {
                moduli[i]=isolated[i]/primes[i];
                for(int f=1;f<moduli[i];f++)
                    if((long)f*(N/primes[i])%moduli[i]==1)tinv[i]=f;
                if(tinv[i]==0)throw new Exception("inverse");
                for(int r=1;r<=s;r++) {
                    int val=amounts[i*(s+1)+r];
                    if(val<0||val>credit[r][i])throw new Exception("discount");
                    credit[r][i]=val;
                }
            }
        }
        for(int r=1;r<=s;r++){
            digitNet[r]=r-1;
            for(int i=0;i<needs.Length;i++)digitNet[r]-=Math.Min(needs[i],credit[r][i]);
            if(digitNet[r]<0)throw new Exception("net");
        }
        foreach(int z in needs)baseFee+=z;
        if(lim<baseFee)throw new Exception("trivial fees");
        for(int i=1;i<=p;i++)dist[i]=INF;
        for(int h=0;h<p;h++)for(int x=0;x<p;x++)for(int r=p;r<=s;r+=p) {
            int u=(x+r/p*inv[T%p])%p;
            int y=u==0?p:inv[u],v=r-1;
            for(int i=0;i<needs.Length;i++)v-=Math.Min(needs[i],credit[r][i]);
            dist[y]=Math.Min(dist[y],dist[x]+v);
        }
        rhoNet=dist[p];
        if(allDigits)Console.WriteLine("Cyclic fees {0} net cap {1} rhoNet {2}",baseFee,lim-baseFee,rhoNet);
        // Type 0 integral, 1 light. Higher indices relax the absolute
        // height change by g. These maxima may come from different rows.
        maxC=new int[M+1,M+1];maxE=new int[M+1,M+1];maxS=new int[M+1,M+1];
        for(int g=0;g<=M;g++)for(int j=0;j<=M;j++) {
            int mc=-1,me=0,ms=0;
            foreach(int[] r in input) {
                int outside=Math.Max(Math.Abs(r[3])-g,0);
                int k=Math.Max(r[1],j+outside);
                if(k>r[2])continue;
                mc=Math.Max(mc,2*r[0]-k);me=Math.Max(me,r[4]);
                ms=Math.Max(ms,r[0]-Math.Max(0,outside-1)/2);
            }
            maxC[g,j]=mc;maxE[g,j]=me;maxS[g,j]=ms;
        }
        price=new int[M+1];minGain=new int[2,M+1];minNet=new int[2,M+1];
        for(int i=1;i<=M;i++){price[i]=INF;for(int j=0;j<=1;j++)minGain[j,i]=minNet[j,i]=INF;}
        agenda=new List<Node>[M+1];kinds=new List<Kind>[M+1];
        for(int i=0;i<=M;i++){agenda[i]=new List<Node>();kinds[i]=new List<Kind>();}
        byI=new List<Node>[p+1];byG=new List<Node>[p+1];
        for(int i=0;i<=p;i++){byI[i]=new List<Node>();byG[i]=new List<Node>();}
        Console.WriteLine("M={0} cap={1} rho={2}",M,lim,rho);
    }

    void Report(string label) {
        Console.WriteLine("{0} {1:F1}s join {2} calls {3} kept {4}/{5} I {6} A {7} G {8} stored {9}",
            label,timer.Elapsed.TotalSeconds,joins,calls,accepted,offers,ints,atoms,peaks,saved);
    }
    void Tick() {
        if((++calls&32767)==0) {
            if(timer.Elapsed.TotalSeconds>seconds)throw new TimeoutException("unfinished search");
            if(timer.Elapsed.TotalSeconds>=next){Report("working");next+=30;}
        }
    }
    // Checks on a known contiguous subword.
    readonly int[] fees=new int[16];
    // Upper credit on a substring. For a pole, only open or vanishing
    // maximal high intervals count. For equality, prorate the total
    // payment for the necessary number of high / partially high digits.
    int Discount(string w,int i) {
        int q=primes[i],l=w.Length,eq=0,eligible=0;
        if(early13&&q==13) {
            int L=0,R=0;
            for(int t=0;t<l&&w[t]%13==0;t++)L+=credit[w[t]][i];
            for(int t=l-1;t>=0&&w[t]%13==0;t--)R+=credit[w[t]][i];
            return Math.Max(L,R);
        }
        int mod=q%2==0?2:q,T2=N/q%mod;
        T2=T2*T2%mod;
        for(int t=0;t<l;) {
            int r=w[t];
            if(r%q!=0) {
                if(q==16)eq+=r%2!=0?0:r%4!=0?1:r%8!=0?2:3;
                if(q==4&&r%2==0)eq++;
                t++;continue;
            }
            int a=t,amt=0,x=1,y=0;
            while(t<l&&w[t]%q==0) {
                r=w[t++];
                int z=(r/q*x+T2*y)%mod;
                y=x;x=z;
                eq+=q-1;amt+=credit[r][i];
            }
            if(a==0||t==l||x==0)eligible+=amt;
        }
        return Math.Max(eligible,(eq*needs[i]+atEquality[i]-1)/atEquality[i]);
    }
    int lastNet;
    int Test(string w,int m,int g,bool anchor,int reserve) {
        offers++;
        int j=w.Length,c=m-j,h=maxC[g,j],e=maxE[g,j],sideLimit=maxS[g,j];
        if(c+reserve>h||anchor&&2L*w[0]*w[0]*w[0]>e)return -1;
        // At equality |n_q|=k-1 the only q-high is the first
        // run from its own end. Here a subword can be reversed.
        if(rigid!=0) {
            bool seen=false;
            for(int t=0;t<j;t++)if(w[t]%rigid==0) {
                if(seen||t!=0&&t!=j-1||2*w[t]>s||
                    (w[t]/rigid+rigidSign*(N/rigid))%rigid!=0)return -1;
                seen=true;
            }
        }
        int a=0,b=0,sg=1,z=0;
        long area=0,eng=0,lin=0;
        for(int i=0;i<primes.Length;i++)fees[i]=needs[i];
        for(int t=0;t<j;t++) {
            int r=w[t];
            if((long)r*r*r>2L*e)return -1;
            int y=z+sg*r;
            if(sg==1)a+=r;else b+=r;
            eng+=sg*((long)y*y*y-(long)z*z*z);area+=r*(y+z);
            if(bounds!=null)lin+=3L*r*(y+z)*(2*(a+b)-r-m)+(long)sg*r*r*r;
            z=y;sg=-sg;
            if(atEquality!=null)continue;
            int[] add=credit[r];
            for(int i=0;i<primes.Length;i++) {
                if(fees[i]<=0||(add[i]==0&&(!closeCheck||r%primes[i]!=0)))continue;
                int q=primes[i];
                // A singleton not at a boundary cannot witness a pole
                // after a non-high unless its digit is divisible by p*q.
                if(allDigits)fees[i]-=add[i];
                else if(closeCheck) {
                    if(t>0&&w[t-1]%q==0)continue;
                    int u=t,x=1,prev=0,pay=0;
                    while(u<j&&w[u]%q==0) {
                        int high=w[u++];
                        int nx=((high/q)*tinv[i]*x+prev)%moduli[i];
                        prev=x;x=nx;
                        pay+=credit[high][i];
                    }
                    fees[i]-=t==0||u==j||x==0?pay:partial[i]*(u-t);
                }else if(t==0||t+1==j||w[t-1]%q==0||w[t+1]%q==0||r%isolated[i]==0)
                    fees[i]-=add[i];
                else fees[i]-=partial[i];
            }
        }
        if(a>sideLimit||b>sideLimit||anchor&&w[0]*2>s)return -1;
        long az=Math.Abs(z);
        long returned=area+az*z;
        long E=eng+az*az*az;
        if(!anchor) E-=3*returned*returned/(4*(m+az));
        if(E>e)return -1;
        if(bounds!=null) {
            if(runArc) {
                long R=M-m,P=Math.Min(R,h-c+3);
                if(P<az)return -1;
                long score=4*eng-6*z*area+3L*m*z*z+P*P*(3*R-2*P);
                long lower=Math.Max(0,2*Math.Abs(area-(long)m*z)-(2*R*P-P*P-az*az));
                if(4L*M*score-3*lower*lower<4*floorTrace)return -1;
                if(widthArc) {
                    long width=(Math.Min(R,h-c+4)+az)/2,gap=width-az;
                    long t=Math.Abs(area-(long)m*z);
                    long cap=4*eng-6*z*area+3L*m*z*z+3*(m-az)*gap*gap+6*t*gap+
                        width*width*(3*(R+az)-4*width)-az*az*az;
                    long loss=Math.Max(0,(m-az)*gap+t-(R+az-2*width)*width);
                    if(M*cap-3*loss*loss<floorTrace)return -1;
                }
            }
            long u=s-a,v=s-b,w0=z;
            long ar=area+2*v*v-w0*w0;
            long t0=8L*s*(eng+2*v*v*v-w0*w0*w0)-3*ar*ar;
            if(t0<floorTrace) {
                ar=area+w0*w0-2*u*u;
                long t1=8L*s*(eng+w0*w0*w0+2*u*u*u)-3*ar*ar;
                if(t1<floorTrace)return -1;
            }
            long norm=eng-(3*area*area+4*m-1)/(4*m);
            long dist=Math.Max(0,Math.Max(Math.Abs(lin)-12L*bounds[2],12L*bounds[1]-Math.Abs(lin)));
            if(dist*dist>4L*(e-norm)*((long)M*M*M-(long)m*m*m))return -1;
        }
        if(atEquality!=null) {
            for(int i=0;i<primes.Length;i++)if(needs[i]>0) {
                c+=Math.Max(0,needs[i]-Discount(w,i));
                if(c>h)return -1;
            }
        }else for(int i=0;i<primes.Length;i++)if(fees[i]>0)c+=fees[i];
        if(c+(reserve==0?0:rhoNet)>h)return -1;
        if(compact)recent=new Cache{z=z,area=(int)area,energy=(int)eng,moment=lin};
        lastNet=c-baseFee;
        accepted++;
        return c;
    }
    int Ray(BigInteger a,BigInteger b) {
        int x=(int)(a%p),y=(int)(b%p);
        if(x<0)x+=p;if(y<0)y+=p;
        if(x==0&&y==0)throw new Exception("imprimitive");
        return y==0?p:x*inv[y]%p;
    }
    int Kernel(BigInteger a,BigInteger b){return Ray(-b,a);}
    bool Short(int net) { return 2*net<=lim-baseFee; }
    bool Wanted() { return stream!=Short(lastNet); }
    void Emit(Kind k,Node x) {
        x.net=x.j==0?0:lastNet;
        if(compact){
            if(x.j!=0)x.q=recent;
            int mod=p*p;
            x.q.a=((int)(x.a%mod)+mod)%mod;
            x.q.b=((int)(x.b%mod)+mod)%mod;
            x.q.d=((int)(x.d%mod)+mod)%mod;
            x.q.e=((int)(x.e%mod)+mod)%mod;
        }
        // Store lengths incremented by one, so 0 means missing.
        if(bounds!=null&&k==Kind.I) {
            if(x.m==M&&x.a+x.b!=x.d+x.e)return;
            span[x.m]=Math.Max(span[x.m],x.j+1);
        }
        if(Short(x.net)) {
            if(stream)return;
            if(++saved>sizeCap)throw new InvalidOperationException("small table");
            agenda[x.m].Add(x);kinds[x.m].Add(k);
        }else {
            if(!stream)return;
            Large(k,x);
        }
    }
    void Atom(Node x) {
        atoms++;
        price[x.j]=Math.Min(price[x.j],x.c);
        Emit(Kind.A,x);
    }
    // Cheap version of a subset of Test. All passing words still face
    // the complete digit scan. Here r=0 means no final digit.
    bool Possible(ref Node x,ref Node y,int r,int g,bool anchor) {
        int m=x.m+y.m+r,j=x.j+y.j+(r==0?0:1),h=maxC[g,j],e=maxE[g,j];
        if(m-j>h||r*r*(long)r>2L*e)return false;
        int u=x.q.z,sg=x.j%2==0?1:-1;
        int z=u+sg*y.q.z;
        long ab=sg*y.q.area+2L*u*y.m;
        long area=ab+x.q.area;
        long eng=x.q.energy+(long)y.q.energy+3L*u*(ab-u*y.m);
        long lin=x.q.moment+sg*y.q.moment+3L*(x.m*ab-(long)y.m*x.q.area);
        if(r!=0){
            int sign=(j%2==1?1:-1);
            long ext=(2*z+sign*r)*(long)r;
            lin+=sign*(long)r*r*r+3L*((m-r)*ext-r*area);
            eng+=(long)r*r*r+3L*z*(ext-z*r);
            area+=ext;
            z+=sign*r;
        }
        long az=Math.Abs(z);
        if(m+az>2*maxS[g,j])return false;
        long ret=area+az*z,en=eng+az*az*az;
        if(!anchor)en-=3*ret*ret/(4*(m+az));
        if(en>e)return false;
        if(bounds==null)return true;
        long norm=eng-(3*area*area+4*m-1)/(4*m);
        long dist=Math.Max(0,Math.Max(Math.Abs(lin)-12L*bounds[2],12L*bounds[1]-Math.Abs(lin)));
        if(dist*dist>4L*(e-norm)*((long)M*M*M-(long)m*m*m))return false;
        if(!runArc||!widthArc)return true;
        long R=M-m,width=(Math.Min(R,h-(m-j)+4)+az)/2,gap=width-az;
        long t=Math.Abs(area-(long)m*z);
        long cap=4*eng-6*z*area+3L*m*z*z+3*(m-az)*gap*gap+
            6*t*gap+width*width*(3*(R+az)-4*width)-az*az*az;
        long loss=Math.Max(0,(m-az)*gap+t-(R+az-2*width)*width);
        return M*cap-3*loss*loss>=floorTrace;
    }
    int First(ref Node x,ref Node y,bool rise){
        int k=rise?x.q.b:x.q.d;
        int a=(y.q.a*x.q.a+y.q.b*k)%(p*p);
        int d=(y.q.d*x.q.a+y.q.e*k)%p;
        if(a%p!=0||d==0)throw new Exception("compact alignment");
        return (p-d*(T%p)*inv[a/p]%p)%p;
    }
    // Before a large I, charge the short G (or just the input ray
    // of an R) and any integral atoms prepended by subsequent Cat.
    // Stop at rhoNet since a nonsingleton atom already costs that.
    void Context(){
        if(!compact||!near7)throw new Exception("context needs compact negative climb");
        context=new int[p+1];
        for(int i=0;i<p;i++)context[i]=rhoNet;
        foreach(Node h in G)context[h.key]=Math.Min(context[h.key],h.net);
        for(int j=0;j<p;j++)for(int i=0;i<=p;i++)for(int r=p;r<=s;r+=p){
            int dest=Ray((r/p)*(i==p?1:i)+T*(i==p?0:1),T*(i==p?1:i));
            context[dest]=Math.Min(context[dest],context[i]+digitNet[r]);
        }
        Console.WriteLine("Context minima "+string.Join(" ",context));
    }
    void Cat(Node x,Node y) {
        Tick();
        int m=x.m+y.m;
        if(x.c+y.c>maxC[0,x.j+y.j])return;
        int extra=0;
        if(context!=null) {
            int a0=(y.q.a*x.q.a+y.q.b*x.q.d)%p;
            int b0=(y.q.a*x.q.b+y.q.b*x.q.e)%p;
            if(a0==0&&b0==0)throw new Exception("singular context");
            extra=context[a0==0?p:(p-b0)*inv[a0]%p];
            if(x.net+y.net+extra+baseFee>lim)return;
        }
        if(compact&&!Possible(ref x,ref y,0,0,false))return;
        string w=x.w+y.w;
        if(Test(w,m,0,false,0)<0||!Wanted())return;
        if(lastNet+extra+baseFee>lim)return;
        BigInteger a=y.a*x.a+y.b*x.d,b=y.a*x.b+y.b*x.e;
        Node z=new Node(w,m,a,b,y.d*x.a+y.e*x.d,y.d*x.b+y.e*x.e,Kernel(a,b),0,0);
        Emit(Kind.I,z);
    }
    void Wrap(Node x,Node y) {
        Tick();
        int m=x.m+y.m,c=x.c+y.c,j=x.j+y.j;
        int cap=maxC[1,j+1];
        if(cap<c)return;
        int room=Math.Min(s,Math.Min(M-m,cap-c+1));
        if(room<1)return;
        BigInteger a=0,b=0,d=0,e=0;
        int first;
        bool pending=compact;
        if(compact)first=First(ref x,ref y,false);
        else {
            a=y.a*x.a+y.b*x.d;d=y.d*x.a+y.e*x.d;
            if(a%p!=0||d%p==0)throw new Exception("resonance");
            first=(p-(int)(d%p)*(T%p)*inv[(int)(a/p%p)]%p)%p;
            b=y.a*x.b+y.b*x.e;e=y.d*x.b+y.e*x.e;
        }
        int slack=Math.Min(cap-baseFee,stream?lim-baseFee:(lim-baseFee)/2)-x.net-y.net;
        if(slack<0)return;
        bool only=cap-baseFee-x.net-y.net<rhoNet||c+rho>cap;
        if(only&&first==0)return;
        for(int r=only?first:1;r<=room;r+=only?p:1) {
            if(r%p==0)continue;
            bool ok=r%p==first;
            if(digitNet[r]>slack-(ok?0:(!stream?0:rhoNet)))continue;
            if(!ok&&(c+r-1+rho>cap||x.net+y.net+digitNet[r]+rhoNet+baseFee>cap))continue;
            if(compact&&!Possible(ref x,ref y,r,ok?0:1,false))continue;
            string w=x.w+y.w+(char)r;
            if(Test(w,m+r,ok?0:1,false,ok?0:rho)<0)continue;
            if(!Wanted())continue;
            if(pending){
                a=y.a*x.a+y.b*x.d;d=y.d*x.a+y.e*x.d;
                b=y.a*x.b+y.b*x.e;e=y.d*x.b+y.e*x.e;
                pending=false;
            }
            int den=ok?p*p:p;
            BigInteger aa=(r*a+N*d)/den,bb=(r*b+N*e)/den;
            Node z=new Node(w,m+r,aa,bb,N*a/den,N*b/den,ok?Kernel(aa,bb):0,0,0);
            if(ok)Atom(z);else Emit(Kind.P,z);
        }
    }
    // Negative endpoint, where the required changes at 7 and 17
    // are +50 and +18. Each light can add at most one to the height.
    bool Feasible7(string w) {
        int slack=input[0][2]-50;
        BigInteger a=1,b=-1;
        foreach(int r in w) {
            BigInteger u=r*a+N*b,v=N*a;
            int used=2;
            while(used>0&&u%7==0&&v%7==0){u/=7;v/=7;used--;}
            slack-=used;
            if(slack<0)return false;
            a=u;b=v;
        }
        return true;
    }
    void Ascend(Node x,Node y) {
        Tick();
        int m=x.m+y.m,c=x.c+y.c,j=x.j+y.j;
        int cap=maxC[x.g+1,j+1];
        if(cap<c)return;
        int room=Math.Min(s,Math.Min(M-m,cap-c+1));
        if(room<1)return;
        if(bounds!=null&&stream&&!near7) {
            // Record the aligned inputs for a possible central zero.
            // In the second pass with two short children, the final r
            // may be short too, so record before applying the mass split.
            int side=x.sign<0?1:0;
            if(j+1>aligned[side,x.g,m]&&Test(x.w+y.w,m,x.g,true,0)>=0)
                aligned[side,x.g,m]=j+1;
        }
        BigInteger a=0,d=0;
        int first;
        bool pending=compact;
        if(compact)first=First(ref x,ref y,true);
        else {
            a=y.a*x.a+y.b*x.b;d=T*(y.d*x.a+y.e*x.b);
            if(a%p!=0||d%p==0)throw new Exception("ascent");
            a/=p;
            first=Ray(-d,a);
            if(first==p)first=0;
        }
        int slack=Math.Min(cap-baseFee,stream?lim-baseFee:(lim-baseFee)/2)-x.net-y.net;
        if(slack<0)return;
        bool only=cap-baseFee-x.net-y.net<rhoNet||c+rho>cap;
        if(only&&first==0)return;
        for(int r=only?first:1;r<=room;r+=only?p:1) {
            if(r%p==0)continue;
            bool ok=r%p==first;
            if(digitNet[r]>slack-(ok?0:(!stream?0:rhoNet)))continue;
            if(!ok&&(c+r-1+rho>cap||x.net+y.net+digitNet[r]+rhoNet+baseFee>cap))continue;
            if(compact&&!Possible(ref x,ref y,r,x.g+(ok?1:0),true))continue;
            string w=x.w+y.w+(char)r;
            int g=x.g+(ok?1:0),net=Test(w,m+r,g,true,ok?0:rho);
            if(net<0||!Wanted())continue;
            if(near7&&!Feasible7(w))continue;
            if(pending) {
                a=(y.a*x.a+y.b*x.b)/p;d=T*(y.d*x.a+y.e*x.b);
                pending=false;
            }
            if(ok) {
                int h=x.sign<0?1:0;
                minGain[h,g]=Math.Min(minGain[h,g],c+r-1);
                minNet[h,g]=Math.Min(minNet[h,g],net);
                if(bounds!=null)gains[h,g,m+r]=Math.Max(gains[h,g,m+r],j+2);
                peaks++;
                if(near7&&g==18)continue;
            }
            BigInteger aa=r*a+d,bb=N*a;
            if(ok){aa/=p;bb/=p;}
            Emit(Kind.G,new Node(w,m+r,aa,bb,0,0,Ray(aa,bb),g,x.sign));
        }
    }

    void Join(Kind k,Node x,List<Node> others,bool reverse) {
        int top=M-x.m-(k==Kind.I?0:1);
        foreach(Node y in others) {
            if(stream) {
                if(y.net+x.net+baseFee>lim)break;
                if(y.m>top)continue;
            }else {
                if(y.m>top)break;
                if(!Short(x.net+y.net))continue;
            }
            joins++;
            Node l=reverse?y:x,r=reverse?x:y;
            if(k==Kind.I)Cat(l,r);
            else if(k==Kind.P)Wrap(l,r);
            else Ascend(l,r);
        }
    }
    void Large(Kind k,Node x) {
        if(k==Kind.A)Join(Kind.I,x,I,false);
        if(k==Kind.I) {
            ints++;
            Join(Kind.I,x,A,true);
            if(x.key==p)Join(Kind.P,x,P,true);
            Join(Kind.G,x,byG[x.key],true);
        }
        if(k==Kind.P)Join(Kind.P,x,R,false);
        if(k==Kind.G)Join(Kind.G,x,byI[x.key],false);
    }
    readonly Dictionary<List<Node>,List<Node>[]> bins=new Dictionary<List<Node>,List<Node>[]>();
    void Index(List<Node> list,Node x) {
        list.Add(x);
        List<Node>[] cells;
        if(!bins.TryGetValue(list,out cells))bins[list]=cells=new List<Node>[(lim-baseFee)/2+1];
        if(cells[x.net]==null)cells[x.net]=new List<Node>();
        cells[x.net].Add(x);
    }
    void SmallJoin(Kind k,Node x,List<Node> list,bool reverse) {
        List<Node>[] cells;
        if(!bins.TryGetValue(list,out cells))return;
        for(int u=0;u<cells.Length-x.net;u++)if(cells[u]!=null)
            Join(k,x,cells[u],reverse);
    }
    void Small(Kind k,Node x) {
        if(k==Kind.A) {
            SmallJoin(Kind.I,x,I,false);
            Index(A,x);
        }
        if(k==Kind.I) {
            ints++;
            SmallJoin(Kind.I,x,A,true);
            if(x.key==p) {
                SmallJoin(Kind.P,x,P,true);
                Index(R,x);
            }
            SmallJoin(Kind.G,x,byG[x.key],true);
            Index(I,x);Index(byI[x.key],x);
        }
        if(k==Kind.P) {
            SmallJoin(Kind.P,x,R,false);
            Index(P,x);
        }
        if(k==Kind.G) {
            SmallJoin(Kind.G,x,byI[x.key],false);
            G.Add(x);Index(byG[x.key],x);
        }
    }
    void Seeds() {
        // The two empty prefixes already have unit top.
        foreach(int sign in new int[]{1,-1})
            if(!near7||sign==-1)Emit(Kind.G,new Node("",0,1,sign,0,0,Ray(1,sign),0,sign));
        Emit(Kind.I,new Node("",0,1,0,0,1,Kernel(1,0),0,0));
        // Identity kernel has x=0, not y=0. Set with the kernel routine.
        for(int r=1;r<=s;r++) {
            string w=((char)r).ToString();
            if(r%p==0) {
                if(Test(w,r,0,false,0)<0)continue;
                Atom(new Node(w,r,r/p,T,T,0,Kernel(r/p,T),0,0));
            }else if(Test(w,r,1,false,rho)>=0)
                Emit(Kind.P,new Node(w,r,r,N,N,0,0,0,0));
        }
    }
    void Seed() {
        Seeds();
        for(int m=0;m<=M;m++) {
            for(int u=0;u<agenda[m].Count;u++)Small(kinds[m][u],agenda[m][u]);
            agenda[m]=null;kinds[m]=null;
        }
        bins.Clear();
        Report("small");
        Console.WriteLine("A={0} P={1} I={2} R={3} G={4}",A.Count,P.Count,I.Count,R.Count,G.Count);
        if(!string.IsNullOrEmpty(Environment.GetEnvironmentVariable("BF_DYADIC"))) {
            Dyadic("A",A); Dyadic("R",R); Dyadic("I",I); Dyadic("P",P); Dyadic("G",G);
        }
    }
    void Dyadic(string label,List<Node> list) {
        int[] best=new int[M+1],count=new int[M+1],total=new int[M+1];
        string[] word=new string[M+1];
        int max=0;
        for(int i=0;i<=M;i++)best[i]=INF;
        foreach(Node x in list) {
            int val=0;
            foreach(int r in x.w)val+=r%2==1?2:r%4==2?1:0;
            max=Math.Max(max,val);
            if(val*(lim-baseFee)>=59*x.net)count[val]++;
            total[val]++;
            if(best[val]>x.net){best[val]=x.net;word[val]=x.w;}
        }
        Console.WriteLine(label+" Max "+max);
        for(int i=0;i<=max;i++)if(total[i]>0)Console.WriteLine("{0} {1} {2} {3} {4} {5}",
            label,i,best[i],count[i],total[i],string.Join(",",Array.ConvertAll(word[i].ToCharArray(),c=>(int)c)));
    }
    static string ListCosts(int[,] values,int end,int M) {
        string s="";
        for(int i=1;i<=M&&values[end,i]!=INF;i++)s+=" "+values[end,i];
        return s;
    }
    int Center(int n) {
        int win=0;
        for(int f=Math.Max(n,0);f<=M&&f-n<=M;f++) {
            int b=f-n;
            if(minGain[0,f]+minGain[1,b]>lim)break;
            int vI=0,vZ=0;
            for(int a=0;a<=M;a++)
                for(int z=0;z<=M-a;z++) {
                    int left=gains[0,f,a],right=gains[1,b,z],gap=M-a-z;
                    if(left!=0&&right!=0&&span[gap]!=0)
                        vI=Math.Max(vI,left+right+span[gap]-3);
                    left=aligned[0,f,a];right=aligned[1,b,z];
                    if(left!=0&&right!=0&&gap<=s&&gap%p!=0)
                        vZ=Math.Max(vZ,left+right-1);
                }
            Console.WriteLine("center {0} {1} max I {2} max zero {3}",f,b,vI,vZ);
            win=Math.Max(win,Math.Max(vI,vZ));
        }
        return win;
    }
    void Decide() {
        int[] il=new int[lim+1];
        for(int c=1;c<=lim;c++) {
            il[c]=il[c-1];
            for(int j=1;j<=M;j++)if(price[j]<=c) {
                if(price[j]==0)throw new Exception("nonpositive cost");
                il[c]=Math.Max(il[c],j+il[c-price[j]]);
            }
        }
        string str="";
        for(int j=1;j<=M;j++)if(price[j]!=INF)str+=" "+j+"="+price[j];
        Console.WriteLine("atom minima"+str);
        for(int h=0;h<2;h++)
            Console.WriteLine("end {0} costs{1} net{2}",h,ListCosts(minGain,h,M),ListCosts(minNet,h,M));
        int left=0;
        foreach(int[] row in input) {
            int c=row[0]*2-row[1],n=row[3];
            int imax=il[c],z=2+c/rho;
            bool ok=false;
            for(int h=Math.Max(0,n);h<=M&&h-n<=M;h++) {
                if(minGain[0,h]+minGain[1,h-n]>c||minNet[0,h]>c||minNet[1,h-n]>c)break;
                if(imax+z+h+(h-n)>=row[1]){ok=true;break;}
            }
            if(bounds!=null&&Center(n)<row[1])ok=false;
            if(ok) {
                left++;
                if(left<=50)Console.WriteLine("undecided {0} I<={1}",string.Join(" ",row),imax);
            }
        }
        Console.WriteLine("undecided {0} of {1}",left,input.Length);
    }
    public void Run() {
        next=30;
        Seed();
        if(!string.IsNullOrEmpty(Environment.GetEnvironmentVariable("BF_PREP"))) {
            Report("partial preparation only");return;
        }
        stream=true;
        if(useContext)Context();
        Comparison<Node> cmp=(x,y)=>x.net.CompareTo(y.net);
        A.Sort(cmp);I.Sort(cmp);P.Sort(cmp);R.Sort(cmp);G.Sort(cmp);
        for(int h=0;h<=p;h++){byI[h].Sort(cmp);byG[h].Sort(cmp);}
        Seeds();
        foreach(Node x in A)foreach(Node y in I) {
            if(x.net+y.net+baseFee>lim)break;
            if(x.m+y.m<=M)Cat(x,y);
        }
        Report("cat");
        foreach(Node x in P)Join(Kind.P,x,R,false);
        Report("wrap");
        foreach(Node x in G)Join(Kind.G,x,byI[x.key],false);
        Report("finished");
        if(near7){
            Console.WriteLine("negative end costs"+ListCosts(minGain,1,M));
            Console.WriteLine("undecided {0} of 1",minGain[1,18]==INF?0:1);
            return;
        }
        Decide();
    }
}
