// Midpoint checker. Every integral product has a unique middle atom.
// No pending-light table. A budget calculation bounds the depth of each
// level horizontally (one or two disjoint resonant separators per atom).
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
    readonly Stopwatch watch=Stopwatch.StartNew();
    readonly int[] deficits;
    readonly bool arc;
    readonly int rigid,orient;
    long attempts,products,closures,prefixes,found,stored;
    int next=30;
    const int Inf=10000000;
    class W {
        public string text;
        public int m,c,rate,idx;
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
        p=powers[powers.Length-1];n=B*(B+1);t=n/p;
        if(p*t!=n||t%p==0||B>300||p>100||p<5)throw new ArgumentException();
        inverses=new int[p];
        for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inverses[i]=j;
        prices=new int[powers.Length-1];deficits=new int[prices.Length];
        for(int j=0;j<prices.Length;j++) {
            if(powers[j]>=p)throw new ArgumentException("core not biggest");
            int val=Inf;
            foreach(int[] v in rows)val=Math.Min(val,v[8+powers.Length+j]);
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
            if(h>=0&&r%p!=0)pay[r][h]+=rem;
            if(rem<0)throw new Exception("fees");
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
        if(3*rho+required<=budget) {
            foreach(int[] v in rows)if(v[2]-Math.Abs(v[3])>=7)
                throw new Exception("Three separators not covered");
        }
        arc=rows.Length==1;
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
            for(int j=0;j<deficits.Length;j++)deficits[j]-=a[j];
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
        return new W(((char)digit).ToString(),digit,0,digit,n,n,0);
    }
    // r and its preceding scaled light matrix are both multiplied by p.
    void Close(W v,W sep,bool large,bool mirror) {
        int m=v.m+sep.m,l=v.text.Length+sep.text.Length;
        int top=large?full:s;
        if(m>=top)return;
        int cap=cost[0,l+1];
        if(cap<Math.Max(m-l,required+v.rate+sep.rate))return;
        Tick();
        W y=Concat(v,sep,0);
        if(y.a%p!=0||y.d%p==0)throw new Exception("bad separator");
        int q=(int)(y.a/p%p);
        if(q==0)return;
        int start=(p-(int)(y.d%p)*(t%p)*inverses[q]%p)%p;
        if(start==0)throw new Exception("zero final light");
        int end=Math.Min(Math.Min(top-m,s),cap-m+l+1);
        for(int r=start;r<=end;r+=p) {
            if(large&&m+r<=s)continue;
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
    void Surround(W gap,bool large) {
        int top=large?full:s;
        int l=gap.text.Length+2;
        if(gap.m+2>top)return;
        int max=Math.Min(Math.Min(s,top-gap.m-1),cost[0,l]-gap.c+1);
        for(int i=1;i<=max;i++)if(i%p!=0)Close(Light(i),gap,large,false);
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
    // The pivot is the first atom to bring mass to at least half.
    void Product(W u,W a,W v,bool large) {
        Tick();
        int m=u.m+a.m+v.m,j=u.text.Length+a.text.Length+v.text.Length;
        if(a.rate+u.rate+v.rate+required>cost[0,j]||m-j>cost[0,j])return;
        if(2*u.m>=m||2*v.m>m||large!=(m>s))throw new Exception("midpoint");
        W y=a;
        if(u.m+v.m>0) {
            string w=string.Concat(u.text,a.text,v.text);
            int rate=Allowed(w,m,0,false);
            if(rate<0)return;
            y=u.m==0?Concat(a,v,rate):v.m==0?Concat(u,a,rate):Concat(Concat(u,a,0),v,rate);
        }
        y.idx=ray(-y.b,y.a);
        if(m==full&&y.a+y.b!=y.d+y.f)return;
        products++;
        longest[m]=Math.Max(longest[m],j+1);
        if(!large) {
            if(++stored>1500000)throw new Exception("storage limit");
            words[m].Add(y);
            rays[y.idx].Add(y);
            if(y.idx==p){gaps.Add(y);Surround(y,false);}
        } else {
            if(y.idx==p)Surround(y,true);
            foreach(G head in from[y.idx]) {
                if(head.w.rate+y.rate+required>budget)break;
                Jump(head,y,true);
            }
        }
    }
    struct Pair {
        public W x,y;
        public int rate;
        public Pair(W a,W b){x=a;y=b;rate=x.rate+y.rate;}
    }
    readonly List<Pair> pairs=new List<Pair>();
    void Expand(W a) {
        // If pivot exceeds s both side words together have mass < s.
        if(a.m>s) {
            foreach(Pair q in pairs) {
                if(q.rate+a.rate+required>budget)break;
                if(q.x.m+q.y.m+a.m<=full)Product(q.x,a,q.y,true);
            }
        } else {
            // For small pivots l-r<a and r-l<=a.
            for(int l=0;l<=s;l++)foreach(W u in words[l]) {
                if(u.rate+a.rate+required>budget)continue;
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
        if(2*rho<=s)throw new Exception("two small gaps may fit");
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
        for(int l=0;l<=s;l++)foreach(W x in words[l])for(int r=0;l+r<s;r++)
            foreach(W y in words[r]) {
                if(pairs.Count>2000000)throw new Exception("side limit");
                pairs.Add(new Pair(x,y));
            }
        pairs.Sort((x,y)=>x.rate.CompareTo(y.rate));
        Comparison<W> byPrice=(x,y)=>x.rate.CompareTo(y.rate);
        gaps.Sort(byPrice);
        foreach(List<W> w in words)w.Sort(byPrice);
        foreach(List<W> w in rays)w.Sort(byPrice);
        Console.WriteLine("small resonances {0} side pairs {1}",gaps.Count,pairs.Count);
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
        if(j+1>zeros[a,g,m]&&Allowed(x.text+tail.text,m,g,true)>=0)
            zeros[a,g,m]=j+1;
        BigInteger f=tail.a*x.a+tail.b*x.b,d=t*(tail.d*x.a+tail.f*x.b);
        if(f%p!=0||d%p==0)throw new Exception("wrong input");
        f/=p;
        int res=ray(-d,f); // infinity means no gain is possible
        int hi=Math.Min(s,Math.Min(cap-c+1,top-m)),lo=large?Math.Max(1,s-m+1):1;
        for(int r=lo;r<=hi;r++) {
            if(r%p==0)continue;
            bool gain=r%p==res;
            if(!gain&&r-1+c+rho>cap)continue;
            int h=g+(gain?1:0);
            string w=x.text+tail.text+(char)r;
            int net=Allowed(w,m+r,h,true);
            if(net<0||!gain&&net+rho+required>cap)continue;
            if(gain)stops[a,h,m+r]=Math.Max(stops[a,h,m+r],j+2);
            BigInteger X=r*f+d,Y=n*f;
            if(gain){X/=p;Y/=p;}
            Path(new G{w=new W(w,m+r,net,X,Y,0,0),sign=a,gain=h,idx=ray(X,Y)},large);
        }
    }
    void Path(G x,bool large) {
        prefixes++;
        if(!large) {
            if(++stored>1500000)throw new Exception("path storage");
            shortPaths.Add(x);
            from[x.idx].Add(x);
        }
        foreach(W t0 in rays[x.idx]) {
            if(t0.rate+x.w.rate+required>budget)break;
            Jump(x,t0,large);
        }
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
        for(int i=0;i<2;i++) {
            stops[i,0,0]=1;
            int y=i==0?1:-1;
            Path(new G{w=new W("",0,0,1,y,0,0),idx=ray(1,y),sign=i,gain=0},false);
        }
        foreach(List<G> list in from)list.Sort((x,y)=>x.w.rate.CompareTo(y.w.rate));
        Report("small");
        foreach(G head in shortPaths)foreach(W word in rays[head.idx]) {
            if(word.rate+head.w.rate+required>budget)break;
            Jump(head,word,true);
        }
        Report("short prefixes");
        foreach(List<W> list in atoms)foreach(W a in list)Expand(a);
        Report("small pivots");
        foreach(W gap in gaps)Surround(gap,true);
        Report("complete");
        Conclude();
    }
}
