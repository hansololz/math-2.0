using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Numerics;
using System.Globalization;
using System.Linq;

public partial class TFGraphTrial {
 static int N, D, M, r, m, mode;
 static Stopwatch clock=Stopwatch.StartNew();
 static int bit(int i,int j){if(i>j){int h=j;j=i;i=h;}return i==j?0:1<<((j*(j-1))/2+i);}
 static bool edge(int a,int i,int j){return (a&bit(i,j))!=0;}
 static int pop(int n){int t=0;while(n!=0){t++;n&=n-1;}return t;}
 static int tri(int n){return n*(n-1)/2;}
 static int lowmask(int k){return (1<<tri(k))-1;}
 static int links(int g,int i){return (g>>tri(i))&((1<<i)-1);}
 static bool independent(int g,int mask,int k){
   for(int j=1;j<k;j++) if(((mask>>j)&1)!=0 && (links(g,j)&mask)!=0)return false;
   return true;
 }
 static int swap(int g,int i,int n) {
   int y=g;
   for(int j=0;j<n;j++)if(j!=i && j!=i+1){
     int a=bit(i,j),b=bit(i+1,j);
     if(((g&a)==0)!=((g&b)==0))y^=a|b;
   }
   return y;
 }
 // Extend representatives by an independent neighborhood, then close under
 // all adjacent transpositions to assign a common id to each isomorphism class.
 public class Deck {
   public List<int> reps=new List<int>(),weights=new List<int>();
   public Dictionary<int,int> id=new Dictionary<int,int>();
   public Deck(int n,Deck prev) {
     if(n==0){id.Add(0,0);reps.Add(0);weights.Add(1);return;}
     var pending=new List<int>();
     foreach(int small in prev.reps)
     for(int x=0;x<1<<(n-1);x++){
       if(!independent(small,x,n-1))continue;
       int g=small+(x<<tri(n-1));
       if(id.ContainsKey(g))continue;
       int ix=reps.Count;
       id.Add(g,ix);reps.Add(g);pending.Clear();pending.Add(g);
       for(int s=0;s<pending.Count;s++)for(int i=0;i<n-1;i++){
          int u=swap(pending[s],i,n); if(!id.ContainsKey(u)){id.Add(u,ix);pending.Add(u);}
       }
       weights.Add(pending.Count);
     }
     Console.WriteLine("order {0} classes {1} labeled {2} {3:F2}s",n,reps.Count,id.Count,clock.Elapsed.TotalSeconds);
   }
 }
 static Deck[] decks;
 class Col{
    public double[] value;
    public string tag;
    public double norm=1;
    public Col(double[] a,string name){value=a;tag=name;}
 }
 // Zero-sum game. Every row R should have nonnegative expectation in a
 // distribution over graph types. Search for a convex combination strictly
 // negative on every type. LP is max sum p_i s.t. (2 + R)^T p <= 1.
 class Game {
    public List<Col> pool=new List<Col>();
    public List<double[]> tab=new List<double[]>(); // each column is B^-1 A
    public List<int> basic=new List<int>();
    public double[] rhs,objective;
    public int pivots=0;
    public Game(){
      rhs=new double[M];objective=new double[M];
      for(int i=0;i<M;i++){
        double[] col=new double[M];col[i]=1;
        pool.Add(new Col(col,"slack"));tab.Add((double[])col.Clone());
        basic.Add(i);rhs[i]=1;
      }
    }
    public bool add(double[] row,string label){
       if(row.Min()>=-1e-11)return false;
       double max=row.Max(x=>Math.Abs(x));
       double[] v=new double[M],c=new double[M];
       for(int i=0;i<M;i++){
          v[i]=2+row[i]/max+((mode&4)!=0 && (label.StartsWith("edges") || label.StartsWith("negEdges"))?0.00003:0);
          if((mode&32)==0)for(int j=0;j<M;j++)c[j]+=v[i]*tab[i][j];
       }
       pool.Add(new Col(v,label){norm=max});tab.Add(c);return true;
    }
    // Primal simplex with a two-pass ratio test.
    public double[] solve(){
      int last=pivots;
      while(true) {
        if(pivots>last+12000)throw new Exception("pivot limit");
        int sel=-1;double best=1e-9;
        for(int j=0;j<M;j++)objective[j]=basic[j]<M?0:1;
        for(int i=0;i<tab.Count;i++){
           double z=i>=M?1:0; double[] v=tab[i];
           for(int j=0;j<M;j++)z-=objective[j]*v[j];
           if(z>best){sel=i;best=z;}
        }
        if(sel<0)break;
        double[] u=tab[sel];double limit=double.PositiveInfinity;
        for(int j=0;j<M;j++)if(u[j]>1e-10)limit=Math.Min(limit,(rhs[j]+1e-11)/u[j]);
        int h=-1;
        for(int j=0;j<M;j++)if(u[j]>1e-10 && rhs[j]<=limit*u[j] && (h<0 || u[j]>u[h]))h=j;
        if(h<0)throw new Exception("no pivot");
        double f=1/u[h];basic[h]=sel;
        double v0=rhs[h]*f;
        for(int j=0;j<M;j++)rhs[j]-=v0*u[j];
        rhs[h]=v0;
        for(int i=0;i<tab.Count;i++)if(i!=sel){
           double[] a=tab[i]; double c=a[h]*f;
           if(c!=0){for(int j=0;j<M;j++)a[j]-=c*u[j];a[h]=c;}
        }
        Array.Clear(u,0,M);u[h]=1;
        pivots++;
      }
      double[] x=new double[M];
      for(int i=0;i<M;i++)for(int j=0;j<M;j++)x[i]+=objective[j]*tab[i][j];
      double norm=x.Sum();
      if(norm<=0)throw new Exception("empty program");
      for(int i=0;i<M;i++)x[i]/=norm;
      return x;
    }
    public double score(){
      double[] v=new double[M];double t=0;
      for(int i=0;i<M;i++)if(basic[i]>=M){
         for(int j=0;j<M;j++)v[j]+=(pool[basic[i]].value[j]-2)*rhs[i];
         t+=rhs[i];
      }
      return v.Max()/t;
    }
    public void show(){
      var top=new List<Tuple<double,string>>();
      for(int i=0;i<M;i++)if(basic[i]>=M && rhs[i]>1e-10)top.Add(Tuple.Create(rhs[i],pool[basic[i]].tag));
      Console.WriteLine("support {0}",top.Count);
      foreach(var t in top.OrderByDescending(t=>t.Item1).Take(6))Console.WriteLine(" {0:F8} {1}",t.Item1,t.Item2);
    }
 }
 static Game lp;
 static double dot(double[] a,double[] x){double y=0;for(int j=0;j<x.Length;j++)y+=a[j]*x[j];return y;}
 class Cut {
   public double best;
   public int steps;
   public bool[] coloring;
   bool[] active;
   int[] order;
   int size;
   double[][] mat;
   double[] z,o;
   void explore(int h,double cost) {
     steps++;
     if(cost>=best-1e-13 || steps>80000)return;
     if(h==size){best=cost;Array.Copy(active,coloring,size);return;}
     int i=order[h];
     for(int b=0;b<(h==0?1:2);b++){
        bool one=(o[i]<z[i])^(b==1);
        active[i]=one;
        double[] t=one?o:z;double y=cost+t[i],bound=y;
        for(int w=h+1;w<size;w++){int j=order[w];t[j]+=mat[i][j];bound+=Math.Min(o[j],z[j]);}
        if(bound<best-1e-13)explore(h+1,y);
        for(int w=h+1;w<size;w++){int j=order[w];t[j]-=mat[i][j];}
     }
   }
   public Cut(double[][] A){
     mat=A;size=A.Length;
     coloring=new bool[size];active=new bool[size];z=new double[size];o=new double[size];
     order=Enumerable.Range(0,size).OrderByDescending(v=>A[v].Sum()).ToArray();
     best=Double.MaxValue;explore(0,0);
   }
 }
 struct Pair {
   public int ix,a,b,other;
   public bool adjacent;
   public double wt;
 }
 class Root {
   public int k,f,L,Q,mask,dim;
   public int[] map;
   public List<int> cls=new List<int>();
   public List<Pair> data=new List<Pair>();
   public double[] mass=new double[M];
   public Root(int q,int h){
     k=q;f=h;L=N-k;Q=L*(L-1)/2;mask=(1<<k)-1;
     map=new int[1<<k];
     for(int a=0;a<=mask;a++)if(independent(f,a,k)){
       map[a]=cls.Count;cls.Add(a);
     }
     dim=cls.Count;
   }
   public void put(int g,int ix){
     Pair p;
     p.other=(r>=k+3 && edge(g,k,k+2))?1+(links(g,k+2)&mask):0;
     p.ix=ix;p.a=links(g,k);p.b=links(g,k+1)&mask;p.adjacent=edge(g,k,k+1);
     p.wt=1.0/decks[r].weights[ix];data.Add(p);mass[ix]+=p.wt;
   }
   public double[] vec(Func<Pair,double> fun){
     double[] row=new double[M];foreach(Pair p in data)row[p.ix]+=p.wt*fun(p);return row;
   }
   public void fixedrows(){
     if(m>=0){
       double[] eq=vec(p=>pop(f)+L*pop(p.a)+(p.adjacent?Q:0)-m);
       lp.add(eq,"edges "+k+" "+f);
       lp.add(eq.Select(v=>-v).ToArray(),"negEdges "+k+" "+f);
     }
     if((mode&2)!=0){
       // Maximal triangle-free graphs have a common neighbor for every nonedge.
       for(int i=0;i<k;i++)for(int j=0;j<i;j++)if(!edge(f,i,j)){
          int g=(1<<i)|(1<<j);bool has=false;
          for(int l=0;l<k;l++)if(edge(f,i,l)&&edge(f,j,l))has=true;
          if(!has)lp.add(vec(p=>((p.a&g)==g?L:0)-1),"common "+k+" "+f+" "+g);
       }
     }
   }
   // Outside class counts are integral. For any sum or difference Z of
   // class sizes and any integer j, (Z-j)(Z-j-1) >= 0.
   static List<Col> extra=new List<Col>();
   public void conditional(){
     var seen=new HashSet<string>();
     for(int i=0;i<k;i++){
        int d=0;for(int j=0;j<k;j++)if(edge(f,i,j))d++;
        foreach(int bound in new int[]{11,-3}){
           if(bound==-3 && d>=3)continue;
           double[] v=vec(p=>bound-Math.Sign(bound)*(d+(((p.a>>i)&1)*L)));
           addExtra(v,"deg "+k+" "+f+" "+i+" "+bound,seen);
        }
        if((mode&2)!=0)for(int j=0;j<i;j++)if(!edge(f,i,j)){
           int g=(1<<i)|(1<<j);bool has=false;
           for(int h=0;h<k;h++)if(edge(f,i,h)&&edge(f,j,h))has=true;
           if(!has)addExtra(vec(p=>((p.a&g)==g?L:0)-1),"common "+k+" "+f+" "+g,seen);
        }
     }
   }
   static void addExtra(double[] row,string label,HashSet<string> seen){
      double max=row.Max(v=>Math.Abs(v));
      if(max<1e-13||row.Min()>=0)return;
      var val=row.Select(v=>v/max).ToArray();
      if(seen.Add(String.Join(",",val.Select(v=>(int)Math.Round(1e8*v)))))
         extra.Add(new Col(row,label){norm=max});
   }
   public static void separate(double[] x){
      int n=0;
      for(int i=extra.Count-1;i>=0;i--){
         Col e=extra[i];if(dot(e.value,x)<-2e-10*e.norm){
            lp.add(e.value,e.tag);extra.RemoveAt(i);n++;
            if(n>=65)break;
         }
      }
   }
   public void integerRows(double[] x){
     double freq=dot(mass,x);if(freq<1e-12)return;
     double[] avg=new double[dim];double[][] second=new double[dim][];
     for(int a=0;a<dim;a++)second[a]=new double[dim];
     foreach(var p in data){
       int a=map[p.a],b=map[p.b];
       double z=L*p.wt*x[p.ix]/freq;
       avg[a]+=z;second[a][a]+=z;
       second[a][b]+=z*(L-1);
     }
     var worst=new List<Tuple<double,int[],int>>();
     Action<int[]> check=v=>{
       double t=0,u=0;
       for(int i=0;i<dim;i++)if(v[i]!=0){
          t+=avg[i]*v[i];for(int j=0;j<dim;j++)u+=second[i][j]*v[i]*v[j];
       }
       int h=(int)Math.Floor(t);
       double y=u-(2*h+1)*t+h*(h+1);
       if(y < -1e-6){
         worst.Add(Tuple.Create(y,(int[])v.Clone(),h));
         if(worst.Count>24)worst=worst.OrderBy(q=>q.Item1).Take(8).ToList();
       }
     };
     int[] w=new int[dim];
     if(dim<=11){
       int count=1;
       for(int i=1;i<dim;i++)count*=3;
       for(int n=1;n<count;n+=2){
          int z=n;
          for(int i=1;i<dim;i++){int b=z%3;z/=3;w[i]=b==2?-1:b;}
          check(w);
       }
     } else {
       for(int i=0;i<dim;i++){
         w[i]=1;
         for(int j=i+1;j<dim;j++){w[j]=1;check(w);w[j]=-1;check(w);w[j]=0;}
         w[i]=0;
       }
       for(int a=1;a<=mask;a++){
         for(int i=0;i<dim;i++)w[i]=(cls[i]&a)==a?1:0;
         check(w);
         for(int i=0;i<dim;i++)w[i]=(cls[i]&a)!=0?1:0;
         check(w);
       }
     }
     int nput=0;
     foreach(var t in worst.OrderBy(q=>q.Item1)){
       int[] v=t.Item2;int j=t.Item3;
       double[] row=vec(p=>{
          int a=v[map[p.a]],b=v[map[p.b]];
          return j*(j+1)+L*a*(a-2*j-1+(L-1)*b);
       });
       if(dot(row,x)<-2e-9*row.Max(y=>Math.Abs(y))){
         lp.add(row,"integer "+k+" "+f+" "+j+" "+String.Join(",",v));nput++;
         if(nput>=3)break;
       }
     }
   }
   // Free some exterior classes Z. Color the remaining classes by a table,
   // optimize a cut of G[Z], then randomly orient it against the fixed part.
   // If e=e(Z), z=|Z| then a neighborhood cut captures >=4e^2/z^2 edges,
   // hence >=8u*e-4u^2*z^2 for every u.
   public void relax(double[][] A,double[] x,double freq){
     int n=A.Length;
     double[][] B=new double[dim][];
     for(int a=0;a<dim;a++)B[a]=new double[dim];
     foreach(Pair p in data){
       double w=p.wt*x[p.ix]*L/freq;
       int u=map[p.a],v=map[p.b];
       B[u][u]+=w;B[u][v]+=w*(L-1);
     }
     int[] best=null;double loss=D-1e-7,rho=0;
     Action<bool[]> test=free=>{
       double edgeZ=0,sqZ=0,cross=0;
       var keep=new List<int>();
       for(int j=0;j<n;j++){
         if(j<k || !free[j-k]){keep.Add(j);continue;}
         for(int l=0;l<n;l++){
           if(l<k || !free[l-k])cross+=A[j][l];
           else{edgeZ+=A[j][l]*0.5;sqZ+=B[j-k][l-k];}
         }
       }
       if(sqZ<1e-10 || edgeZ<sqZ/8-1e-5)return;
       double alpha=Math.Round(10000*edgeZ/sqZ)/10000;
       double s=(1-8*alpha)*edgeZ+4*alpha*alpha*sqZ+cross*0.5;
       if(s>loss)return;
       int cnt=keep.Count;
       double[][] C=new double[cnt][];
       for(int i=0;i<cnt;i++){
         C[i]=new double[cnt];
         for(int j=0;j<cnt;j++)C[i][j]=A[keep[i]][keep[j]];
       }
       Cut cut=new Cut(C);
       if(cut.best+s<loss){
         loss=cut.best+s;rho=alpha;best=Enumerable.Repeat(2,n).ToArray();
         for(int i=0;i<cnt;i++)best[keep[i]]=cut.coloring[i]?1:0;
       }
     };
     if(dim<=8){
       for(int mask0=1;mask0<(1<<dim);mask0++){
         bool[] free=new bool[dim];for(int h=0;h<dim;h++)free[h]=(mask0&(1<<h))!=0;
         test(free);
       }
     }else{
       for(int m0=1;m0<=mask;m0++){
         bool[] free=new bool[dim];for(int h=0;h<dim;h++)free[h]=(cls[h]&m0)==0;
         test(free);
       }
     }
     if(best==null)return;
     int b0=-D;
     for(int i=0;i<k;i++)for(int j=0;j<i;j++)if(edge(f,i,j)&&best[i]==best[j])b0++;
     double[] row=vec(p=>{
        int u=best[k+map[p.a]],v=best[k+map[p.b]];
        double h=b0;
        for(int j=0;j<k;j++)if(((p.a>>j)&1)!=0)h+=L*(u==2?0.5:(u==best[j]?1:0));
        if(p.adjacent)h+=Q*(u==2 && v==2?1-8*rho:(u==2 || v==2?0.5:(u==v?1:0)));
        if(u==2)h+=4*rho*rho*L*(v==2?L:1);
        return h;
     });
     if(dot(row,x)<-2e-9*row.Max(u=>Math.Abs(u)))
       lp.add(row,"free "+k+" "+f+" "+String.Join("",best)+" "+(int)Math.Round(rho*10000));
   }
   // Flip a profitable subset of the neighbors of one distinguished root.
   // Those neighbors are independent. For u = same - opposite at an outside
   // vertex with a same and b opposite roots, u+11-2a is between 0 and
   // 22-2a-2b. Thus u_+ >= u(u+11-2a)/(22-2a-2b).
   public void gain(double[] x,bool[] c,double[] row,int[] counts){
     int[] offset=new int[dim],coef=new int[dim],baseq=new int[dim],factor=new int[dim];
     for(int i=0;i<dim;i++){
       int d=pop(cls[i]),same=counts[cls[i]]/L;
       int u=2*same-d,B=11-2*same;
       offset[i]=u;coef[i]=2*u+B;baseq[i]=u*(u+B);
       if(d>0)factor[i]=L*(5040/(22-2*d));
     }
     double[][] gains=new double[dim][];
     for(int i=0;i<dim;i++)gains[i]=new double[M];
     foreach(Pair p in data)if(p.a!=0){
       int u=map[p.a];
       int z=p.adjacent?(c[k+u]==c[k+map[p.b]]?1:-1):0;
       int w=p.other==0?0:(c[k+u]==c[k+map[p.other-1]]?1:-1);
       double val=factor[u]*(double)(baseq[u]+(L-1)*(coef[u]*z+z*z+(L-2)*z*w));
       gains[u][p.ix]+=val*p.wt;
     }
     var improvements=gains.Select(v=>dot(v,x)).ToArray();
     double required=5040*dot(row,x);
     int best=0;
     for(int i=0;i<k;i++){
       double sum=0;
       for(int h=1;h<dim;h++)if((cls[h]&(1<<i))!=0 && improvements[h]>0)sum+=improvements[h];
       if(sum>Math.Max(1e-9,required)){best=1<<i;required=sum;}
     }
     if(best==0)return;
     double[] arow=row.Select(z=>z*5040).ToArray();
     var selected=new List<int>();
     for(int h=1;h<dim;h++)if((cls[h]&best)!=0 && improvements[h]>1e-10){
       selected.Add(cls[h]);for(int j=0;j<M;j++)arow[j]-=gains[h][j];
     }
     if(dot(arow,x)<-2e-9*arow.Max(v=>Math.Abs(v)))
       lp.add(arow,"gain "+k+" "+f+" "+String.Concat(c.Select(q=>q?"1":"0"))+" "+String.Join(",",selected));
   }
   public void cuts(double[] x){
     double freq=dot(mass,x); if(freq<1e-11)return;
     int n=k+dim;
     double[][] A=new double[n][];for(int i=0;i<n;i++)A[i]=new double[n];
     for(int i=0;i<k;i++)for(int j=0;j<i;j++)if(edge(f,i,j))A[i][j]=A[j][i]=1;
     foreach(Pair p in data){
       double w=p.wt*x[p.ix]/freq;
       int u=k+map[p.a],v=k+map[p.b];
       for(int j=0;j<k;j++)if(((p.a>>j)&1)!=0){A[u][j]+=L*w;A[j][u]+=L*w;}
       if(p.adjacent){A[u][v]+=Q*w;A[v][u]+=Q*w;}
     }
     if((mode&16)!=0)relax(A,x,freq);
     var cut=new Cut(A);bool[] c=cut.coloring;
     int b0=-D;
     for(int i=0;i<k;i++)for(int j=0;j<i;j++)if(edge(f,i,j)&&c[i]==c[j])b0++;
     var b=new int[1<<k];
     foreach(int a in cls)for(int i=0;i<k;i++)if(((a>>i)&1)!=0 && c[i]==c[k+map[a]])b[a]+=L;
     double[] row=vec(p=>b0+b[p.a]+(p.adjacent && c[k+map[p.a]]==c[k+map[p.b]]?Q:0));
     if((mode&384)==384 && k+3<=r && k>=3 && k<=5 && dot(row,x)>0)gain(x,c,row,b);
     if(dot(row,x) < -1e-9*row.Max(v=>Math.Abs(v)))
       lp.add(row,"cut "+k+" "+f+" "+String.Concat(c.Select(q=>q?"1":"0")));
   }
 }
 static List<Root> roots=new List<Root>();
 static void init(){
   decks=new Deck[r+1];decks[0]=new Deck(0,null);
   for(int k=1;k<=r;k++)decks[k]=new Deck(k,decks[k-1]);
   M=decks[r].reps.Count;
   lp=new Game();
   for(int k=0;k<=r-2;k++){
     var d=new Dictionary<int,Root>();
     foreach(int f in decks[k].reps){Root u=new Root(k,f);roots.Add(u);d.Add(f,u);}
     foreach(var pair in decks[r].id){
       Root u;
       if(d.TryGetValue(pair.Key&lowmask(k),out u))u.put(pair.Key,pair.Value);
     }
   }
   foreach(var u in roots)u.fixedrows();
   if((mode&128)!=0){
      if(N!=25 || (mode&2)==0)throw new Exception("requires 25-vertex maximal graph");
      var ext=new Dictionary<int,Root>();
      foreach(int rep in decks[r-1].reps)ext.Add(rep,new Root(r-1,rep));
      foreach(var e in decks[r].id){
         Root u;if(ext.TryGetValue(e.Key&lowmask(r-1),out u))u.put(e.Key,e.Value);
      }
      foreach(var u in ext.Values)u.conditional();
   }
   double[] flat=Enumerable.Repeat(1.0/M,M).ToArray();
   foreach(var u in roots)u.cuts(flat);
 }
 static double choose(int n,int h){
    double z=1;for(int i=0;i<h;i++)z=z*(n-i)/(i+1);return z;
 }
 class Gram {
   public int k,f,t,dim;
   public Dictionary<int,int> flags=new Dictionary<int,int>();
   public Dictionary<long,double> terms=new Dictionary<long,double>();
   struct Entry{
      public int i,a,b;
      public double wt;
   }
   Entry[] A;
   int label(int ext){
     int val;
     if(flags.TryGetValue(ext,out val))return val;
     val=dim++;
     var q=new List<int>();q.Add(ext);flags.Add(ext,val);
     for(int j=0;j<q.Count;j++)for(int h=k;h<k+t-1;h++){
        int next=swap(q[j],h,k+t);
        if(!flags.ContainsKey(next)){q.Add(next);flags.Add(next,val);}
     }
     return val;
   }
   public Gram(int k0,int f0,int t0){k=k0;f=f0;t=t0;}
   public void put(int g,int ix){
     int a=label(g&lowmask(k+t));
     double scale=1.0/decks[r].weights[ix];
     for(int h=0;h<=t;h++){
        int b=a;
        if(h!=t){
          int y=g&lowmask(k+h),delta=t-h;
          for(int j=k+h;j<k+t;j++){
             int w=links(g,j+delta);
             int lo=(1<<(k+h))-1;
             y|=((w&lo)|((w>>delta)&~lo))<<tri(j);
          }
          b=label(y);
        }
        long id=((long)ix<<32)+((long)Math.Min(a,b)<<16)+Math.Max(a,b);
        double z;terms.TryGetValue(id,out z);
        terms[id]=z+scale*choose(t,h)*choose(N-k-t,t-h);
     }
   }
   public void finish(){
     A=new Entry[terms.Count];int l=0;
     foreach(var pair in terms){
       A[l].i=(int)(pair.Key>>32);
       A[l].a=(int)((pair.Key>>16)&65535);A[l].b=(int)(pair.Key&65535);
       A[l].wt=pair.Value;l++;
     }
     terms=null;
   }
   // Cyclic Jacobi sweeps find candidate integral square rows.
   public void addSquares(double[] x){
     int n=dim;
     double[][] B=new double[n][],T=new double[n][];
     for(int a=0;a<n;a++){
       B[a]=new double[n];T[a]=new double[n];T[a][a]=1;
     }
     foreach(var e in A){
       double y=e.wt*x[e.i]*0.5;
       B[e.a][e.b]+=y;B[e.b][e.a]+=y;
     }
     double norm=B.Sum(v=>v.Sum());
     if(norm<1e-12)return;
     for(int pass=0;pass<20;pass++){
       bool any=false;
       for(int a=0;a<n;a++)for(int b=0;b<a;b++){
         double d=B[a][b];
         if(Math.Abs(d)<norm*1e-12)continue;
         double tau=(B[b][b]-B[a][a])/(2*d);
         double u=(tau<0?-1:1)/(Math.Abs(tau)+Math.Sqrt(1+tau*tau));
         double c=1/Math.Sqrt(1+u*u),s=u*c;
         B[a][a]-=u*d;B[b][b]+=u*d;B[a][b]=B[b][a]=0;
         for(int l=0;l<n;l++){
           if(l!=a && l!=b){
             double z=B[a][l],w=B[b][l];
             B[l][a]=B[a][l]=c*z-s*w;
             B[l][b]=B[b][l]=s*z+c*w;
           }
           double y=T[a][l],v=T[b][l];
           T[a][l]=c*y-s*v;T[b][l]=s*y+c*v;
         }
         any=true;
       }
       if(!any)break;
     }
     int nput=0;
     for(int h=0;h<n;h++)if(B[h][h]<-norm*1e-10){
       double[] v=T[h].Select(a=>Math.Round(1000000*a)).ToArray();
       double[] row=new double[M];
       foreach(var e in A)row[e.i]+=e.wt*v[e.a]*v[e.b];
       if(dot(row,x)<-1e-9*row.Max(a=>Math.Abs(a))){
         lp.add(row,"square "+k+" "+f+" "+t+" "+String.Join(",",v.Select(q=>(int)q)));
         nput++;if(nput==8)break;
       }
     }
   }
 }
 static List<Gram> grams=new List<Gram>();
 static void buildgrams(){
    for(int k=0;k<=r-2;k++){
      int t=(r-k)/2;if(t>3)continue;
      var d=new Dictionary<int,Gram>();
      foreach(int f in decks[k].reps){Gram g=new Gram(k,f,t);grams.Add(g);d.Add(f,g);}
      foreach(var p in decks[r].id){
         Gram a;if(d.TryGetValue(p.Key&lowmask(k),out a))a.put(p.Key,p.Value);
      }
      foreach(var g in d.Values)g.finish();
    }
    Console.WriteLine("gram {0} max {1} total dimensions {2}",grams.Count,grams.Max(g=>g.dim),grams.Sum(g=>g.dim));
 }
 // Infeasible-start primal-dual predictor/corrector for the same game.
 // The smaller offset improves conditioning. Separated cases are validated
 // by recombining only nonnegative primal weights against the original rows.
 class Interior {
   const double off=0.08;
   double[][] A;
   int L;
   double[] p,s,y,c,rr,rd;
   double[,] H;
   double[][] HT;
   double[] diag;
   public double score=0;
   public int total=0;
   public Interior(){
      p=new double[0];s=new double[0];y=new double[M];
      for(int i=0;i<M;i++)y[i]=1/(off*M);
      H=new double[M,M];diag=new double[M];HT=new double[M][];
      for(int i=0;i<M;i++)HT[i]=new double[M];
   }
   void reset(){
      L=lp.pool.Count;
      A=new double[L][];c=new double[L];
      for(int i=0;i<L;i++){
         A[i]=new double[M];c[i]=i<M?0:off;
         for(int j=0;j<M;j++)A[i][j]=lp.pool[i].value[j]-(i<M?0:2-off);
      }
      int old=p.Length;
      Array.Resize(ref p,L);Array.Resize(ref s,L);
      for(int i=0;i<L;i++){
         if(i>=old){
           p[i]=(old==0?1.0:0.08)/(off*L);
           s[i]=Math.Max(0.06,dot(y,A[i])-c[i]);
         }else{
           s[i]=Math.Max(1e-5,s[i]);
           p[i]=Math.Max(1e-5,p[i]);
         }
      }
      rr=new double[M];rd=new double[L];
   }
   double residual(){
      for(int j=0;j<M;j++)rr[j]=1;
      double worst=0;
      for(int i=0;i<L;i++){
         double z=c[i]+s[i];double[] a=A[i];double b=p[i];
         for(int j=0;j<M;j++){rr[j]-=b*a[j];z-=y[j]*a[j];}
         rd[i]=z;worst=Math.Max(worst,Math.Abs(z));
      }
      return Math.Max(worst,rr.Max(v=>Math.Abs(v)));
   }
   void factor(){
      // H=A diag(p/s) A^T, diagonal equilibration then Cholesky.
      if(gpu!=null){gpu.product(A,p,s,HT);}else{
      for(int j=0;j<M;j++)Array.Clear(HT[j],0,M);
      for(int i=0;i<L;i++){
         double[] a=A[i];double ratio=p[i]/s[i];
         for(int j=0;j<M;j++){
            double v=ratio*a[j];double[] f=HT[j];
            if(v!=0)for(int k=0;k<=j;k++)f[k]+=a[k]*v;
         }
      }
      }
      for(int j=0;j<M;j++)diag[j]=1/Math.Sqrt(HT[j][j]);
      for(int j=0;j<M;j++)for(int k=0;k<=j;k++){
         double z=HT[j][k]*diag[j]*diag[k];
         for(int h=0;h<k;h++)z-=H[j,h]*H[k,h];
         H[j,k]=k==j?Math.Sqrt(Math.Max(1e-13,z+5e-14)):z/H[k,k];
      }
   }
   class Dir {
      public double[] dp,ds,dy;
      public double ap=1,ad=1;
      public Dir(int n){dp=new double[n];ds=new double[n];dy=new double[M];}
   }
   Dir direction(double mu,Dir aff){
      Dir d=new Dir(L);
      for(int j=0;j<M;j++)d.dy[j]=-rr[j];
      for(int i=0;i<L;i++){
        double v=mu-p[i]*s[i];
        if(aff!=null)v-=aff.dp[i]*aff.ds[i];
        v=(v+p[i]*rd[i])/s[i];d.dp[i]=v;
        double[] a=A[i];
        for(int j=0;j<M;j++)d.dy[j]+=v*a[j];
      }
      for(int j=0;j<M;j++){
        double z=d.dy[j]*diag[j];
        for(int k=0;k<j;k++)z-=H[j,k]*d.dy[k];
        d.dy[j]=z/H[j,j];
      }
      for(int j=M-1;j>=0;j--){
        double z=d.dy[j];
        for(int k=j+1;k<M;k++)z-=H[k,j]*d.dy[k];
        d.dy[j]=z/H[j,j];
      }
      for(int j=0;j<M;j++)d.dy[j]*=diag[j];
      for(int i=0;i<L;i++){
        double v=dot(A[i],d.dy);
        d.ds[i]=v-rd[i];d.dp[i]-=p[i]*v/s[i];
        if(d.ds[i]<0)d.ad=Math.Min(d.ad,-s[i]/d.ds[i]);
        if(d.dp[i]<0)d.ap=Math.Min(d.ap,-p[i]/d.dp[i]);
      }
      return d;
   }
   public double[] solve(){
      return attempt(false);
   }
   double[] attempt(bool cold){
      if(cold){
         p=new double[0];s=new double[0];
         for(int j=0;j<M;j++)y[j]=1/(off*M);
         Console.WriteLine("retry with cold start");
      }
      reset();double gap=0,error=0;
      for(int it=0;it<35;it++){
         gap=dot(p,s);error=residual();
         if((gap<3e-7 && error<2e-7) || (gap<2e-5 && error<1e-5 && it>=24))break;
         total++;factor();
         Dir a=direction(0,null);
         double h=0;for(int i=0;i<L;i++)h+=(p[i]+a.ap*a.dp[i])*(s[i]+a.ad*a.ds[i]);
         double sigma=Math.Min(1,Math.Pow(Math.Max(0,h/gap),3));
         Dir d=direction(gap*sigma/L,a);
         for(int i=0;i<L;i++){p[i]+=d.dp[i]*d.ap*0.99;s[i]+=d.ds[i]*d.ad*0.99;}
         for(int j=0;j<M;j++)y[j]+=d.dy[j]*d.ad*0.99;
         if(!(gap<1e10) || it>=29 && !cold)return cold?fail():attempt(true);
      }
      if(error>1e-5)Console.WriteLine("residual {0:G4} gap {1:G4}",error,gap);
      double[] z=new double[M];double sum=0;
      for(int i=M;i<L;i++){
        sum+=p[i];double[] vec=A[i];
        for(int j=0;j<M;j++)z[j]+=p[i]*(vec[j]-off);
      }
      score=z.Max()/sum;
      double den=y.Sum();return y.Select(v=>v/den).ToArray();
   }
   public void save(){
     using(var o=new StreamWriter(certPath())){
       o.WriteLine(String.Format("{0} {1} {2} {3} {4}",N,D,m,r,mode));
       foreach(var g in grams){
          o.WriteLine("flags "+g.k+" "+g.f+" "+g.t+" "+String.Join(",",g.flags.OrderBy(x=>x.Key).Select(x=>x.Key+":"+x.Value)));
       }
       for(int i=M;i<L;i++){
           var col=lp.pool[i];
           double den=col.tag.StartsWith("free ")?1e8:1;
           BigInteger z=new BigInteger(Math.Round((p[i]/col.norm)*1e40/den));
           if(z>0)o.WriteLine(z.ToString()+" "+col.tag);
       }
     }
     Console.WriteLine("wrote "+certPath());
   }
   double[] fail(){throw new Exception("diverged again");}
   public void show(){
      Console.WriteLine("support {0} objective {1:G8}",p.Skip(M).Count(v=>v>1e-6),dot(p,c));
      foreach(int i in Enumerable.Range(M,L-M).OrderByDescending(j=>p[j]).Take(5))
          Console.WriteLine("{0:G6} {1}",p[i],lp.pool[i].tag.Substring(0,Math.Min(88,lp.pool[i].tag.Length)));
   }
 }
 // CUDA is used only for approximate proposal generation.
 // Exact tests always run separately. Column-major device matrix columns
 // are the scaled LP columns. Device storage capped at 220 MiB.
 class CudaProduct {
    [System.Runtime.InteropServices.DllImport("cudart64_13.dll")] static extern int cudaMalloc(out IntPtr p,UIntPtr n);
    [System.Runtime.InteropServices.DllImport("cudart64_13.dll")] static extern int cudaFree(IntPtr p);
    [System.Runtime.InteropServices.DllImport("cudart64_13.dll",EntryPoint="cudaMemcpy")] static extern int send(IntPtr p,[System.Runtime.InteropServices.In]double[] src,UIntPtr n,int k);
    [System.Runtime.InteropServices.DllImport("cudart64_13.dll",EntryPoint="cudaMemcpy")] static extern int read([System.Runtime.InteropServices.Out]double[] dst,IntPtr p,UIntPtr n,int k);
    [System.Runtime.InteropServices.DllImport("cublas64_13.dll")] static extern int cublasCreate_v2(out IntPtr h);
    [System.Runtime.InteropServices.DllImport("cublas64_13.dll")] static extern int cublasDestroy_v2(IntPtr h);
    [System.Runtime.InteropServices.DllImport("cublas64_13.dll")] static extern int cublasDsyrk_v2(IntPtr h,int uplo,int trans,int n,int k,ref double alpha,IntPtr a,int lda,ref double beta,IntPtr c,int ldc);
    IntPtr handle,mat,ans;
    double[] A,B;
    int n;
    static void ok(int z){if(z!=0)throw new Exception("CUDA error "+z);}
    public CudaProduct(int order){
      n=order;ok(cublasCreate_v2(out handle));
      B=new double[order*order];ok(cudaMalloc(out ans,(UIntPtr)(8*B.Length)));
    }
    public void close(){
      if(mat!=IntPtr.Zero)ok(cudaFree(mat)); ok(cudaFree(ans));ok(cublasDestroy_v2(handle));
    }
    public void product(double[][] X,double[] p,double[] s,double[][] H){
       int k=X.Length;
       if(n*(long)k>24000000)throw new Exception("matrix budget");
       if(A==null || A.Length<n*k){
         if(mat!=IntPtr.Zero)ok(cudaFree(mat));
         A=new double[Math.Min(n*(k+4096),24000000)];
         ok(cudaMalloc(out mat,(UIntPtr)(8*A.Length)));
       }
       int at=0;
       for(int i=0;i<k;i++){
         double scale=Math.Sqrt(p[i]/s[i]);double[] col=X[i];
         for(int j=0;j<n;j++)A[at++]=scale*col[j];
       }
       ok(send(mat,A,(UIntPtr)(at*8),1));
       double one=1,zero=0;
       ok(cublasDsyrk_v2(handle,0,0,n,k,ref one,mat,n,ref zero,ans,n));
       ok(read(B,ans,(UIntPtr)(8*B.Length),2));
       for(int i=0;i<n;i++)for(int j=0;j<=i;j++)H[i][j]=B[i+j*n];
    }
    public void pilot(int k){
       Random rnd=new Random(358934);
       double[][] X=new double[k][],H=new double[n][];
       double[] p=new double[k],s=new double[k];
       for(int j=0;j<n;j++)H[j]=new double[n];
       for(int i=0;i<k;i++){
         int mult=1+i%3;p[i]=mult*mult;s[i]=1;
         X[i]=new double[n];for(int j=0;j<n;j++)X[i][j]=rnd.Next(-11,12);
       }
       Stopwatch t=Stopwatch.StartNew();
       product(X,p,s,H);
       double cold=t.Elapsed.TotalSeconds;t.Restart();
       for(int pass=0;pass<5;pass++)product(X,p,s,H);
       double warm=t.Elapsed.TotalSeconds/5;t.Restart();
       double[][] test=new double[n][];
       for(int j=0;j<n;j++)test[j]=new double[n];
       for(int i=0;i<k;i++){
         double[] a=X[i];
         for(int j=0;j<n;j++){
            double v=p[i]*a[j];double[] f=test[j];
            for(int h=0;h<=j;h++)f[h]+=v*a[h];
         }
       }
       double cpu=t.Elapsed.TotalSeconds;
       for(int j=0;j<n;j++)for(int h=0;h<=j;h++)
         if(test[j][h]!=H[j][h])throw new Exception("mismatch");
       Console.WriteLine("CUDA exact pilot n={0} k={1} max absolute bound {2} matches {3} cold {4:F5}s warm {5:F5}s CPU {6:F5}s",n,k,k*1089,n*(n+1)/2,cold,warm,cpu);
    }
 }
 static CudaProduct gpu=null;
 static void addCycle(int depth,int g,double wt,int[] word,int[] size,double[] target){
    if(depth==r){target[decks[r].id[g]]+=wt;return;}
    for(int t=0;t<5;t++)if(size[t]>0){
      int h=g;for(int j=0;j<depth;j++)if(Math.Abs(word[j]-t)==1||Math.Abs(word[j]-t)==4)h|=bit(j,depth);
      word[depth]=t;double ratio=(double)size[t]/(N-depth);
      size[t]--;addCycle(depth+1,h,wt*ratio,word,size,target);size[t]++;
    }
 }
 static double[] positive;
 static void cycle(){
   positive=new double[M];
   addCycle(0,0,1,new int[r],new int[]{5,5,5,5,5},positive);
   if(Math.Abs(positive.Sum()-1)>1e-9)throw new Exception("cycle sum");
   Console.WriteLine("cycle support {0}",positive.Count(v=>v>0));
 }
 static void audit(int offset){
   if(positive==null)return;
   for(int a=Math.Max(M,offset);a<lp.pool.Count;a++){
      Col col=lp.pool[a];double err=dot(positive,col.value)-2;
      if(err < -1e-9)throw new Exception("cycle violation "+err+" "+col.tag);
   }
 }
 public static void Run(int size,int edges,int rounds,int n0,int loss,int flags){
   r=size;m=edges;N=n0;D=loss;mode=flags;
   if(r<4 || r>8 || N<r || N>50)throw new Exception("bad graph order");
   if(rounds==-1){exact();return;}
   if((mode&64)!=0){
      gpu=new CudaProduct(r==8?410:r==7?107:38);
      if(rounds==0){try{gpu.pilot(3072);}finally{gpu.close();}return;}
   }
   try{
   init();if((mode&1)!=0)buildgrams();Console.WriteLine("m {0} n {1} D {2} mode {3} roots {4}",m,N,D,mode,roots.Count);
   if(m==125 && D==25 && N==25){cycle();audit(M);}
   Interior ip=(mode&32)!=0?new Interior():null;
   for(int it=0;it<rounds;it++){
      double[] x=ip==null?lp.solve():ip.solve();int start=lp.pool.Count;
      double sc=ip==null?lp.score():ip.score;
      if(it<4 || it%5==0 || sc<0)
        Console.WriteLine("{0} rows {1} piv {2} score {3:G8} support {4} time {5:F3}",it,start-M,ip==null?lp.pivots:ip.total,sc,x.Count(v=>v>1e-8),clock.Elapsed.TotalSeconds);
      if(sc< -1e-9){if(ip!=null)ip.save();break;}
      foreach(var u in roots){u.cuts(x);if((mode&8)!=0)u.integerRows(x);}
      foreach(var g in grams)g.addSquares(x);
      if((mode&128)!=0)Root.separate(x);
      audit(start);
      if(lp.pool.Count==start){Console.WriteLine("no more rows {0:G9}",sc);break;}
   }
   Console.WriteLine("rows by rule "+String.Join(" ",lp.pool.GroupBy(col=>col.tag.Split(' ')[0]).Select(g=>g.Key+"="+g.Count())));
   if(ip==null)lp.show();else ip.show();
   }finally{if(gpu!=null)gpu.close();}
 }
}
