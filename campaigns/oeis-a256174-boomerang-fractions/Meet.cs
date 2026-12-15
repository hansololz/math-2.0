// A search for short lists by pairing two sets of logarithms modulo a third.
// Build with /checked+ and fail rather than truncate a range.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Numerics;

public sealed class Meet {
    const long S = 1L<<53;
    const int MaxSide = 6000000;
    static readonly BigInteger Scale = BigInteger.One<<96;
    Dictionary<int,long> logs = new Dictionary<int,long>();
    Stopwatch sw = Stopwatch.StartNew();
    int cap, seconds, b, hits, checkedRows, cases;
    long n, modulus, err, pairs, tested, totalSides, totalVectors;
    long[] left = new long[128], right = new long[128];
    int[] iLeft = new int[128], iRight = new int[128];
    List<Factor> leftF = new List<Factor>(), rightF = new List<Factor>();
    Factor pivot;
    StreamWriter writer;
    List<Factor> factors = new List<Factor>();

    sealed class Factor {
        public int p, e, q, bound, z, copies;
        public long log;
        public int Width { get { return 2*bound+1; } }
    }

    // 2*atanh(a/c). Floor each term separately. Tail < 3/3^71.
    static BigInteger Part(int a,int c) {
        if(a<0 || 3*a>c) throw new Exception("range");
        BigInteger top = Scale*a, bot = c, acc=0;
        for(int i=1;i<=69;i+=2) {
            acc+=top*2/(bot*i);
            top*=a; top*=a;
            bot*=c; bot*=c;
        }
        return acc;
    }
    readonly BigInteger log2 = Part(1,3);
    long Weight(int p) {
        long w;
        if(logs.TryGetValue(p,out w)) return w;
        int r=1, e=0;
        while(2*r<=p) {r*=2; ++e;}
        BigInteger x=e*log2+Part(p-r,p+r);
        w=(long)(x>>43);
        if((x+36*(e+1))>>43 != w) throw new Exception("precision");
        logs.Add(p,w);
        return w;
    }
    public Meet(int k, int sec) {
        if(k<4 || k>16 || sec<1) throw new Exception("options");
        cap=k; seconds=sec;
    }
    void Factorize(int m) {
        for(int p=2;m>1;++p) {
            if(p*p>m) p=m;
            if(m%p!=0) continue;
            int q=1,e=0;
            while(m%p==0) {++e; m/=p; q*=p;}
            int copies = (2L*p*q>3*b+1) ? 2 : 1;
            factors.Add(new Factor {p=p,e=e,q=q,copies=copies,bound=(cap-copies)*e});
        }
    }
    static int Fill(List<Factor> fs, ref long[] a, ref int[] codes, long m, bool neg) {
        int len=1;
        foreach(var f in fs) len*=f.Width;
        if(len>MaxSide) throw new Exception("side limit");
        if(a.Length<len) {
            a=new long[Math.Min(MaxSide,len*2)];
            codes=new int[a.Length];
        }
        a[0]=0;
        int block=1;
        foreach(var f in fs) {
            long d=neg ? -f.log : f.log;
            for(int j=f.Width-1;j>=0;--j) {
                long off=(j-f.bound)*d%m;
                if(off<0) off+=m;
                int h=block*j;
                for(int i=0;i<block;++i) {
                    long t=off+a[i];
                    a[h+i]=(t>=m ? t-m : t);
                }
            }
            block*=f.Width;
        }
        for(int i=0;i<len;++i) codes[i]=i;
        Array.Sort(a,codes,0,len);
        return len;
    }
    static long Decode(List<Factor> fs, int id) {
        long z=0;
        foreach(var f in fs) {
            f.z=id%f.Width-f.bound;
            id/=f.Width;
            z+=f.z*f.log;
        }
        if(id!=0) throw new Exception("decode");
        return z;
    }
    void Hit(int l, int r, long t) {
        ++tested;
        long delta=t-Decode(leftF,l)-Decode(rightF,r);
        if(delta%modulus!=0) throw new Exception("residue");
        pivot.z=(int)(delta/modulus);
        if(Math.Abs(pivot.z)>pivot.bound) return;
        BigInteger scaled=(BigInteger)n*t;
        int s=(int)((scaled+S/2)/S);
        if(s<1 || s>=b) return;
        if((scaled-s*(BigInteger)S)>err*n ||
           (scaled-s*(BigInteger)S+err*n)*24*n*n < -(BigInteger)s*s*s*S) return;
        int mi=4, charge=0;
        BigInteger u=1,v=1;
        foreach(var f in factors) {
            if(f.q>s) return;
            mi=Math.Max(mi,f.copies+(Math.Abs(f.z)+f.e-1)/f.e);
            charge+=(f.q-1)*f.copies;
            if(f.z>0) u*=BigInteger.Pow(f.p,f.z);
            else v*=BigInteger.Pow(f.p,-f.z);
        }
        int ma=Math.Min(cap,Math.Min(2*s-charge,2*b+2-2*s));
        if(mi>ma || u<=v) return;
        var disc=(u-v)*(u-v)*n*n-u*v*s*s;
        if(disc<=0 || 12*disc>=u*v) return;
        ++hits;
        string zrow="";
        foreach(var f in factors) {
            if(zrow!="") zrow+=",";
            zrow+="["+f.p+","+f.z+"]";
        }
        string row="["+b+","+s+","+mi+","+ma+",["+zrow+"]]";
        if(writer!=null) writer.WriteLine(row);
        if(hits<=10) Console.WriteLine("Candidate "+row);
    }
    void Sweep(int l,int r) {
        long width=S/b+err+1;
        if(width>=modulus || err*n>=S/4) throw new Exception("precision");
        long slack=err*n;
        long cut=S-slack-S/(24*b)-1;
        // 0 < left - right (mod pivot) <= width.
        int j=0;
        while(j<r && right[j]<modulus-width) ++j;
        j-=r;
        for(int i=0;i<l;++i) {
            long a=left[i], d=a-width;
            while(j<r && (j<0 ? right[j+r]-modulus : right[j])<d) ++j;
            int h=j;
            while(h<r) {
                long val=h<0 ? right[h+r]-modulus : right[h];
                if(val>=a) break;
                ++pairs;
                long t=a-val;
                // Deliberate reduction modulo 2^53 through the low word.
                long low=unchecked(t*n)&(S-1);
                if(low<=slack || low>=cut) Hit(iLeft[i],iRight[h<0?h+r:h],t);
                ++h;
            }
        }
    }
    void One() {
        n=(long)b*(b+1);
        factors.Clear();
        Factorize(b); Factorize(b+1);
        err=0;
        int cost=0;
        long vol=1;
        foreach(var f in factors) {
            if(f.q>=b) return;
            cost+=f.copies*(f.q-1);
            err+=f.bound;
            vol*=f.Width;
        }
        if(cost+4>2*(b-1)) return;
        ++cases;
        totalVectors+=vol;
        factors.Sort((a,c)=>a.p.CompareTo(c.p));
        var order=new List<Factor>(factors);
        order.Sort((a,c)=>c.Width!=a.Width ? c.Width.CompareTo(a.Width) : c.p.CompareTo(a.p));
        pivot=order[0];
        leftF.Clear(); rightF.Clear();
        foreach(var f in factors) f.log=Weight(f.p);
        modulus=pivot.log;
        int l=1,r=1;
        for(int j=1;j<order.Count;++j) {
            var f=order[j];
            if(l<=r){leftF.Add(f); l*=f.Width;}
            else {rightF.Add(f); r*=f.Width;}
        }
        if(Fill(leftF,ref left,ref iLeft,modulus,false)!=l ||
           Fill(rightF,ref right,ref iRight,modulus,true)!=r) throw new Exception("length");
        totalSides+=l+r;
        Sweep(l,r);
    }
    void Report(string label) {
        Console.WriteLine("{0} k={1} through {2} rows={3} searched={4} vectors={5} sides={6} pairs={7} tested={8} hits={9} sec={10:F2}",
            label,cap,b,checkedRows,cases,totalVectors,totalSides,pairs,tested,hits,sw.Elapsed.TotalSeconds);
    }
    public void Run(int lo,int hi,string path) {
        if(lo<2 || hi<lo || hi>1000000) throw new Exception("range");
        if(!String.IsNullOrEmpty(path))
            writer=new StreamWriter(new FileStream(path,FileMode.CreateNew,FileAccess.Write,FileShare.Read));
        try {
            for(b=lo;b<=hi;++b) {
                if(sw.Elapsed.TotalSeconds>seconds) throw new TimeoutException("at "+b);
                One();
                ++checkedRows;
                if(b%5000==0) {
                    if(writer!=null) writer.Flush();
                    Report("Partial");
                }
            }
            --b;
            Report("Completed");
        } finally { if(writer!=null) writer.Dispose(); }
    }
}
