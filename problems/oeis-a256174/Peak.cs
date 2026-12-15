// Experimental streaming p-adic ascent search, simple core prime only.
using System;
using System.Diagnostics;
using System.IO;
using System.Collections.Generic;
using System.Numerics;

public sealed class Peak {
    BinaryWriter audit;
    int exported;
    void Export(int side,int gain,string w) {
        if(audit==null)return;
        if(++exported>1200000||w.Length>600)throw new Exception("export guard");
        audit.Write(side);audit.Write(gain);audit.Write(w.Length);
        foreach(int r in w)audit.Write((ushort)r);
    }
    readonly int N,p,T,s,M,rho,lim,seconds,rhoNet,baseFee;
    readonly int[] primes,needs,inv;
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
    readonly bool length285=Environment.GetEnvironmentVariable("BF_EXTRA285")=="1";
    readonly Stopwatch timer=Stopwatch.StartNew();
    long calls,offers,accepted,ints,atoms,peaks,saved,joins;
    int next;
    const int INF=999999;
    enum Kind { A,I,R,P,G }
    struct Node {
        public readonly string w;
        public readonly int m,j,c,g,sign,key;
        public int net;
        public readonly BigInteger a,b,d,e;
        public Node(string word,int mass,BigInteger A,BigInteger B,BigInteger D,BigInteger E,int ray,int gain,int end) {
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
    public Peak(int B,int prime,int sec,string path) {
        seconds=sec;
        N=B*(B+1); p=prime; T=N/p;
        if(p*T!=N||T%p==0||B>1000||p>100||B<4)throw new ArgumentException();
        inv=new int[p];
        for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
        string[] lines=File.ReadAllLines(path);
        primes=Parse(lines[0]); needs=Parse(lines[1]);
        input=new int[lines.Length-2][];
        for(int i=0;i<input.Length;i++) {
            int[] r=Parse(lines[i+2]);
            if(length285){
                int c=2*r[0]-r[1];
                if(B!=285||p!=19||lines[0]!="2 3 5 11 13 19"||c<336||c>400||
                   Environment.GetEnvironmentVariable("BF_FEES_EXT")!="1")
                    throw new Exception("length scope");
                for(int j=8;j<=10;j++)r[1]=Math.Max(r[1],Math.Abs(r[j])+8);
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
        if(Environment.GetEnvironmentVariable("BF_FEES_EXT")=="1") {
            if(B!=285||p!=19||lines[0]!="2 3 5 11 13 19")throw new Exception("fee input");
            foreach(int[] x in input)if(!length285&&2*x[0]-x[1]<=315)throw new Exception("prefix scope");
            // See fees285.py. The 19 payment remains in the net price.
            needs=new int[]{1,2,4,30,60,0};
            if(length285)needs[2]=8;
            for(int r=1;r<=s;r++) {
                int room=r-1;
                for(int i=0;i<primes.Length;i++){
                    int a=primes[i];
                    credit[r][i]=r%a==0?Math.Min(needs[i],r/a*(a-1)):0;
                    if(length285&&r==65&&a==13)credit[r][i]=48;
                    room-=credit[r][i];
                }
                if(room<0||r%p==0&&room<Math.Min(72,r/p*18))throw new Exception("allocation");
            }
        }
        foreach(int z in needs)baseFee+=z;
        for(int i=1;i<=p;i++)dist[i]=INF;
        for(int h=0;h<p;h++)for(int x=0;x<p;x++)for(int r=p;r<=s;r+=p) {
            int u=(x+r/p*inv[T%p])%p;
            int y=u==0?p:inv[u],v=r-1;
            for(int i=0;i<needs.Length;i++)v-=Math.Min(needs[i],credit[r][i]);
            dist[y]=Math.Min(dist[y],dist[x]+v);
        }
        rhoNet=dist[p];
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
        agenda=new List<Node>[s+1];kinds=new List<Kind>[s+1];
        for(int i=0;i<=s;i++){agenda[i]=new List<Node>();kinds[i]=new List<Kind>();}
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
        for(int index=0;index<j;index++) {
            int r=w[index];
            int y=z+sg*r;
            if(sg==1)a+=r;else b+=r;
            eng+=sg*((long)y*y*y-(long)z*z*z);area+=r*(y+z);
            if(bounds!=null)lin+=3L*r*(y+z)*(2*(a+b)-r-m)+(long)sg*r*r*r;
            z=y;sg=-sg;
            int[] add=credit[r];
            for(int i=0;i<primes.Length;i++) {
                int amt=add[i];
                if(length285&&amt>0&&(i==3||i==4)&&index>0&&index+1<j){
                    int q=primes[i];
                    if(r%(q*q)!=0&&w[index-1]%q!=0&&w[index+1]%q!=0)
                        amt=(needs[i]+7)/8;
                }
                fees[i]-=amt;
            }
        }
        if(a>sideLimit||b>sideLimit||anchor&&w[0]*2>s)return -1;
        long E=anchor ? eng+Math.Abs((long)z*z*z) : eng-3*area*area/(4*m);
        if(E>e)return -1;
        if(bounds!=null) {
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
        for(int i=0;i<primes.Length;i++)if(fees[i]>0)c+=fees[i];
        if(c+(reserve==0?0:rhoNet)>h)return -1;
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
    void Emit(Kind k,Node x) {
        x.net=x.j==0?0:lastNet;
        // Store lengths incremented by one, so 0 means missing.
        if(bounds!=null&&k==Kind.I) {
            if(x.m==M&&x.a+x.b!=x.d+x.e)return;
            Export(0,0,x.w);
            span[x.m]=Math.Max(span[x.m],x.j+1);
        }
        if(x.m<=s) {
            if(stream||++saved>3000000)throw new InvalidOperationException("small table");
            agenda[x.m].Add(x);kinds[x.m].Add(k);
        }else {
            if(!stream)throw new Exception("early stream");
            Large(k,x);
        }
    }
    void Atom(Node x) {
        atoms++;
        price[x.j]=Math.Min(price[x.j],x.c);
        Emit(Kind.A,x);
    }
    void Cat(Node x,Node y) {
        Tick();
        int m=x.m+y.m;
        if(x.c+y.c>maxC[0,x.j+y.j])return;
        string w=x.w+y.w;
        if(Test(w,m,0,false,0)<0)return;
        BigInteger a=y.a*x.a+y.b*x.d,b=y.a*x.b+y.b*x.e;
        Node z=new Node(w,m,a,b,y.d*x.a+y.e*x.d,y.d*x.b+y.e*x.e,Kernel(a,b),0,0);
        Emit(Kind.I,z);
    }
    void Wrap(Node x,Node y) {
        Tick();
        int m=x.m+y.m,c=x.c+y.c,j=x.j+y.j;
        int cap=maxC[1,j+1];
        if(cap<c)return;
        int room=Math.Min(s,Math.Min((stream?M:s)-m,cap-c+1));
        if(room<1)return;
        BigInteger a=y.a*x.a+y.b*x.d,d=y.d*x.a+y.e*x.d;
        if(a%p!=0||d%p==0)throw new Exception("resonance");
        int first=(p-(int)(d%p)*(T%p)*inv[(int)(a/p%p)]%p)%p;
        BigInteger b=y.a*x.b+y.b*x.e,e=y.d*x.b+y.e*x.e;
        for(int r=stream?Math.Max(1,s+1-m):1;r<=room;r++) {
            if(r%p==0)continue;
            bool ok=r%p==first;
            if(!ok&&c+r-1+rho>cap)continue;
            string w=x.w+y.w+(char)r;
            if(Test(w,m+r,ok?0:1,false,ok?0:rho)<0)continue;
            int den=ok?p*p:p;
            BigInteger aa=(r*a+N*d)/den,bb=(r*b+N*e)/den;
            Node z=new Node(w,m+r,aa,bb,N*a/den,N*b/den,ok?Kernel(aa,bb):0,0,0);
            if(ok)Atom(z);else Emit(Kind.P,z);
        }
    }
    void Ascend(Node x,Node y) {
        Tick();
        int m=x.m+y.m,c=x.c+y.c,j=x.j+y.j;
        int cap=maxC[x.g+1,j+1];
        if(cap<c)return;
        int room=Math.Min(s,Math.Min((stream?M:s)-m,cap-c+1));
        if(room<1)return;
        if(bounds!=null&&stream) {
            // Record the aligned inputs for a possible central zero.
            // In the second pass with two short children, the final r
            // may be short too, so record before applying the mass split.
            int side=x.sign<0?1:0;
            if((audit!=null||j+1>aligned[side,x.g,m])&&Test(x.w+y.w,m,x.g,true,0)>=0) {
                aligned[side,x.g,m]=Math.Max(aligned[side,x.g,m],j+1);
                Export(2*x.sign,x.g,x.w+y.w);
            }
        }
        BigInteger a=y.a*x.a+y.b*x.b,d=T*(y.d*x.a+y.e*x.b);
        if(a%p!=0||d%p==0)throw new Exception("ascent");
        a/=p;
        int first=Ray(-d,a);
        if(first==p)first=0;
        for(int r=stream?Math.Max(1,s+1-m):1;r<=room;r++) {
            if(r%p==0)continue;
            bool ok=r%p==first;
            if(!ok&&c+r-1+rho>cap)continue;
            string w=x.w+y.w+(char)r;
            int g=x.g+(ok?1:0),net=Test(w,m+r,g,true,ok?0:rho);
            if(net<0)continue;
            if(ok) {
                int h=x.sign<0?1:0;
                minGain[h,g]=Math.Min(minGain[h,g],c+r-1);
                minNet[h,g]=Math.Min(minNet[h,g],net);
                if(bounds!=null)gains[h,g,m+r]=Math.Max(gains[h,g,m+r],j+2);
                Export(x.sign,g,w);
                peaks++;
            }
            BigInteger aa=r*a+d,bb=N*a;
            if(ok){aa/=p;bb/=p;}
            Emit(Kind.G,new Node(w,m+r,aa,bb,0,0,Ray(aa,bb),g,x.sign));
        }
    }

    void Join(Kind k,Node x,List<Node> others,bool reverse) {
        int top=(stream?M:s)-x.m-(k==Kind.I?0:1);
        foreach(Node y in others) {
            if(stream) {
                if(y.net+x.net+baseFee>lim)break;
                if(y.m>top)continue;
            }else if(y.m>top)break;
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
    void Small(Kind k,Node x) {
        if(k==Kind.A) {
            Join(Kind.I,x,I,false);
            A.Add(x);
        }
        if(k==Kind.I) {
            ints++;
            Join(Kind.I,x,A,true);
            if(x.key==p) {
                Join(Kind.P,x,P,true);
                R.Add(x);
            }
            Join(Kind.G,x,byG[x.key],true);
            I.Add(x);byI[x.key].Add(x);
        }
        if(k==Kind.P) {
            Join(Kind.P,x,R,false);
            P.Add(x);
        }
        if(k==Kind.G) {
            Join(Kind.G,x,byI[x.key],false);
            G.Add(x);byG[x.key].Add(x);
        }
    }
    void Seed() {
        // The two empty prefixes already have unit top.
        foreach(int sign in new int[]{1,-1})
            Emit(Kind.G,new Node("",0,1,sign,0,0,Ray(1,sign),0,sign));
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
        for(int m=0;m<=s;m++) {
            for(int u=0;u<agenda[m].Count;u++)Small(kinds[m][u],agenda[m][u]);
            agenda[m]=null;kinds[m]=null;
        }
        Report("small");
        Console.WriteLine("A={0} P={1} I={2} R={3} G={4}",A.Count,P.Count,I.Count,R.Count,G.Count);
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
        string path=Environment.GetEnvironmentVariable("BF_PEAK_AUDIT_PATH");
        if(!string.IsNullOrEmpty(path)) {
            if(bounds==null)throw new Exception("Need a single projected case");
            audit=new BinaryWriter(File.Open(path,FileMode.CreateNew));
        }
        next=30;
        Seed();
        stream=true;
        Comparison<Node> cmp=(x,y)=>x.net.CompareTo(y.net);
        A.Sort(cmp);I.Sort(cmp);P.Sort(cmp);R.Sort(cmp);G.Sort(cmp);
        for(int h=0;h<=p;h++){byI[h].Sort(cmp);byG[h].Sort(cmp);}
        foreach(Node x in A)foreach(Node y in I) {
            if(x.net+y.net+baseFee>lim)break;
            if(x.m+y.m>s)Cat(x,y);
        }
        Report("cat");
        foreach(Node x in P)Join(Kind.P,x,R,false);
        Report("wrap");
        foreach(Node x in G)Join(Kind.G,x,byI[x.key],false);
        Report("finished");
        Decide();
        if(audit!=null) {
            audit.Write(3);audit.Write(exported);audit.Write(0);audit.Dispose();
            Console.WriteLine("Export complete {0}",exported);
        }
    }
}
