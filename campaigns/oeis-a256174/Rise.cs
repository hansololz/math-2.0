// One-sided first-arrival test at a prime dividing N exactly once.
// Integers only. Height nondecreasing after factoring out integral pieces.
using System;
using System.Collections.Generic;
using System.Numerics;
using System.Diagnostics;
public sealed class Rise {
    readonly int p,t,N,cap,slack,goal,sec;
    readonly int[] inv;
    readonly Stopwatch sw=Stopwatch.StartNew();
    long saved,joins,steps;
    int best;
    struct Matrix {
        public BigInteger a,b,c,d;
        public int len;
        public Matrix(BigInteger x,BigInteger y,BigInteger z,BigInteger w,int n) {
            a=x;b=y;c=z;d=w;len=n;
        }
        public Matrix After(Matrix v) {
            return new Matrix(a*v.a+b*v.c,a*v.b+b*v.d,c*v.a+d*v.c,c*v.b+d*v.d,len+v.len);
        }
    }
    struct Entry {
        public int m;
        public Matrix w;
        public Entry(int mass,Matrix data){m=mass;w=data;}
    }
    readonly List<Matrix>[] I,A,R,P;
    readonly List<Entry>[] kernels;
    int minR;
    static List<Matrix>[] NewLists(int cap) {
        List<Matrix>[] res=new List<Matrix>[cap+1];
        for(int i=0;i<=cap;i++)res[i]=new List<Matrix>();
        return res;
    }
    public Rise(int n,int prime,int budget,int loss,int need,int seconds) {
        if(n<1||n>1000000||prime<2||prime>100||n%prime!=0||n/prime%prime==0||
              budget<1||budget>500||loss<0||loss>150||need<1||need>300)throw new Exception("parameters");
        p=prime;N=n;t=N/p;cap=budget;slack=loss;goal=need;sec=seconds;
        inv=new int[p];
        for(int i=1;i<p;i++) {
            for(int j=1;j<p;j++) if(i*j%p==1)inv[i]=j;
            if(inv[i]==0)throw new Exception("nonprime");
        }
        I=NewLists(cap);A=NewLists(cap);R=NewLists(cap);P=NewLists(cap);
        kernels=new List<Entry>[p+1];
        for(int u=0;u<=p;u++)kernels[u]=new List<Entry>();
        minR=cap+1;
    }
    void Check() {
        if(sw.Elapsed.TotalSeconds>sec)throw new TimeoutException("time limit");
        if(saved>3500000)throw new Exception("size limit");
    }
    int Ray(BigInteger x,BigInteger y) {
        int u=(int)(x%p),v=(int)(y%p);
        if(u==0&&v==0)throw new Exception("zero ray");
        return v==0?p:(u+p)*inv[(v+p)%p]%p;
    }
    void Push(int m,Matrix w,bool atom) {
        if(w.len>slack||m>cap||w.len==0)return;
        if(++saved%32768==0)Check();
        if(atom)A[m].Add(w);
        I[m].Add(w);
    }
    void Wrap(int m, Matrix left, Matrix gap) {
        int l=left.len+gap.len+1;
        if(l>slack||m>=cap)return;
        Matrix f=gap.After(left);
        if(f.a%p!=0||f.c%p==0)throw new Exception("wrap");
        int u=(int)(f.a/p%p);
        int hit=(p-inv[u]*(int)(f.c%p)*(t%p)%p)%p;
        for(int r=1;r<=cap-m;r++) {
            if(r%p==0)continue;
            bool close=(r%p==hit);
            if(!close && (m+r+minR+1>cap||l+2>slack))continue;
            int div=close?p*p:p;
            BigInteger a=r*f.a+N*f.c,b=r*f.b+N*f.d,c=N*f.a,d=N*f.b;
            if((a%div!=0)||(b%div!=0)||(c%div!=0)||(d%div!=0))throw new Exception("division");
            Matrix z=new Matrix(a/div,b/div,c/div,d/div,l);
            if(close)Push(m+r,z,true);
            else {
                if(++saved%32768==0)Check();
                P[m+r].Add(z);
            }
        }
    }
    void Prepare() {
        kernels[0].Add(new Entry(0,new Matrix(1,0,0,1,0)));
        for(int m=1;m<=cap;m++) {
            Check();
            if(m%p==0)Push(m,new Matrix(m/p,t,t,0,1),true);
            else if(slack>0)P[m].Add(new Matrix(m,N,N,0,1));
            for(int i=1;i<m;i++) {
                if(I[m-i].Count==0)continue;
                foreach(Matrix a in A[i])foreach(Matrix z in I[m-i]) {
                    if(++joins%32768==0)Check();
                    if(a.len+z.len<=slack)Push(m,z.After(a),false);
                }
            }
            foreach(Matrix z in I[m]) {
                int u=Ray(-z.b,z.a);
                kernels[u].Add(new Entry(m,z));
                if(z.a%p==0){R[m].Add(z);minR=Math.Min(minR,m);}
            }
            for(int i=1;i<m;i++) {
                if(R[m-i].Count==0)continue;
                foreach(Matrix a in P[i])foreach(Matrix z in R[m-i]) {
                    if(++joins%32768==0)Check();
                    Wrap(m,a,z);
                }
            }
        }
        Console.WriteLine("Integral table {0} entries {1} joins {2} first resonance {3} sec",
                          saved,joins,minR,sw.Elapsed.TotalSeconds);
    }
    bool Walk(BigInteger x,BigInteger y,int g,int budget,int waste) {
        if(++steps%32768==0)Check();
        best=Math.Max(g,best);
        if(g>=goal)return true;
        foreach(Entry entry in kernels[Ray(x,y)]) {
            if(entry.m>budget)break;
            Matrix z=entry.w;
            if(z.len>waste)continue;
            BigInteger a=z.a*x+z.b*y,b=z.c*x+z.d*y;
            if(a%p!=0||b%p==0)throw new Exception("walk");
            a/=p;
            int hit=(p-inv[(int)((a%p+p)%p)]*(int)((b%p+p)%p)*(t%p)%p)%p;
            int room=budget-entry.m;
            for(int r=1;r<=room+1;r++) {
                if(r%p==0)continue;
                int gain=(r%p==hit)?1:0;
                if(gain==0&&(waste<=z.len||room-r<minR))continue;
                BigInteger u=r*a+t*b,v=N*a;
                if(gain==1) {
                    if(u%p!=0||v%p!=0)throw new Exception("gain");
                    u/=p;v/=p;
                }
                if(Walk(u,v,g+gain,room-r+gain,waste-z.len-1+gain))return true;
            }
        }
        return false;
    }
    public void Run(int sign) {
        if(Math.Abs(sign)!=1)throw new Exception("sign");
        Prepare();
        // Negating all digits is equivalent up to alternating signs
        // to changing the second input coordinate from 1 to -1.
        bool result=Walk(1,sign,0,cap,slack);
        Console.WriteLine("Completed p={0} sign={1} budget={2} loss={3} goal={4} reached={5} max={6} steps={7} sec={8:F2}",
                          p,sign,cap,slack,goal,result,best,steps,sw.Elapsed.TotalSeconds);
    }
}
