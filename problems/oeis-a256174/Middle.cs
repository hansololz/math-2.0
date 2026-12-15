// Midpoint checker. Every integral product has a unique middle atom.
// No pending-light table. A budget calculation bounds the depth of each
// level horizontally (up to three disjoint resonant separators per atom).
using System;
using System.Collections.Generic;
using System.Numerics;
using System.Diagnostics;
using System.IO;

public sealed class Middle {
    readonly int p,n,t,s,full,timeout,budget,rho,required;
    readonly int[] powers,prices,inverses;
    readonly int[][] rows;
    readonly int[,] cost,energy,side;
    readonly int[][] pay;
    readonly int[][] reduced;
    readonly bool fuse=Environment.GetEnvironmentVariable("BF_FUSE285")=="1";
    readonly int[] digitRate;
    readonly W[] lights;
    readonly Stopwatch watch=Stopwatch.StartNew();
    readonly int[] deficits;
    readonly bool arc;
    readonly bool runArc=Environment.GetEnvironmentVariable("BF_RUN_ARC")=="1";
    readonly bool widthArc=Environment.GetEnvironmentVariable("BF_WIDTH")=="1";
    readonly bool lengthIndex=Environment.GetEnvironmentVariable("BF_SIDE")=="1";
    readonly bool pivotIndex=Environment.GetEnvironmentVariable("BF_PIVOT")=="1";
    readonly bool dominant=Environment.GetEnvironmentVariable("BF_DOMINANT")=="1";
    readonly bool rayLimit=Environment.GetEnvironmentVariable("BF_RAY")=="1";
    readonly bool twoSmall=Environment.GetEnvironmentVariable("BF_TWO_SMALL")=="1";
    readonly bool three=Environment.GetEnvironmentVariable("BF_THREE")=="1";
    int[,,] headCap;
    readonly int targetHeight,targetEnd;
    readonly bool replay=Environment.GetEnvironmentVariable("BF_REPLAY")=="1";
    readonly List<string>[] interiors;
    readonly List<string>[,] endpoints,atZero;
    long recorded,joined,within,balanced;
    readonly int rigid,orient;
    long attempts,products,closures,prefixes,found,stored;
    int next=30;
    const int Inf=10000000;
    class W {
        public string text;
        public int m,c,rate,idx;
        public int aa=-1,bb,dd,ff;
        public int modA=-1,modB,modD,modF;
        public BigInteger a,b,d,f;
        public W(string w,int mass,int net,BigInteger A,BigInteger B,BigInteger D,BigInteger F) {
            text=w;m=mass;c=m-w.Length;rate=net;a=A;b=B;d=D;f=F;
        }
    }
    class G {
        public W w;
        public int gain,sign,idx;
    }
    readonly List<W>[] words,atoms;
    readonly List<W> gaps=new List<W>();
    readonly List<W>[] rays;
    readonly List<G>[] from;
    readonly List<G> shortPaths=new List<G>();
    readonly bool packed=Environment.GetEnvironmentVariable("BF_PACK285")=="1";
    // All nongains from the same aligned input share f,d, the prefix
    // text and the projective ray at infinity. Keep their last digits.
    sealed class Pack {
        public string prefix;
        public int mass,sign,height;
        public BigInteger f,d;
        public List<int> endings=new List<int>();
    }
    readonly List<Pack> packs=new List<Pack>();
    int packedDigits;
    readonly int[] longest;
    readonly int[,,] stops,zeros;
    readonly W one=new W("",0,0,1,0,0,1);
    static int[] Parse(string x){return Array.ConvertAll(x.Split(' '),int.Parse);}
    int ray(BigInteger a,BigInteger b){
        int x=(int)(a%p+p)%p,y=(int)(b%p+p)%p;
        if(x==0&&y==0)throw new Exception("zero ray");
        return y==0?p:x*inverses[y]%p;
    }
    public Middle(int B,int seconds,string file) {
        timeout=seconds;
        string[] lines=File.ReadAllLines(file);
        powers=Parse(lines[0]);
        rows=new int[lines.Length-1][];
        for(int i=0;i<rows.Length;i++)rows[i]=Parse(lines[i+1]);
        if(dominant&&(replay||rows.Length!=1||rows[0][3]==0))
            throw new ArgumentException("dominant climb needs one nonzero height");
        targetHeight=Math.Abs(rows[0][3]);
        targetEnd=rows[0][3]<0?1:0;
        if(rayLimit&&!dominant)throw new ArgumentException("ray limit requires dominant climb");
        p=powers[powers.Length-1];n=B*(B+1);t=n/p;
        if(p*t!=n||t%p==0||B>300||p>100||p<5)throw new ArgumentException();
        inverses=new int[p];
        for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inverses[i]=j;
        bool cyclic=B!=272&&Environment.GetEnvironmentVariable("BF_CYCLIC_FEE")=="1";
        bool multi=B==272&&Environment.GetEnvironmentVariable("BF_CYCLIC_FEE")=="1";
        bool ext=Environment.GetEnvironmentVariable("BF_FEES_EXT")=="1";
        bool extra=Environment.GetEnvironmentVariable("BF_EXTRA285")=="1";
        if(packed&&(!extra||dominant||replay||rayLimit))throw new Exception("packed mode");
        if(fuse&&(!packed||B!=285||p!=19))throw new Exception("expected packed 285");
        if(extra&&(!ext||multi||cyclic))throw new Exception("extra prices");
        if(ext) {
            if(B!=285||p!=19||lines[0]!="2 3 5 11 13 19")throw new Exception("expected B=285");
            foreach(int[] v in rows)if(2*v[0]-v[1]<=315)throw new Exception("outside prefix coverage");
            if(extra)foreach(int[] v in rows) {
                int cap=2*v[0]-v[1];
                if(cap<336||cap>400)throw new Exception("length envelope");
                int exponent=Math.Max(Math.Abs(v[11]),Math.Max(Math.Abs(v[12]),Math.Abs(v[13])));
                v[1]=Math.Max(v[1],exponent+8);
            }
        }
        if(multi&&(rows.Length!=1||lines[0]!="16 3 7 13 17"))throw new Exception("fee row");
        if(cyclic) {
            if(B!=275||rows.Length!=1||rows[0][0]!=247||rows[0][1]!=29||
                rows[0][10]!=-39||lines[0]!="4 3 25 11 23")throw new Exception("cyclic fee input");
        }
        prices=new int[powers.Length-1];deficits=new int[prices.Length];
        for(int j=0;j<prices.Length;j++) {
            // A larger power matters only if one digit can cover it and p.
            if(powers[j]>=p && powers[j]*p<=B)throw new ArgumentException("overlapping larger power");
            int val=Inf;
            foreach(int[] v in rows)val=Math.Min(val,v[8+powers.Length+j]);
            if(cyclic)val=(new int[]{3,2,76,10})[j];
            if(ext)val=(new int[]{1,2,4,30,60})[j];
            if(extra&&j==2)val=8;
            if(multi) {
                int k=rows[0][1],z=Math.Abs(rows[0][8+j]);
                int floor=j==0?Math.Max(15,4*k-z+11):(powers[j]-1)*Math.Max(1,k-z);
                val=Math.Min(floor,(new int[]{30,6,30,24})[j]);
            }
            prices[j]=val;required+=val;
        }
        foreach(int[] v in rows) {
            s=Math.Max(s,v[0]);budget=Math.Max(budget,2*v[0]-v[1]);
        }
        full=s*2;
        pay=new int[s+1][];
        for(int r=1;r<=s;r++) {
            int rem=r-1,h=-1;
            pay[r]=new int[prices.Length];
            for(int j=0;j<prices.Length;j++)if(r%powers[j]==0) {
                pay[r][j]=powers[j]-1;rem-=pay[r][j];
                if(h==-1||powers[h]<powers[j])h=j;
            }
            if(ext) {
                // Capped fees at 11 and 13, verified by fees285.py.
                if(r%11==0)pay[r][3]=10*Math.Min(3,r/11);
                if(r%13==0)pay[r][4]=12*Math.Min(5,r/13);
                if(extra) {
                    if(r%5==0&&r!=5)pay[r][2]=8;
                    if(r==65)pay[r][4]=48;
                }
                rem=r-1;
                foreach(int amt in pay[r])rem-=amt;
                if(r%19==0&&rem<18*Math.Min(4,r/19))throw new Exception("net price");
            } else if(multi) {
                int[] v=pay[r];
                if(r%16!=0)for(int h2=r;h2%2==0;h2/=2)v[0]++;
                if(r%32==0)v[0]=30;
                if(r%3==0&&r!=21)v[1]=Math.Min(6,r/3*2);
                if(r%7==0)v[2]=Math.Min(30,r/7*6);
                if(r%13==0)v[3]=Math.Min(24,r/13*12);
                rem=r-1-v[0]-v[1]-v[2]-v[3];
            } else if(cyclic) {
                if(r%25==0)pay[r][2]+=rem;
                else if(r%5==0){pay[r][2]=4;rem-=4;}
            } else if(h>=0&&r%p!=0)pay[r][h]+=rem;
            if(rem<0)throw new Exception("fees");
        }
        if(extra){
            reduced=new int[s+1][];
            for(int r=1;r<=s;r++){
                reduced[r]=(int[])pay[r].Clone();
                if(r%11==0&&r%121!=0)reduced[r][3]=4;
                if(r%13==0&&r%169!=0)reduced[r][4]=8;
            }
        }
        if(multi&&Environment.GetEnvironmentVariable("BF_SINGLE")=="1"){
            // If a high is known to have non-high neighbours on both
            // sides, it cannot be part of a vanishing string unless
            // it already vanishes by itself. Keep equality credit.
            reduced=new int[s+1][];
            for(int r=1;r<=s;r++){
                reduced[r]=new int[prices.Length];
                for(int j=0;j<prices.Length;j++){
                    int q=powers[j],mod=j==0?2:q;
                    int k=rows[0][1],z=Math.Abs(rows[0][8+j]);
                    int J=j==0?Math.Max(15,4*k-z+11):(q-1)*Math.Max(1,k-z);
                    int w=Math.Min(q-1,pay[r][j]);
                    reduced[r][j]=r%(q*mod)==0?pay[r][j]:(w*prices[j]+J-1)/J;
                }
            }
        }
        // Lower bound on the price of ANY contiguous pure-high word
        // whose continuant is zero mod p, by projective shortest paths.
        int[] best=new int[p+1];
        for(int i=0;i<p;i++)best[i]=Inf;
        for(int i=0;i<p;i++) {
            int[] copy=(int[])best.Clone();
            for(int j=1;j<=p;j++)for(int r=p;r<=s;r+=p) {
                int k=ray((r/p)*(j==p?1:j)+t*(j==p?0:1),t*(j==p?1:j));
                int v=r-1;
                foreach(int u in pay[r])v-=u;
                best[k]=Math.Min(best[k],copy[j]+v);
            }
        }
        rho=best[0];
        digitRate=new int[s+1];
        lights=new W[s+1];
        if(fuse)for(int r=1;r<=s;r++){
            int y=r-1;
            for(int i=0;i<prices.Length;i++)y-=Math.Min(prices[i],pay[r][i]);
            if(y<0)throw new Exception("cost");
            digitRate[r]=y;
        }
        int tripleBudget=budget,tripleFees=required;
        if(multi) {
            // Three separators in one integral atom need four light
            // digits and three pure blocks of length at least two.
            if(p*p<=s)throw new Exception("short separator");
            int k=Math.Max(rows[0][1],Math.Abs(rows[0][3])+10);
            tripleBudget=2*s-k;tripleFees=0;
            for(int j=0;j<prices.Length;j++){
                int z=Math.Abs(rows[0][8+j]);
                int floor=j==0?Math.Max(15,4*k-z+11):(powers[j]-1)*Math.Max(1,k-z);
                tripleFees+=Math.Min(floor,(new int[]{30,6,30,24})[j]);
            }
        }
        if(three){
            if(!twoSmall||4*rho+required<=budget||(!extra&&3L*p*(rho/p+1)+4<=s))
                throw new Exception("three-separator limits");
        }else if(3*rho+tripleFees<=tripleBudget) {
            foreach(int[] v in rows)if(v[2]-Math.Abs(v[3])>=7)
                throw new Exception("Three separators not covered");
        }
        arc=rows.Length==1;
        if(replay) {
            if(!arc)throw new Exception("Replay needs one input");
            interiors=new List<string>[full+1];
            for(int i=0;i<=full;i++)interiors[i]=new List<string>();
            interiors[0].Add("");
            endpoints=new List<string>[2,full+1];atZero=new List<string>[2,full+1];
            for(int i=0;i<2;i++) {
                for(int j=0;j<=full;j++) {
                    endpoints[i,j]=new List<string>();atZero[i,j]=new List<string>();
                }
                endpoints[i,0].Add("");
            }
        }
        if(arc)for(int i=0;i<powers.Length;i++) {
            int a=rows[0][8+i];
            if(Math.Abs(a)+1==rows[0][2]&&(n/powers[i])%powers[i]!=0) {
                bool prime=true;
                for(int j=2;j*j<=powers[i];j++)if(powers[i]%j==0)prime=false;
                if(prime){rigid=powers[i];orient=Math.Sign(a);}
            }
        }
        cost=new int[full+1,full+1];energy=new int[full+1,full+1];side=new int[full+1,full+1];
        for(int g=0;g<=full;g++)for(int l=0;l<=full;l++) {
            cost[g,l]=-1;
            foreach(int[] v in rows) {
                int delta=Math.Max(0,Math.Abs(v[3])-g);
                if(l+delta>v[2])continue;
                cost[g,l]=Math.Max(cost[g,l],2*v[0]-Math.Max(v[1],l+delta));
                side[g,l]=Math.Max(side[g,l],v[0]-Math.Max(0,delta-1)/2);
                energy[g,l]=Math.Max(energy[g,l],v[4]);
            }
        }
        words=new List<W>[s+1];atoms=new List<W>[s+1];
        for(int i=0;i<=s;i++){words[i]=new List<W>();atoms[i]=new List<W>();}
        rays=new List<W>[p+1];from=new List<G>[p+1];
        for(int i=0;i<=p;i++){rays[i]=new List<W>();from[i]=new List<G>();}
        longest=new int[full+1];stops=new int[2,full+1,full+1];zeros=new int[2,full+1,full+1];
        Console.WriteLine("S={0} C={1} fees={2} discounted separator={3}",s,budget,required,rho);
    }
    void Report(string label) {
        Console.WriteLine("{0} {1:F2}s tested {2} words {3} closures {4} paths {5} kept {6}",
             label,watch.Elapsed.TotalSeconds,attempts,products,closures,prefixes,stored);
    }
    void Tick() {
        if((++attempts&65535)==0) {
            if(watch.Elapsed.TotalSeconds>timeout)throw new TimeoutException("midpoint incomplete");
            if(watch.Elapsed.TotalSeconds>next){Report("elapsed");next+=30;}
        }
    }
    // Return excess after crediting payments. Negative means inadmissible.
    int Allowed(string w,int m,int g,bool initial) {
        int len=w.Length,h=cost[g,len],value=m-len;
        if(h<value)return -1;
        int x=0,y=0,z=0;bool up=true;
        long moment=0,mean=0,E=0;
        for(int j=0;j<deficits.Length;j++)deficits[j]=prices[j];
        for(int i=0;i<len;i++) {
            int r=w[i];
            if(rigid!=0&&r%rigid==0) {
                if(i!=0&&i+1!=len||r*2>s||(r/rigid+orient*(n/rigid))%rigid!=0)return -1;
            }
            int k=z;
            if(up)x+=r;else y+=r;
            z=x-y;
            long sq=k*k+k*z+z*z;
            E+=r*sq;
            mean+=r*(k+z);
            if(arc)moment+=r*((6L*(x+y-r)-3*m)*(k+z)+2L*r*(k+2*z));
            up=!up;
            int[] a=pay[r];
            if(reduced==null) {
                for(int j=0;j<deficits.Length;j++)deficits[j]-=a[j];
            } else for(int j=0;j<deficits.Length;j++)if(a[j]!=0){
                int q=powers[j];
                bool open=r%q==0&&(i==0||i+1==len||w[i-1]%q==0||w[i+1]%q==0);
                deficits[j]-=open?a[j]:reduced[r][j];
            }
        }
        if(x>side[g,len]||y>side[g,len]||initial&&len!=0&&2*w[0]>s)return -1;
        for(int j=0;j<deficits.Length;j++)value+=Math.Max(0,deficits[j]);
        if(value>h)return -1;
        int max=energy[g,len];
        if(initial&&E+Math.Abs((long)z*z*z)>max)return -1;
        long free=4L*m*(max-E)+3*mean*mean;
        if(free<0)return -1;
        if(arc) {
            int[] row=rows[0];
            long dist=Math.Max(Math.Abs(moment)-12L*row[7],Math.Max(0,12L*row[6]-Math.Abs(moment)));
            long factor=(long)full*full*full-(long)m*m*m;
            if(full>450) {
                if((BigInteger)dist*dist*m>(BigInteger)free*factor)return -1;
            } else if(dist*dist*m>free*factor)return -1;
            long bound=4L*s*s*s*s-48L*row[5];
            if(runArc) {
                long outside=full-m,H=Math.Min(outside,h-(m-len)+3);
                if(H<Math.Abs(z))return -1;
                long ceiling=4*E-6*z*mean+3L*m*z*z+H*H*(3*outside-2*H);
                long minArea=Math.Max(0,2*Math.Abs(mean-(long)m*z)-(2*outside*H-H*H-(long)z*z));
                if(4L*full*ceiling-3*minArea*minArea<4*bound)return -1;
                if(widthArc) {
                    long shift=Math.Abs(z),width=(Math.Min(outside,h-(m-len)+4)+shift)/2;
                    long freeMass=outside+shift-2*width;
                    long total=Math.Abs(mean-(long)m*z)+(m-shift)*(width-shift);
                    long extra=Math.Max(0,total-freeMass*width);
                    long e4=4*E-6*z*mean+3L*m*z*z-shift*shift*shift+
                        width*width*(width*2+3*freeMass)+
                        3*(width-shift)*(total+Math.Abs(mean-(long)m*z));
                    if(full*e4-3*extra*extra<bound)return -1;
                }
            }
            long a=s-y,b=s-x;
            long A=mean+2*a*a-z*z;
            if(8*s*(E+2*a*a*a-(long)z*z*z)-3*A*A<bound) {
                A=mean-2*b*b+z*z;
                if(8*s*(E+2*b*b*b+(long)z*z*z)-3*A*A<bound)return -1;
            }
        }
        return value-required;
    }

    // Chronological concatenation. Matrix acts on columns.
    W Concat(W x,W y,int rate) {
        return new W(x.text+y.text,x.m+y.m,rate,
          y.a*x.a+y.b*x.d,y.a*x.b+y.b*x.f,
          y.d*x.a+y.f*x.d,y.d*x.b+y.f*x.f);
    }
    W Light(int digit){
        if(fuse){
            if(lights[digit]==null)lights[digit]=new W(((char)digit).ToString(),digit,digitRate[digit],digit,n,n,0);
            return lights[digit];
        }
        return new W(((char)digit).ToString(),digit,0,digit,n,n,0);
    }
    void Residues(W x) {
        if(x.modA>=0)return;
        int mod=p*p;
        x.modA=(int)(x.a%mod); x.modB=(int)(x.b%mod);
        x.modD=(int)(x.d%mod); x.modF=(int)(x.f%mod);
        if(x.modA<0||x.modB<0||x.modD<0||x.modF<0)throw new Exception("negative entry");
    }
    // r and its preceding scaled light matrix are both multiplied by p.
    void Close(W v,W sep,bool large,bool mirror) {
        int m=v.m+sep.m,l=v.text.Length+sep.text.Length;
        int top=large?full:s;
        if(m>=top)return;
        int cap=cost[0,l+1];
        if(cap<Math.Max(m-l,required+v.rate+sep.rate))return;
        Tick();
        W y=null;
        int q,d;
        if(fuse){
            Residues(v);Residues(sep);
            int a0=(sep.modA*v.modA+sep.modB*v.modD)%(p*p);
            d=(sep.modD*v.modA+sep.modF*v.modD)%p;
            if(a0%p!=0||d==0)throw new Exception("bad separator");
            q=a0/p;
        } else {
            y=Concat(v,sep,0);
            if(y.a%p!=0||y.d%p==0)throw new Exception("bad separator");
            q=(int)(y.a/p%p);
            d=(int)(y.d%p);
        }
        if(q==0)return;
        int start=(p-d*(t%p)*inverses[q]%p)%p;
        if(start==0)throw new Exception("zero final light");
        int end=Math.Min(Math.Min(top-m,s),cap-m+l+1);
        for(int r=start;r<=end;r+=p) {
            if(large&&m+r<=s)continue;
            if(fuse&&required+v.rate+sep.rate+digitRate[r]>cap)continue;
            if(y==null)y=Concat(v,sep,0);
            string w=y.text+(char)r;
            int rate=Allowed(w,m+r,0,false);
            if(rate<0)continue;
            BigInteger aa=(r*y.a+n*y.d), bb=(r*y.b+n*y.f), dd=n*y.a, ff=n*y.b;
            int div=p*p;
            if(aa%div!=0||bb%div!=0||dd%div!=0||ff%div!=0)throw new Exception("nonintegral");
            W a=new W(w,m+r,rate,aa/div,bb/div,dd/div,ff/div);
            closures++;
            if(!large)atoms[m+r].Add(a);
            else {
                Expand(a);
                if(mirror) {
                    char[] chars=w.ToCharArray();Array.Reverse(chars);
                    Expand(new W(new string(chars),m+r,rate,a.a,a.d,a.b,a.f));
                }
            }
        }
    }
    // Two separators may fit below the small mass cutoff. The second
    // separator to be registered triggers both chronological orders.
    void SmallPair(W left,W right){
        int j=left.text.Length+right.text.Length+3;
        int mass=left.m+right.m,price=left.rate+right.rate;
        if(price+required>cost[0,j])return;
        int top=Math.Min(s-mass-1,cost[0,j]-left.c-right.c+2);
        for(int i=1;i<top;i++)if(i%p!=0){
            W u=Concat(Light(i),left,0);
            for(int r=1;r+i<=top;r++)if(r%p!=0){
                Tick();
                BigInteger f=(r*u.a+n*u.d)/p;
                if(f%p==0)continue;
                W pending=new W(u.text+(char)r,u.m+r,left.rate,
                    f,(r*u.b+n*u.f)/p,t*u.a,t*u.b);
                Close(pending,right,false,false);
            }
        }
    }
    // Append an exposed light to a pending scaled product after its
    // separator, requiring that this is not yet an integral closure.
    W NextLight(W y,int r){
        BigInteger aa=(r*y.a+n*y.d)/p;
        if(aa%p==0)return null;
        string w=y.text+(char)r;
        int net=Allowed(w,y.m+r,1,false);
        if(net<0)return null;
        return new W(w,y.m+r,net,aa,(r*y.b+n*y.f)/p,t*y.a,t*y.b);
    }
    void ThreeGaps(W x,W y,W z,bool large=true){
        int m=x.m+y.m+z.m,j=x.text.Length+y.text.Length+z.text.Length+4;
        int maximum=large?full:s;
        if(m+4>maximum)return;
        int cap=cost[0,j];
        if(x.rate+y.rate+z.rate+required>cap)return;
        int top=Math.Min(maximum-m-1,cap-x.c-y.c-z.c+3);
        for(int i=1;i<=s&&i+2<=top;i++)if(i%p!=0){
            W a=Concat(Light(i),x,0);
            for(int r=1;r<=s&&r+i+1<=top;r++)if(r%p!=0){
                Tick();
                W b=NextLight(a,r);
                if(b==null||b.rate+y.rate+z.rate+required>cap)continue;
                W c=Concat(b,y,0);
                for(int u=1;u<=s&&i+r+u<=top;u++)if(u%p!=0){
                    Tick();
                    W d=NextLight(c,u);
                    if(d!=null&&d.rate+z.rate+required<=cap)Close(d,z,large,false);
                }
            }
        }
    }
    void Triples(W gap){
        // Large outputs with all-small gaps are visited at the final sweep.
        // If one gap is large it can occur in any of the three positions.
        foreach(W b in gaps){
            if(gap.rate+b.rate+rho+required>budget)break;
            foreach(W c in gaps){
                if(gap.rate+b.rate+c.rate+required>budget)break;
                ThreeGaps(gap,b,c);
                if(gap.m>s){ThreeGaps(b,gap,c);ThreeGaps(b,c,gap);}
            }
        }
    }
    void Surround(W gap,bool large) {
        int top=large?full:s;
        int l=gap.text.Length+2;
        if(gap.m+2>top)return;
        int max=Math.Min(Math.Min(s,top-gap.m-1),cost[0,l]-gap.c+1);
        for(int i=1;i<=max;i++)if(i%p!=0)Close(Light(i),gap,large,false);
        if(three&&large&&gap.rate+2*rho+required<=budget)Triples(gap);
        if(three&&!large&&gap.m+2*(rho+1)+4<=s) {
            // gaps includes the newly registered gap. Fix its first
            // occurrence in the ordered triple to avoid duplicates.
            foreach(W left in gaps) {
                if(left.m+gap.m+rho+1+4>s)break;
                foreach(W right in gaps) {
                    if(left.m+right.m+gap.m+4>s)break;
                    ThreeGaps(gap,left,right,false);
                    if(left!=gap)ThreeGaps(left,gap,right,false);
                    if(left!=gap&&right!=gap)ThreeGaps(left,right,gap,false);
                }
            }
        }
        if(twoSmall&&!large&&gap.rate+rho+required<=budget){
            foreach(W prior in gaps){
                if(prior.m+gap.m+3>s)break;
                if(prior.rate+gap.rate+required>budget)continue;
                SmallPair(gap,prior);
                if(prior!=gap)SmallPair(prior,gap);
            }
        }
        // If there are two separators one of them is small.
        if(!large||gap.rate+rho+required>budget||gap.m+rho+3>full)return;
        max=Math.Min(Math.Min(s,top-gap.m-rho-2),budget-gap.c-rho+1);
        for(int i=1;i<=max;i++)if(i%p!=0) {
            W y=Concat(Light(i),gap,0);
            for(int j=1;j<=Math.Min(max-i+1,s);j++)if(j%p!=0) {
                Tick();
                BigInteger aa=(j*y.a+n*y.d)/p;
                if(aa%p==0)continue;
                string w=y.text+(char)j;
                int net=Allowed(w,y.m+j,1,false);
                if(net<0||net+rho+required>budget)continue;
                W pending=new W(w,y.m+j,net,aa,(j*y.b+n*y.f)/p,t*y.a,t*y.b);
                foreach(W k in gaps) {
                    if(net+k.rate+required>budget)break;
                    Close(pending,k,true,gap.m>s);
                }
            }
        }
    }
    // Pull a projective ray back through the integral matrix by adjugation.
    int Pull(W x,int k){
        if(x.m==0)return k;
        if(x.aa<0){
            x.aa=(int)(x.a%p);x.bb=(int)(x.b%p);
            x.dd=(int)(x.d%p);x.ff=(int)(x.f%p);
        }
        int f=k==p?1:k,g=k==p?0:1;
        int a=((x.ff*f-x.bb*g)%p+p)%p,b=((x.aa*g-x.dd*f)%p+p)%p;
        if(a==0&&b==0)throw new Exception("singular pull");
        return b==0?p:a*inverses[b]%p;
    }
    void HeadLimits(){
        // A non-resonant large integral word is only used in Jump.
        // The complete table of possible short heads is known now.
        int J=rows[0][2]-targetHeight;
        headCap=new int[p,J+1,full+1];
        for(int i=0;i<p;i++){
            foreach(G h in from[i]){
                int mass=full-h.w.m-(targetHeight-h.gain);
                for(int j=0;j<=J;j++){
                    int l=j+h.w.text.Length;
                    if(l>full||cost[h.gain,l]<0)break;
                    int rate=cost[h.gain,l]-required-h.w.rate;
                    headCap[i,j,mass]=Math.Max(headCap[i,j,mass],rate+1);
                }
            }
            for(int j=0;j<=J;j++)for(int m=full-1;m>s;m--)
                headCap[i,j,m]=Math.Max(headCap[i,j,m],headCap[i,j,m+1]);
        }
    }
    // The pivot is the first atom to bring mass to at least half.
    void Product(W u,W a,W v,bool large) {
        Tick();
        int m=u.m+a.m+v.m,j=u.text.Length+a.text.Length+v.text.Length;
        if(a.rate+u.rate+v.rate+required>cost[0,j]||m-j>cost[0,j])return;
        if(2*u.m>=m||2*v.m>m||large!=(m>s))throw new Exception("midpoint");
        int key=-1;
        if(large&&rayLimit){
            key=Pull(u,Pull(a,v.idx));
            if(key!=p&&a.rate+u.rate+v.rate>=headCap[key,j,m])return;
        }
        W y=a;
        if(u.m+v.m>0) {
            string w=string.Concat(u.text,a.text,v.text);
            int rate=Allowed(w,m,0,false);
            if(rate<0)return;
            y=u.m==0?Concat(a,v,rate):v.m==0?Concat(u,a,rate):Concat(Concat(u,a,0),v,rate);
        }
        y.idx=ray(-y.b,y.a);
        if(key>=0&&y.idx!=key)throw new Exception("pull mismatch");
        if(m==full&&y.a+y.b!=y.d+y.f)return;
        products++;
        if(replay)Note(interiors[m],y.text);
        longest[m]=Math.Max(longest[m],j+1);
        if(!large) {
            if(++stored>(fuse?4500000:packed?1900000:1500000))throw new Exception("storage limit");
            words[m].Add(y);
            rays[y.idx].Add(y);
            if(y.idx==p){gaps.Add(y);Surround(y,false);}
        } else {
            if(y.idx==p)Surround(y,true);
            foreach(G head in from[y.idx]) {
                if(head.w.rate+y.rate+required>budget)break;
                Jump(head,y,true);
            }
            if(packed&&y.idx==p)foreach(Pack h in packs){
                if(h.endings[0]/512+y.rate+required>budget)break;
                Unpack(h,y);
            }
        }
    }
    struct Pair {
        public W x,y;
        public int rate;
        public Pair(W a,W b){x=a;y=b;rate=x.rate+y.rate;}
    }
    readonly List<Pair> pairs=new List<Pair>();
    readonly List<List<Pair>> byLength=new List<List<Pair>>();
    void IndexSides(){
        if(!lengthIndex)throw new ArgumentException("pivot needs side index");
        // For any nonsingleton pivot the remaining two sides fit
        // after paying for a closed atom. Group first by length.
        int least=p*p>s?4:3,room=full-p*(rho/p+1)-2;
        var lists=new List<W>[full+1];
        for(int i=0;i<=full;i++)lists[i]=new List<W>();
        foreach(var list in words)foreach(var x in list)lists[x.text.Length].Add(x);
        foreach(var list in lists)list.Sort((x,y)=>x.rate.CompareTo(y.rate));
        for(int j=0;j+least<=full&&cost[0,j+least]>=0;j++){
            int cap=cost[0,j+least]-required-rho;
            for(int i=0;i<=j;i++)foreach(var x in lists[i]){
                if(x.rate>cap)break;
                foreach(var y in lists[j-i]){
                    if(y.rate+x.rate>cap)break;
                    if(x.m+y.m>room)continue;
                    if(pairs.Count>=(fuse?15000000:8000000))throw new Exception("pivot index limit");
                    pairs.Add(new Pair(x,y));
                }
            }
        }
    }
    void Expand(W a) {
        // If pivot exceeds s both side words together have mass < s.
        if(a.m>s||pivotIndex&&a.text.Length>1) {
            if(lengthIndex) {
                for(int j=0;j<byLength.Count;j++){
                    int joined=j+a.text.Length;
                    if(joined>full||cost[0,joined]<0)break;
                    int left=cost[0,joined]-required-a.rate;
                    foreach(Pair q in byLength[j]){
                        if(q.rate>left)break;
                        int m=q.x.m+q.y.m+a.m;
                        if(m>s&&m<=full&&q.x.m*2<m&&q.y.m*2<=m)Product(q.x,a,q.y,true);
                    }
                }
                return;
            }
            foreach(Pair q in pairs) {
                if(q.rate+a.rate+required>budget)break;
                if(q.x.m+q.y.m+a.m<=full)Product(q.x,a,q.y,true);
            }
        } else {
            // For small pivots l-r<a and r-l<=a.
            for(int l=0;l<=s;l++)foreach(W u in words[l]) {
                if(u.rate+a.rate+required>budget)break;
                int lo=Math.Max(Math.Max(0,l-a.m+1),s+1-l-a.m);
                int hi=Math.Min(s,Math.Min(a.m+l,full-a.m-l));
                for(int r=lo;r<=hi;r++)foreach(W v in words[r]) {
                    if(v.rate+u.rate+a.rate+required>budget)break;
                    Product(u,a,v,true);
                }
            }
        }
    }
    void Build() {
        // Every separator contains a pure high block of mass > rho
        // (its net excess is at least rho), hence a multiple of p.
        if(!twoSmall&&2L*p*(rho/p+1)<=s&&2*rho+required<=budget)
            throw new Exception("two small gaps may fit");
        words[0].Add(one);rays[0].Add(one);longest[0]=1;
        for(int m=p;m<=s;m++) {
            if(m%p==0) {
                string w=((char)m).ToString();
                int v=Allowed(w,m,0,false);
                if(v>=0)atoms[m].Add(new W(w,m,v,m/p,t,t,0));
            }
            for(int a=p;a<=m;a++)foreach(W x in atoms[a]) {
                for(int l=Math.Max(0,(m+1)/2-a);l<=(m-1)/2&&l<=m-a;l++) {
                    int r=m-l-a;
                    foreach(W u in words[l])foreach(W v in words[r])Product(u,x,v,false);
                }
            }
        }
        if(pivotIndex)IndexSides();
        else for(int l=0;l<=s;l++)foreach(W x in words[l])for(int r=0;l+r<s;r++)
            foreach(W y in words[r]) {
                if(lengthIndex){
                    // This list is used only around a pivot of mass >s.
                    // A high atom alone cannot be that large. Two lights
                    // and a pure pole are necessary in a closed atom.
                    int sideLength=x.text.Length+y.text.Length;
                    int least=p*p>s?4:3;
                    if(sideLength+least>full||cost[0,sideLength+least]<0)continue;
                    if(x.rate+y.rate+rho+required>cost[0,sideLength+least])continue;
                }
                if(pairs.Count>2000000)throw new Exception("side limit");
                pairs.Add(new Pair(x,y));
            }
        pairs.Sort((x,y)=>x.rate.CompareTo(y.rate));
        int count=pairs.Count;
        if(lengthIndex){
            foreach(Pair pair in pairs){
                int j=pair.x.text.Length+pair.y.text.Length;
                while(byLength.Count<=j)byLength.Add(new List<Pair>());
                byLength[j].Add(pair);
            }
            pairs.Clear();
            pairs.TrimExcess();
        }
        Comparison<W> byPrice=(x,y)=>x.rate.CompareTo(y.rate);
        gaps.Sort(byPrice);
        foreach(List<W> w in words)w.Sort(byPrice);
        foreach(List<W> w in rays)w.Sort(byPrice);
        Console.WriteLine("small resonances {0} side pairs {1}",gaps.Count,count);
    }

    void Unpack(Pack h,W tail) {
        foreach(int code in h.endings) {
            int r=code%512,rate=code/512;
            if(tail!=null&&rate+tail.rate+required>budget)break;
            if(tail!=null&&h.mass+r+tail.m>=full)continue;
            W w=new W(h.prefix+(char)r,h.mass+r,rate,r*h.f+h.d,n*h.f,0,0);
            G x=new G{w=w,sign=h.sign,gain=h.height,idx=p};
            if(tail!=null)Jump(x,tail,true);
            else foreach(W t0 in rays[p]){
                if(t0.rate+rate+required>budget)break;
                Jump(x,t0,true);
            }
        }
    }
    // Form every possible climb up to its first visit to a given height.
    void Jump(G head,W tail,bool large) {
        Tick();
        W x=head.w;
        int m=x.m+tail.m;
        int top=large?full:s;
        if(m>=top)return;
        int j=x.text.Length+tail.text.Length,a=head.sign,g=head.gain;
        int cap=cost[g+1,j+1],c=m-j;
        if(c>cap||required+x.rate+tail.rate>cap)return;
        if((replay||j+1>zeros[a,g,m])&&Allowed(x.text+tail.text,m,g,true)>=0) {
            zeros[a,g,m]=Math.Max(zeros[a,g,m],j+1);
            if(replay)Note(atZero[a,g],x.text+tail.text);
        }
        BigInteger f=tail.a*x.a+tail.b*x.b,d=t*(tail.d*x.a+tail.f*x.b);
        if(f%p!=0||d%p==0)throw new Exception("wrong input");
        f/=p;
        int res=ray(-d,f); // infinity means no gain is possible
        int hi=Math.Min(s,Math.Min(cap-c+1,top-m)),lo=large?Math.Max(1,s-m+1):1;
        Pack pack=null;
        for(int r=lo;r<=hi;r++) {
            if(r%p==0)continue;
            bool gain=r%p==res;
            if(!gain&&r-1+c+rho>cap)continue;
            int h=g+(gain?1:0);
            string w=x.text+tail.text+(char)r;
            int net=Allowed(w,m+r,h,true);
            if(net<0||!gain&&net+rho+required>cap)continue;
            if(gain) {
                stops[a,h,m+r]=Math.Max(stops[a,h,m+r],j+2);
                if(replay)Note(endpoints[a,h],w);
            }
            BigInteger X=r*f+d,Y=n*f;
            if(gain){X/=p;Y/=p;}
            int idx=ray(X,Y);
            bool share=packed&&!large&&!gain;
            if(share){
                if(idx!=p||r>=512||net<0)throw new Exception("packing invariant");
                if(pack==null) {
                    if(++stored>(fuse?4500000:1900000))throw new Exception("pack storage");
                    pack=new Pack{prefix=x.text+tail.text,mass=m,sign=a,height=h,f=f,d=d};
                    packs.Add(pack);
                }
                if(++packedDigits>(fuse?6500000:3000000))throw new Exception("ending storage");
                pack.endings.Add(512*net+r);
            }
            Path(new G{w=new W(w,m+r,net,X,Y,0,0),sign=a,gain=h,idx=idx},large,share);
        }
    }
    void Path(G x,bool large,bool share=false) {
        prefixes++;
        if(dominant&&x.gain>=targetHeight)return;
        // The two-small joins can run immediately. For a later large
        // integral tail, reserve its mass > s plus the unearned gains.
        if(!large&&!share&&(!dominant||x.w.m+targetHeight-x.gain<s)) {
            if(++stored>(fuse?4500000:packed?1900000:1500000))throw new Exception("path storage");
            if(!dominant)shortPaths.Add(x);
            from[x.idx].Add(x);
        }
        foreach(W t0 in rays[x.idx]) {
            if(t0.rate+x.w.rate+required>budget)break;
            Jump(x,t0,large);
            if(dominant&&!large)Jump(x,t0,true);
        }
    }
    void Note(List<string> list,string w) {
        if(++recorded>1500000)throw new Exception("replay memory limit");
        list.Add(w);
    }
    static int Mass(string w) {
        int sum=0;
        foreach(int r in w)sum+=r;
        return sum;
    }
    void TryWord(string l,string gap,string r) {
        if((++joined&65535)==0&&watch.Elapsed.TotalSeconds>timeout)throw new TimeoutException("replay");
        int k=l.Length+gap.Length+r.Length;
        if(k<rows[0][1]||k>rows[0][2])return;
        within++;
        int first=0,pos=0;
        foreach(int i in l)if((pos++&1)==0)first+=i;
        foreach(int i in gap)if((pos++&1)==0)first+=i;
        for(int i=r.Length-1;i>=0;i--)if((pos++&1)==0)first+=r[i];
        if(first!=s)return;
        balanced++;
        char[] arr=r.ToCharArray();Array.Reverse(arr);
        string w=l+gap+new string(arr);
        BigInteger x=1,y=1;
        foreach(int i in w) {
            BigInteger a=i*x+n*y;
            y=n*x;x=a;
        }
        if(x==y)throw new Exception("return "+string.Join(",",Array.ConvertAll(w.ToCharArray(),c=>(int)c)));
    }
    void Replay() {
        for(int f=0;f<=full;f++) {
            int b=f-rows[0][3];
            if(b<0||b>full)continue;
            foreach(string l in endpoints[0,f])foreach(string r in endpoints[1,b]) {
                Tick();
                int m=full-Mass(l)-Mass(r);
                if(m<0||longest[m]==0||longest[m]-1+l.Length+r.Length<rows[0][1])continue;
                foreach(string gap in interiors[m])TryWord(l,gap,r);
            }
            foreach(string l in atZero[0,f])foreach(string r in atZero[1,b]) {
                Tick();
                int m=full-Mass(l)-Mass(r);
                if(m>=1&&m<=s&&m%p!=0)TryWord(l,((char)m).ToString(),r);
            }
        }
        Console.WriteLine("Replay complete records {0} joined {1} length {2} balanced {3} returns 0",
            recorded,joined,within,balanced);
    }
    void Conclude() {
        // Maximum length + 1 of (climb + climb + integral), or of
        // (aligned + aligned + central zero) at fixed signed height and mass.
        int[,] result=new int[2*full+1,full+1];
        List<int>[] heights=new List<int>[2];
        for(int h=0;h<2;h++) {
            heights[h]=new List<int>();
            for(int g=0;g<=full;g++)for(int m=0;m<=full;m++)
                if(stops[h,g,m]!=0){heights[h].Add(g);break;}
        }
        Console.WriteLine("height bounds {0} {1}",heights[0][heights[0].Count-1],heights[1][heights[1].Count-1]);
        bool[] target=new bool[full+1];
        foreach(int[] r in rows)target[2*r[0]]=true;
        foreach(int f in heights[0])foreach(int b in heights[1]) {
            int index=f-b+full;
            int[] pa=new int[full+1],pz=new int[full+1];
            for(int l=0;l<=full;l++)for(int r=0;l+r<=full;r++) {
                int i=stops[0,f,l],j=stops[1,b,r];
                if(i*j!=0)pa[l+r]=Math.Max(pa[l+r],i+j-1);
                i=zeros[0,f,l];j=zeros[1,b,r];
                if(i*j!=0)pz[l+r]=Math.Max(pz[l+r],i+j-1);
            }
            for(int m=0;m<=full;m++)if(target[m]) {
                int len=0;
                for(int d=0;d<=m;d++) {
                    if(pa[m-d]*longest[d]!=0)len=Math.Max(len,pa[m-d]+longest[d]-1);
                    if(d%p!=0&&d<=s&&pz[m-d]>0)len=Math.Max(len,pz[m-d]+1);
                }
                result[index,m]=Math.Max(result[index,m],len);
            }
        }
        int largest=-Inf;
        foreach(int[] r in rows) {
            int upper=result[full+r[3],2*r[0]]-1;
            largest=Math.Max(largest,upper-r[1]);
            if(upper>=r[1]) {
                if(++found<=20)Console.WriteLine("pending {0} upper {1}",string.Join(" ",r),upper);
            }
        }
        Console.WriteLine("largest k surplus {0}, pending {1} of {2}",largest,found,rows.Length);
    }
    public void Check() {
        Build();
        if(packed)Report("before paths");
        for(int i=0;i<2;i++) {
            if(dominant&&i!=targetEnd)continue;
            stops[i,0,0]=1;
            int y=i==0?1:-1;
            Path(new G{w=new W("",0,0,1,y,0,0),idx=ray(1,y),sign=i,gain=0},false);
        }
        foreach(List<G> list in from)list.Sort((x,y)=>x.w.rate.CompareTo(y.w.rate));
        if(packed) {
            foreach(Pack h in packs)h.endings.Sort();
            packs.Sort((x,y)=>x.endings[0].CompareTo(y.endings[0]));
            Console.WriteLine("packed {0} nongains into {1} groups",packedDigits,packs.Count);
        }
        Report("small");
        foreach(G head in shortPaths)foreach(W word in rays[head.idx]) {
            if(word.rate+head.w.rate+required>budget)break;
            Jump(head,word,true);
        }
        foreach(Pack h in packs)Unpack(h,null);
        Report("short prefixes");
        if(rayLimit)HeadLimits();
        foreach(List<W> list in atoms)foreach(W a in list)Expand(a);
        Report("small pivots");
        foreach(W gap in gaps)Surround(gap,true);
        Report("complete");
        if(dominant) {
            int best=0;
            for(int h=1;h<=targetHeight;h++)for(int m=1;m<=full;m++)
                if(stops[targetEnd,h,m]>0)best=h;
            Console.WriteLine("dominant end {0} reached {1} required {2}, pending {3} of 1",
                              targetEnd,best,targetHeight,best<targetHeight?0:1);
            return;
        }
        Conclude();
        if(replay)Replay();
    }
}
