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
    readonly bool group285=Environment.GetEnvironmentVariable("BF_NET285")=="1";
    readonly bool ray220=Environment.GetEnvironmentVariable("BF_RAY220")=="1";
    // Projective costs for the 196 row at 220. f is twice the
    // potential. Lines are (1,r) for 0 <= r < q, then (0,1).
    readonly bool matrix220=Environment.GetEnvironmentVariable("BF_MATRIX220")=="1";
    ProjectiveFee[] projective;
    sealed class ProjectiveFee {
        int q,b,eta,N;
        int[] f,inv;
        long precision;
        public ProjectiveFee(int p,int price,int loss,int[] fx,int n,int[][] weights,int index){
            q=p;b=price;f=fx;N=n;eta=(b+loss-1)/loss;
            inv=new int[q];
            for(int i=1;i<q;i++)for(int j=1;j<q;j++)if(i*j%q==1)inv[i]=j;
            if(f.Length!=q+1||f[0]!=0||f[q]!=2*b||N%q!=0||N/q%q==0)throw new Exception("potential parameters");
            for(int i=0;i<=q;i++) {
                int j=i==q?0:i==0?q:q-inv[i];
                if(f[i]+f[j]!=2*b||f[i]<0)throw new Exception("perpendicular");
            }
            for(int r=q;r<weights.Length;r+=q) {
                int z=Fee(1,r/q,N/q,N/q,0);
                if(z>weights[r][index])throw new Exception("high price");
            }
            precision=1;
            while(precision<=(long.MaxValue/(N+weights.Length))/q)precision*=q;
        }
        int Id(int x,int y){
            if(x==0&&y==0)throw new Exception("zero direction");
            return x==0?q:y*inv[x]%q;
        }
        int Fee(int D,int a,int c,int d,int e){
            a%=q;c%=q;d%=q;e%=q;
            int v=0;
            if((a*e-c*d)%q==0){
                int l=a+d>0?Id(a,d):Id(c,e);
                int r=a+c>0?Id(a,c):Id(d,e);
                v=f[l]+f[r];
            }else{
                for(int i=0;i<=q;i++) {
                    int j=i==q?Id(c,e):Id((a+i*c)%q,(d+i*e)%q);
                    v=Math.Max(v,f[j]-f[i]);
                }
            }
            return Math.Min(b,Math.Max(eta*D,(v+1)/2));
        }
        // Fast pass with individual high factors divided by q.
        // A zero product modulo q needs a fresh higher precision evaluation.
        public int Cost(string w) {
            int a=1,c=0,d=0,e=1,D=0;
            foreach(int r in w) {
                if(r%q!=0){a=a*r%q;c=c*r%q;d=e=0;}
                else {
                    D++;
                    int x=(r/q*a+N/q*d)%q,y=(r/q*c+N/q*e)%q;
                    d=N/q*a%q;e=N/q*c%q;a=x;c=y;
                }
                if((a|c|d|e)==0)return Lift(w);
            }
            return Fee(D,a,c,d,e);
        }
        int Lift(string w) {
            long a=1,c=0,d=0,e=1;
            foreach(int r in w) {
                long x=(r*a+N*d)%precision,y=(r*c+N*e)%precision;
                d=N*a%precision;e=N*c%precision;a=x;c=y;
            }
            if((a|c|d|e)==0)return Exact(w);
            int D=0;
            while(a%q==0&&c%q==0&&d%q==0&&e%q==0){
                a/=q;c/=q;d/=q;e/=q;D++;
            }
            return Fee(D,(int)(a%q),(int)(c%q),(int)(d%q),(int)(e%q));
        }
        public int Exact(string w) {
            BigInteger a=1,c=0,d=0,e=1;
            foreach(int r in w) {
                BigInteger x=r*a+N*d,y=r*c+N*e;
                d=N*a;e=N*c;a=x;c=y;
            }
            int D=0;
            while(a%q==0&&c%q==0&&d%q==0&&e%q==0){
                a/=q;c/=q;d/=q;e/=q;D++;
            }
            return Fee(D,(int)(a%q),(int)(c%q),(int)(d%q),(int)(e%q));
        }
    }
    void SetupMatrix220(){
        if(!ray220)throw new Exception("expected checked 220 settings");
        projective=new ProjectiveFee[5];
        projective[1]=new ProjectiveFee(5,16,16,new int[]{0,24,16,16,8,32},N,credit,1);
        projective[2]=new ProjectiveFee(11,52,26,new int[]{0,64,44,60,40,60,84,44,64,20,40,104},N,credit,2);
        projective[4]=new ProjectiveFee(17,32,25,new int[]{0,16,32,32,32,16,48,32,32,16,48,32,32,32,16,48,48,64},N,credit,4);
        Random g=new Random(220194);
        foreach(ProjectiveFee obj in projective)if(obj!=null){
            for(int i=0;i<1500;i++){
                char[] v=new char[g.Next(1,51)];
                for(int j=0;j<v.Length;j++)v[j]=(char)(g.Next(3)==0?g.Next(1,197):new int[]{5,11,17,25,121,34}[g.Next(6)]);
                string w=new string(v);
                int h=g.Next(v.Length);
                int fee=obj.Cost(w);
                if(fee!=obj.Exact(w)||fee>obj.Cost(w.Substring(0,h))+obj.Cost(w.Substring(h)))throw new Exception("lift control");
            }
        }
        Console.WriteLine("Matrix controls passed");
    }
    readonly int[][] distance;
    readonly int[][,] stepRay;
    int[] context;
    readonly Stopwatch timer=Stopwatch.StartNew();
    long calls,offers,accepted,ints,atoms,peaks,saved,joins;
    int next;
    const int INF=999999;
    enum Kind { A,I,R,P,G }
    struct Cache {
        public Lifted upper;
        public int z,area,energy,a,b,d,e;
        public long moment;
        public int mod,tall;
        public long paid;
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
        if(input.Length!=1&&!group285)throw new Exception("single row only");
        if(group285){
            if(B!=285||p!=19||lines[0]!="2 3 5 11 13 19"||input.Length==0||
               Environment.GetEnvironmentVariable("BF_CYCLIC_FEE")!=null||
               Environment.GetEnvironmentVariable("BF_ALLOC")!=null||
               Environment.GetEnvironmentVariable("BF_DISCOUNTS")!=null)
                throw new Exception("285 group settings");
            needs=new int[]{1,2,8,30,60,0};
        }
        sizeCap=int.Parse(Environment.GetEnvironmentVariable("BF_NODES")??"3000000");
        isolated=new int[primes.Length];
        partial=Parse(Environment.GetEnvironmentVariable("BF_PARTIAL"));
        if(partial.Length!=primes.Length)throw new Exception("partial");
        for(int i=0;i<primes.Length;i++) {
            int q=primes[i],a=2;
            while(q%a!=0)++a;
            isolated[i]=q*a;
            if(q>10000)throw new Exception("prime power");
        }
        for(int i=0;i<input.Length;i++) {
            int[] r=Parse(lines[i+2]);
            if(group285) {
                if(r.Length!=11||2*r[0]-r[1]<336||2*r[0]-r[1]>502)
                    throw new Exception("outside the 285 length test");
                for(int u=8;u<11;u++)r[1]=Math.Max(r[1],Math.Abs(r[u])+8);
            }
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
        if(ray220) {
            if(B!=220||prime!=13||atEquality==null||input.Length!=1||s!=196||
               input[0][1]<38||input[0][2]>50||lines[0]!="4 5 11 13 17"||
               lines[1]!="4 16 52 0 32"||input[0][5]!=-59||input[0][6]!=22||
               input[0][7]!=-12||input[0][8]!=-1||input[0][9]!=13)
                throw new Exception("ray220 row");
            distance=new int[primes.Length][];
            stepRay=new int[primes.Length][,];
            for(int i=1;i<primes.Length;i++)if(needs[i]>0){
                int q=primes[i],u=N/q%q;
                int[,] nextRay=stepRay[i]=new int[q+1,s+1];
                int[] best=distance[i]=new int[q+1];
                for(int h=1;h<=q;h++)best[h]=needs[i];
                // y/(T*x) maps to 1/(r/q+T^2*y/(T*x)). q denotes infinity.
                for(int x=0;x<q;x++)for(int r=q;r<=s;r+=q) {
                    int z=(r/q+u*u*x)%q,y=q;
                    if(z!=0)for(y=1;y<q&&y*z%q!=1;y++){}
                    if(z!=0&&y==q)throw new Exception("not a unit");
                    nextRay[x,r]=y;
                }
                for(int j=0;j<q;j++)for(int x=0;x<=q;x++)for(int r=q;r<=s;r+=q) {
                    int y=nextRay[x,r];
                    best[y]=Math.Min(best[y],best[x]+credit[r][i]);
                }
                if(best[q]!=needs[i])throw new Exception("shorter pole");
                for(int x=0;x<=q;x++)for(int r=q;r<=s;r+=q)
                    if(best[nextRay[x,r]]>best[x]+credit[r][i])throw new Exception("triangle");
                if(q!=5&&atEquality[i]+baseOutside220(i)<=lim)throw new Exception("equality possible");
            }
        }
        if(matrix220)SetupMatrix220();
        if(group285){
            for(int r=1;r<=s;r++) {
                for(int i=0;i<primes.Length;i++){
                    int q=primes[i];
                    credit[r][i]=r%q==0?Math.Min((r/q)*(q-1),needs[i]):0;
                }
                if(r==65)credit[r][4]=48;
            }
        }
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
            if(group285&&r%19==0&&digitNet[r]<18*Math.Min(4,r/19))
                throw new Exception("separator price");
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
    int baseOutside220(int skip) {
        int b=60; // 13, from the separate cyclic price
        for(int i=1;i<needs.Length;i++)if(i!=skip)b+=needs[i];
        return b;
    }
    int Discount(string w,int i) {
        int q=primes[i],l=w.Length,eq=0,eligible=0;
        if(matrix220){
            if(i!=0)return projective[i].Cost(w);
            foreach(int r in w)eligible+=credit[r][0];
            return Math.Min(4,eligible);
        }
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
            if(ray220&&i>0&&(a==0)!=(t==l)) {
                int z=0;
                if(a==0)for(int j=t-1;j>=a;j--)z=stepRay[i][z,w[j]];
                else for(int j=a;j<t;j++)z=stepRay[i][z,w[j]];
                eligible+=distance[i][z];
            }else if(a==0||t==l||x==0)eligible+=amt;
        }
        if(ray220&&(q==11||q==17))return eligible;
        return Math.Max(eligible,(eq*needs[i]+atEquality[i]-1)/atEquality[i]);
    }
    // Two projections onto color time and a packing bound on time variance.
    readonly bool tilt=Environment.GetEnvironmentVariable("BF_TILT220")=="1";
    bool Tilt(int m,long z,long area,long eng,long lin,int e) {
        if(!ray220||M!=392||e!=899972)throw new Exception("tilted row");
        long low=12L*bounds[1],high=12L*bounds[2];
        bool plus=true,minus=true;
        for(long a=-1;a<=1;a+=2) {
            long n=m+a*z;
            if(n==0)continue;
            long U=area+a*z*z,V=eng+a*z*z*z;
            long D=lin+a*(2*eng+3*z*(m*z-area)-2*e)+z*z*z;
            long norm=V-(3*U*U+4*n-1)/(4*n);
            long room=4L*(e-norm)*((long)M*M*M-n*n*n);
            long p=Math.Max(0,Math.Max(low-D,D-high));
            long q=Math.Max(0,Math.Max(low+D,-D-high));
            if(p*p>room)plus=false;
            if(q*q>room)minus=false;
            if(!plus&&!minus)return false;
            if(a==1?!plus:!minus)continue;
            long T=(long)m*m+a*(2*m*z-area);
            long B=(long)m*m*m+a*(6*m*m*z-lin-3*m*area)/2;
            long v=(M-n)/2;
            long t=T-2*v*v;
            long lhs=4*M*(B+2*v*v*v)-3*t*t;
            long rhs=(long)M*M*M*M-2*low*M;
            if(lhs<=rhs)continue;
            t=T+2*v*(2*m+v);
            if(4*M*(B+2*v*(3*m*m+3*m*v+v*v))-3*t*t>rhs) {
                if(a==1)plus=false;else minus=false;
                if(!plus&&!minus)return false;
            }
        }
        return true;
    }
    // The B=285 streaming pass needs only the matrix modulo p^2
    // to determine the next branch. Refill exactly before losing this.
    readonly bool fast285=Environment.GetEnvironmentVariable("BF_FAST285")=="1";
    readonly bool check285=Environment.GetEnvironmentVariable("BF_TRACE285")=="1";
    readonly int climb285=int.Parse(Environment.GetEnvironmentVariable("BF_CLIMB285")??"0");
    const int Base285=893871739; // 19^7
    readonly long[] stamps=new long[285];
    long refresh285,trace285;

    long Lost285(int a,int b,int c){
        long loss=0;
        if(b%11==0&&b%121!=0&&a%11!=0&&c%11!=0)
            loss+=(long)(credit[b][3]-4)<<30;
        if(b%13==0&&b%169!=0&&a%13!=0&&c%13!=0)
            loss+=(long)(credit[b][4]-8)<<40;
        return loss;
    }
    void Start285(){
        if(!group285||!compact||bounds!=null||rigid!=0||p!=19||baseFee!=101||
            s>=285||BigInteger.Pow(p,7)!=Base285||N!=81510)throw new Exception("stream settings");
        for(int r=1;r<=s;r++)
            for(int j=0;j<5;j++)stamps[r]+=(long)credit[r][j]<<(j*10);
    }
    // A residue has a low digit in radix 19^7 and, while available,
    // a high digit of at most the same size. Top=1 means low only.
    struct Lifted {
        public int a,b,d,e,top;
    }
    int High285(BigInteger z){
        BigInteger mod=(BigInteger)Base285*Base285;
        z%=mod;
        if(z<0)z+=mod;
        return (int)(z/Base285);
    }
    Lifted High285(BigInteger a,BigInteger b,BigInteger d,BigInteger e){
        return new Lifted{a=High285(a),b=High285(b),d=High285(d),e=High285(e),top=Base285};
    }
    // At most four products of two residues below the radix plus carry.
    static long Lift285(int a,int b,int c,int d,int A,int B,int C,int D,int top){
        long lo=(long)a*c+(long)b*d;
        long hi=lo/Base285+(long)a*C+(long)b*D+(long)A*c+(long)B*d;
        return lo%Base285+(hi%top)*Base285;
    }
    // Append the matrix [r N; N 0], keeping the two columns separately.
    void Last285(ref long a,ref long d,int r,int top){
        int u=(int)(a%Base285),v=(int)(d%Base285);
        long l=r*(long)u+N*(long)v;
        long h=l/Base285+r*(a/Base285)+N*(d/Base285);
        long w=N*(long)u;
        d=w%Base285+(w/Base285+N*(a/Base285))%top*Base285;
        a=l%Base285+(h%top)*Base285;
    }
    void Product285(ref Cache x,ref Cache y,int r,bool rise,int den,int top,ref Cache z){
        Lifted X=x.upper,Y=y.upper;
        int k=rise?x.b:x.d,K=rise?X.b:X.d;
        long a=Lift285(y.a,y.b,x.a,k,Y.a,Y.b,X.a,K,top);
        long d=Lift285(y.d,y.e,x.a,k,Y.d,Y.e,X.a,K,top);
        long b=0,e=0;
        if(!rise){
            b=Lift285(y.a,y.b,x.b,x.e,Y.a,Y.b,X.b,X.e,top);
            e=Lift285(y.d,y.e,x.b,x.e,Y.d,Y.e,X.b,X.e,top);
            if(r!=0)Last285(ref b,ref e,r,top);
        }
        if(r!=0)Last285(ref a,ref d,r,top);
        if(rise){b=d;d=e=0;}
        if(den>1&&(a%den!=0||b%den!=0||d%den!=0||e%den!=0))throw new Exception("carry alignment");
        a/=den;b/=den;d/=den;e/=den;
        z.a=(int)(a%Base285);z.b=(int)(b%Base285);
        z.d=(int)(d%Base285);z.e=(int)(e%Base285);
        z.mod=Base285;
        z.upper=new Lifted{a=(int)(a/Base285),b=(int)(b/Base285),
            d=(int)(d/Base285),e=(int)(e/Base285),top=top/den};
    }
    void Small285(ref Node x){
        x.q.upper=High285(x.a,x.b,x.d,x.e);
        x.q.mod=Base285;
        for(int i=0;i<x.j;i++){
            x.q.tall=Math.Max(x.q.tall,(int)x.w[i]);
            x.q.paid+=stamps[x.w[i]];
            if(i>0&&i+1<x.j)x.q.paid-=Lost285(x.w[i-1],x.w[i],x.w[i+1]);
        }
    }
    int Mod285(BigInteger v){
        int a=(int)(v%Base285);
        return a<0?a+Base285:a;
    }
    void Fresh285(string w,int g,int sign,Kind k,ref Cache z,bool test){
        BigInteger a=1,b=0,d=k==Kind.G?sign:0,e=k==Kind.G?0:1;
        foreach(int r in w){
            BigInteger h=r*a+N*d,i=r*b+N*e;
            d=N*a;e=N*b;a=h;b=i;
        }
        BigInteger den=BigInteger.Pow(p,w.Length+g-(k==Kind.P?1:0));
        if(k==Kind.G){b=d;d=e=0;}
        if(a%den!=0||b%den!=0||d%den!=0||e%den!=0)throw new Exception("raw normalization");
        int aa=Mod285(a/den),bb=Mod285(b/den),dd=Mod285(d/den),ee=Mod285(e/den);
        Lifted hi=High285(a/den,b/den,d/den,e/den);
        if(test){
            if(aa%z.mod!=z.a||bb%z.mod!=z.b||dd%z.mod!=z.d||ee%z.mod!=z.e)
                throw new Exception("residue control");
            int t=z.upper.top;
            if(t>1&&(hi.a%t!=z.upper.a||hi.b%t!=z.upper.b||hi.d%t!=z.upper.d||hi.e%t!=z.upper.e))
                throw new Exception("carry control");
            trace285++;
        }else{
            z.upper=hi;
            z.mod=Base285;z.a=aa;z.b=bb;z.d=dd;z.e=ee;
            refresh285++;
        }
    }
    int Ray285(int a,int b){
        a%=p;b%=p;
        if(a==0&&b==0)throw new Exception("zero ray");
        return b==0?p:a*inv[b]%p;
    }

    // Only joins in the large side of the split use this routine.
    // An atom costs the same whether used on its own or inside an interval.
    void Fast285(ref Node x,ref Node y,int r,int g,Kind kind,int extra){
        int m=x.m+y.m+r,j=x.j+y.j+(r==0?0:1),c=m-j;
        bool rise=kind==Kind.G;
        bool reserve=kind==Kind.P||(rise&&g==x.g);
        int top=maxC[g,j],E=maxE[g,j];
        offers++;
        int tallest=Math.Max(r,Math.Max(x.q.tall,y.q.tall));
        if(c+(reserve?rho:0)>top||(long)tallest*tallest*tallest>2L*E)return;
        if(rise){
            int start=x.j>0?x.w[0]:y.j>0?y.w[0]:r;
            if(2*start>s||2L*start*start*start>E)return;
        }
        long cash=x.q.paid+y.q.paid+stamps[r];
        // Only the last digit of x and the first and last of y
        // can become isolated interior multiples upon concatenation.
        if(x.j>=2&&(y.j>0||r!=0))
            cash-=Lost285(x.w[x.j-2],x.w[x.j-1],y.j>0?y.w[0]:r);
        if(y.j>=1&&x.j>0&&(y.j>=2||r!=0))
            cash-=Lost285(x.w[x.j-1],y.w[0],y.j>=2?y.w[1]:r);
        if(y.j>=2&&r!=0)
            cash-=Lost285(y.w[y.j-2],y.w[y.j-1],r);
        int net=c-Math.Min(1,(int)(cash&1023))-Math.Min(2,(int)((cash>>10)&1023))
             -Math.Min(8,(int)((cash>>20)&1023))-Math.Min(30,(int)((cash>>30)&1023))
             -Math.Min(60,(int)((cash>>40)&1023));
        if(net+baseFee+(reserve?rhoNet:0)>top)return;
        accepted++;
        if(Short(net)||net+extra+baseFee>lim)return;
        string w=x.w+y.w;
        if(r!=0)w+=(char)r;
        Cache z=recent;
        z.tall=tallest;z.paid=cash;
        bool test=check285&&(trace285<2000||accepted%65537==0);
        if(test){
            if(Test(w,m,g,rise,reserve?rho:0)<0||lastNet!=net||
               z.area!=recent.area||z.energy!=recent.energy||z.z!=recent.z)
                throw new Exception("join control");
            offers--;accepted--;
        }
        int mod=Math.Min(x.q.mod,y.q.mod);
        if(mod<(r==0?p:p*p))throw new Exception("short precision");
        int den=r==0?1:reserve?p:p*p;
        int topDigits=Math.Min(x.q.upper.top,y.q.upper.top);
        if(topDigits>1&&topDigits>=den){
            if(mod!=Base285)throw new Exception("bad radix");
            Product285(ref x.q,ref y.q,r,rise,den,topDigits,ref z);
        }else{
        z.upper=new Lifted{top=1};
        z.mod=mod/den;
        int k=rise?x.q.b:x.q.d;
        long a=((long)y.q.a*x.q.a+(long)y.q.b*k)%mod;
        long d=((long)y.q.d*x.q.a+(long)y.q.e*k)%mod;
        long b=0,e=0;
        if(!rise){
            b=((long)y.q.a*x.q.b+(long)y.q.b*x.q.e)%mod;
            e=((long)y.q.d*x.q.b+(long)y.q.e*x.q.e)%mod;
        }
        if(r!=0){
            long u=(r*a+N*d)%mod,v=(r*b+N*e)%mod;
            d=N*a%mod;e=N*b%mod;a=u;b=v;
        }
        if(rise){b=d;d=e=0;}
        if(den>1&&(a%den!=0||b%den!=0||d%den!=0||e%den!=0))throw new Exception("lost digits");
        z.a=(int)(a/den);z.b=(int)(b/den);z.d=(int)(d/den);z.e=(int)(e/den);
        }
        if(!rise)g=0;
        if(test)Fresh285(w,g,x.sign,kind,ref z,true);
        if(z.mod<p*p)Fresh285(w,g,x.sign,kind,ref z,false);
        int key=rise?Ray285(z.a,z.b):kind==Kind.P?0:Ray285(p-z.b%p,z.a);
        if(kind==Kind.A){
            atoms++;
            price[j]=Math.Min(price[j],c);
        }
        if(rise&&!reserve){
            int side=x.sign<0?1:0;
            minGain[side,g]=Math.Min(minGain[side,g],c);
            minNet[side,g]=Math.Min(minNet[side,g],net+baseFee);
            peaks++;
        }
        Node node=new Node(w,m,0,0,0,0,key,g,rise?x.sign:0);
        node.q=z;node.net=net;
        Large(kind,node);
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
                if(group285) {
                    int value=add[i];
                    if((q==11||q==13)&&r%isolated[i]!=0&&t>0&&t+1<j&&
                       w[t-1]%q!=0&&w[t+1]%q!=0)value=(needs[i]+7)/8;
                    fees[i]-=value;
                }else if(allDigits)fees[i]-=add[i];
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
            if(tilt&&!Tilt(m,z,area,eng,lin,e))return -1;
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
            int mod=fast285?Base285:p*p;
            if(fast285)Small285(ref x);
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
        if(fast285&&stream)recent=new Cache{z=z,area=(int)area,energy=(int)eng};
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
        int a=(int)(((long)y.q.a*x.q.a+(long)y.q.b*k)%(p*p));
        int d=(int)(((long)y.q.d*x.q.a+(long)y.q.e*k)%p);
        if(a%p!=0||d==0)throw new Exception("compact alignment");
        return (p-d*(T%p)*inv[a/p]%p)%p;
    }
    // Before a large I, charge the short G (or just the input ray
    // of an R) and any integral atoms prepended by subsequent Cat.
    // Stop at rhoNet since a nonsingleton atom already costs that.
    void Context(){
        if(!compact||!(near7||group285&&climb285>0))throw new Exception("context needs a climb");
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
            int a0=(int)(((long)y.q.a*x.q.a+(long)y.q.b*x.q.d)%p);
            int b0=(int)(((long)y.q.a*x.q.b+(long)y.q.b*x.q.e)%p);
            if(a0==0&&b0==0)throw new Exception("singular context");
            extra=context[a0==0?p:(p-b0)*inv[a0]%p];
            if(x.net+y.net+extra+baseFee>lim)return;
        }
        if(compact&&!Possible(ref x,ref y,0,0,false))return;
        if(fast285&&stream){Fast285(ref x,ref y,0,0,Kind.I,extra);return;}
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
            if(fast285&&stream){Fast285(ref x,ref y,r,ok?0:1,ok?Kind.A:Kind.P,0);continue;}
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
            if(fast285&&stream){Fast285(ref x,ref y,r,x.g+(ok?1:0),Kind.G,0);continue;}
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
            if(branch!=null)
                usage[(int)(k==Kind.G?(reverse?Kind.I:Kind.G):k==Kind.P?(reverse?Kind.I:Kind.P):(reverse?Kind.I:Kind.A)),(lim-baseFee-x.net)/21]++;
            Node l=reverse?y:x,r=reverse?x:y;
            if(k==Kind.I)Cat(l,r);
            else if(k==Kind.P)Wrap(l,r);
            else Ascend(l,r);
        }
    }
    // Sample complete subtrees, never interpret as coverage.
    long[,] branch,usage;
    int[,] branchMax;
    void Branch220(int count) {
        if(!ray220||!compact||count<=0)throw new Exception("branch mode");
        branch=new long[5,6];usage=new long[5,6];branchMax=new int[5,6];
        foreach(Kind k in new Kind[]{Kind.A,Kind.P,Kind.G}){
            List<Node> lhs=k==Kind.A?A:k==Kind.P?P:G;
            List<Node> rhs=k==Kind.P?R:I;
            long[] edges=new long[lhs.Count+1];
            for(int i=0;i<lhs.Count;i++)
                edges[i+1]=edges[i]+(k==Kind.G?byI[lhs[i].key].Count:rhs.Count);
            Random rng=new Random(19331+(int)k);
            double start=timer.Elapsed.TotalSeconds;
            long first=calls,top=0;
            for(int i=0;i<count;i++){
                long slot=(long)(rng.NextDouble()*edges[lhs.Count]);
                int lo=0,hi=lhs.Count;
                while(hi-lo>1){int j=(lo+hi)/2;if(edges[j]<=slot)lo=j;else hi=j;}
                Node x=lhs[lo],y=(k==Kind.G?byI[x.key]:rhs)[(int)(slot-edges[lo])];
                long prior=calls;
                if(x.m+y.m+(k==Kind.A?0:1)>M)continue;
                if(k==Kind.A)Cat(x,y);
                else if(k==Kind.P)Wrap(x,y);
                else Ascend(x,y);
                if(calls-prior>top&&calls-prior>50000)Console.WriteLine("maxbranch "+k+" "+(calls-prior)+" "+x.net+"+"+y.net+" "+string.Join(",",Array.ConvertAll(x.w.ToCharArray(),c=>(int)c))+" | "+string.Join(",",Array.ConvertAll(y.w.ToCharArray(),c=>(int)c)));
                top=Math.Max(top,calls-prior);
            }
            Console.WriteLine("subtree {0} pop {1} trial {2} calls {3} peak {4} seconds {5:F3}",
                k,edges[lhs.Count],count,calls-first,top,timer.Elapsed.TotalSeconds-start);
        }
        for(int i=0;i<5;i++)for(int j=0;j<6;j++)if(branch[i,j]>0)
            Console.WriteLine("desc {0} slack/21 {1} count {2} max {3} joins {4}",(Kind)i,j,branch[i,j],branchMax[i,j],usage[i,j]);
        Report("sampling only");
    }
    // Under rhoNet every additional atom is a singleton high. Outside
    // a large integral word which does not feed a Wrap, use at most two
    // small G, one central zero and one more gain than the opposite G.
    readonly bool outer220=Environment.GetEnvironmentVariable("BF_OUTER220")=="1";
    int[] fromHigh,through,addLen,oppLen;
    int[,] highMap;
    void Outer220() {
        if(!ray220||!compact||rhoNet!=60||lim-baseFee!=250||input[0][3]!=-1)
            throw new Exception("outer hypotheses");
        int q=p+1;
        fromHigh=new int[q];highMap=new int[q,s+1];
        for(int i=0;i<=p;i++){
            fromHigh[i]=i==p?0:rhoNet;
            for(int r=p;r<=s;r+=p){
                if(digitNet[r]<12)throw new Exception("low high");
                highMap[i,r]=Ray((r/p)*(i==p?1:i)+T*(i==p?0:1),T*(i==p?1:i));
            }
        }
        for(int h=0;h<p;h++)for(int i=0;i<=p;i++)for(int r=p;r<=s;r+=p){
            int y=highMap[i,r];
            fromHigh[y]=Math.Min(fromHigh[y],fromHigh[i]+digitNet[r]);
        }
        through=new int[p*p*p*p];
        for(int a=0;a<p;a++)for(int b=0;b<p;b++)for(int d=0;d<p;d++)for(int e=0;e<p;e++){
            if((a*e-b*d)%p==0)continue;
            int best=rhoNet;
            for(int i=0;i<=p;i++){
                int x=i==p?1:i,y=i==p?0:1;
                int k=Ray(-(d*x+e*y),a*x+b*y);
                best=Math.Min(best,fromHigh[i]+fromHigh[k]);
            }
            through[((a*p+b)*p+d)*p+e]=best;
        }
        int[] head=new int[rhoNet];
        addLen=new int[rhoNet];oppLen=new int[rhoNet];
        foreach(Node g in G)if(g.net<rhoNet){
            head[g.net]=Math.Max(head[g.net],g.j);
            oppLen[g.net]=Math.Max(oppLen[g.net],g.j+g.g);
        }
        for(int i=0;i<rhoNet;i++){
            if(i>0)oppLen[i]=Math.Max(oppLen[i],oppLen[i-1]);
            if(i>=12)oppLen[i]=Math.Max(oppLen[i],1+oppLen[i-12]);
            for(int j=0;j<=i;j++)addLen[i]=Math.Max(addLen[i],2+head[j]+oppLen[i-j]);
        }
        Console.WriteLine("left ray costs "+string.Join(" ",fromHigh));
        Console.WriteLine("unwrapped outside "+string.Join(" ",addLen));
    }
    bool Exterior(Kind k,ref Node x){
        int room=lim-baseFee-x.net;
        if(room>=rhoNet)return true;
        if(k==Kind.G)return x.j+2+oppLen[room]-x.g>=input[0][1];
        if(x.j+addLen[room]>=input[0][1])return true;
        if(k==Kind.I)return fromHigh[x.key]<=room;
        if(k==Kind.A)return through[((x.q.a%p*p+x.q.b%p)*p+x.q.d%p)*p+x.q.e%p]<=room;
        return true;
    }
    void Large(Kind k,Node x) {
        if(outer220&&!Exterior(k,ref x))return;
        if(branch!=null){
            int col=(lim-baseFee-x.net)/21;
            branch[(int)k,col]++;
            branchMax[(int)k,col]=Math.Max(branchMax[(int)k,col],x.j);
        }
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
        if(Environment.GetEnvironmentVariable("BF_SAMPLE220")=="1") {
            if(!ray220||!compact||Environment.GetEnvironmentVariable("BF_PREP")!="1")
                throw new Exception("sampling mode");
            Sample220(A,I,Kind.A);
            Sample220(P,R,Kind.P);
            Sample220(G,I,Kind.G);
        }
        if(!string.IsNullOrEmpty(Environment.GetEnvironmentVariable("BF_DYADIC"))) {
            Dyadic("A",A); Dyadic("R",R); Dyadic("I",I); Dyadic("P",P); Dyadic("G",G);
        }
    }
    // A stratified pilot on the two-small joins. Never supplies an exclusion.
    void Sample220(List<Node> lhs,List<Node> rhs,Kind k){
        long population=0;
        foreach(Node x in lhs)population+=k==Kind.G?byI[x.key].Count:rhs.Count;
        Random rng=new Random(220+(int)k);
        int sampled=0,mass=0,pre=0,kept=0,extend=0;
        long[] min=new long[5];
        // Probability proportional to the number of compatible right inputs.
        long[] edges=new long[lhs.Count+1];
        for(int i=0;i<lhs.Count;i++)
            edges[i+1]=edges[i]+(k==Kind.G?byI[lhs[i].key].Count:rhs.Count);
        if(population<=0||population!=edges[lhs.Count])throw new Exception("pilot");
        double start=timer.Elapsed.TotalSeconds;
        for(int i=0;i<300000;i++){
            if(i%4096==0&&timer.Elapsed.TotalSeconds>seconds)throw new TimeoutException();
            long slot=(long)(rng.NextDouble()*population);
            int lo=0,hi=lhs.Count;
            while(hi-lo>1){int j=(lo+hi)/2;if(edges[j]<=slot)lo=j;else hi=j;}
            Node x=lhs[lo],y=(k==Kind.G?byI[x.key]:rhs)[(int)(slot-edges[lo])];
            sampled++;
            int m=x.m+y.m;
            if(m+(k==Kind.A?0:1)>M)continue;
            mass++;
            int f=k==Kind.A?0:First(ref x,ref y,k==Kind.G);
            int cap=k==Kind.A?0:Math.Min(s,M-m);
            bool firstPass=false;
            for(int r=k==Kind.A?0:1;r<=cap;r++){
                if(r>0&&r%p==0)continue;
                int reserve=r%p==f?0:rho;
                int g=k==Kind.G?x.g+(reserve==0?1:0):(reserve==0?0:1);
                if(x.net+y.net+digitNet[r]+baseFee+(reserve==0?0:rhoNet)>lim)continue;
                if(!Possible(ref x,ref y,r,g,k==Kind.G))continue;
                if(!firstPass){pre++;firstPass=true;}
                string w=x.w+y.w+(r==0?"":((char)r).ToString());
                if(Test(w,m+r,g,k==Kind.G,reserve)<0||Short(lastNet))continue;
                kept++;
                if(lastNet+baseFee+rhoNet<=lim)extend++;
                int slack=lim-baseFee-lastNet;
                min[Math.Min(4,slack/15)]++;
            }
        }
        Console.WriteLine("pilot {0} pairs {1} sampled {2} mass {3} pre {4} outputs {5} room {6} slack {7} seconds {8:F2}",
            k,population,sampled,mass,pre,kept,extend,string.Join(",",min),timer.Elapsed.TotalSeconds-start);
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
        if(climb285!=0){
            if(!group285||climb285<1||climb285>100||bounds!=null||rigid!=0||rhoNet!=72)
                throw new Exception("climb envelope");
            foreach(int[] r in input)if(Math.Abs(r[3])<climb285)throw new Exception("short climb");
        }
        if(fast285)Start285();
        Seed();
        if(!string.IsNullOrEmpty(Environment.GetEnvironmentVariable("BF_PREP"))) {
            Report("partial preparation only");return;
        }
        stream=true;
        if(outer220)Outer220();
        if(useContext)Context();
        Comparison<Node> cmp=(x,y)=>x.net.CompareTo(y.net);
        A.Sort(cmp);I.Sort(cmp);P.Sort(cmp);R.Sort(cmp);G.Sort(cmp);
        for(int h=0;h<=p;h++){byI[h].Sort(cmp);byG[h].Sort(cmp);}
        string samples=Environment.GetEnvironmentVariable("BF_BRANCH220");
        if(!string.IsNullOrEmpty(samples)){Branch220(int.Parse(samples));return;}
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
        if(fast285)Console.WriteLine("285 refills {0} residue controls {1}",refresh285,trace285);
        if(climb285!=0){
            for(int h=0;h<2;h++){
                Console.WriteLine("end {0} costs{1} net{2}",h,ListCosts(minGain,h,M),ListCosts(minNet,h,M));
                if(minGain[h,climb285]<INF)throw new Exception("climb undecided");
            }
            Console.WriteLine("climb {0} excluded at both ends for {1} inputs",climb285,input.Length);
            return;
        }
        if(near7){
            Console.WriteLine("negative end costs"+ListCosts(minGain,1,M));
            Console.WriteLine("undecided {0} of 1",minGain[1,18]==INF?0:1);
            return;
        }
        Decide();
    }
}
