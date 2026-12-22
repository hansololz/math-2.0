public partial class TFGraphTrial {
 static string certPath(){
   return Path.Combine(Environment.GetEnvironmentVariable("E23_Out"),String.Format("trial-{0}-{1}-{2}-{3}-{4}.txt",r,m,N,D,mode));
 }
 class IntBlock {
   int k,f,t,L;
   Dictionary<int,int> lab=new Dictionary<int,int>();
   BigInteger[,] B;
   BigInteger[] coeff;
   Dictionary<int,BigInteger> cache=new Dictionary<int,BigInteger>();
   List<Tuple<BigInteger,string[]>> local=new List<Tuple<BigInteger,string[]>>();
   List<int> classes=new List<int>();
   public IntBlock(int size,int root){
     k=size;f=root;L=N-k;
     for(int z=0;z<(1<<k);z++)if(independent(f,z,k))classes.Add(z);
   }
   static void require(bool yes){if(!yes)throw new Exception("invalid certificate");}
   public void add(string[] args){
     if(args[0]=="flags"){
        t=int.Parse(args[3]);require(t>0 && k+2*t<=r && t<=3 && B==null);
        foreach(string token in args[4].Split(',')){
           var a=token.Split(':');lab.Add(int.Parse(a[0]),int.Parse(a[1]));
        }
        foreach(var e in lab){
           require((e.Key&lowmask(k))==f);
           for(int j=k;j<k+t-1;j++)require(lab[swap(e.Key,j,k+t)]==e.Value);
        }
        int n=lab.Values.Max()+1;B=new BigInteger[n,n];coeff=new BigInteger[t+1];
        for(int i=0;i<=t;i++)coeff[i]=bin(t,i)*bin(L-t,t-i);
        return;
     }
     BigInteger w=BigInteger.Parse(args[0]);require(w>0);
     if(k==r-1)require(args[1]=="common"||args[1]=="deg");
     if(args[1]=="square"){
        require(t==int.Parse(args[4]) && B!=null);
        var y=args[5].Split(',').Select(int.Parse).ToArray();require(y.Length==B.GetLength(0));
        for(int i=0;i<y.Length;i++)if(y[i]!=0){
           var q=w*y[i];for(int j=0;j<=i;j++)if(y[j]!=0)B[i,j]+=q*y[j];
        }
     }else local.Add(Tuple.Create(w,args));
   }
   static int bin(int n,int t){
      int v=1;for(int i=1;i<=t;i++)v=checked(v*(n-i+1))/i;return v;
   }
   long term(string[] args,int g){
      int a=0,b=0;
      for(int i=0;i<k;i++){
         if(edge(g,i,k))a+=1<<i;
         if(edge(g,i,k+1))b+=1<<i;
      }
      int q=bin(L,2);bool e=edge(g,k,k+1);
      switch(args[1]){
        case "edges":case "negEdges":
            require(m>=0);
            return (args[1]=="edges"?1:-1)*(pop(f)+L*pop(a)+(e?q:0)-m);
        case "deg":{
            require((mode&130)==130 && N==25);
            int i=int.Parse(args[4]),d=int.Parse(args[5]);
            require(i>=0&&i<k&&(d==11||d==-3));
            int ct=(edge(g,i,k)?L:0);
            for(int j=0;j<k;j++)if(edge(g,i,j))ct++;
            return d-Math.Sign(d)*ct;
        }
        case "common":{
            require((mode&2)!=0);
            int mask=int.Parse(args[4]);require(pop(mask)==2 && mask<1<<k && independent(f,mask,k));
            for(int i=0;i<k;i++){
              int n=0;for(int j=0;j<k;j++)if(edge(f,i,j))n+=1<<j;
              require((mask&n)!=mask);
            }
            return (mask&a)==mask?L-1:-1;
        }
        case "integer":{
            var arr=args[5].Split(',').Select(int.Parse).ToArray();long j=int.Parse(args[4]);
            long x=arr[classes.IndexOf(a)],y=arr[classes.IndexOf(b)];
            return checked(j*(j+1)+L*x*(x-2*j-1+(L-1)*y));
        }
        case "cut":case "gain":case "free":{
            string c=args[4];bool free=args[1]=="free";
            require(c.Length==k+classes.Count);
            for(int j=0;j<c.Length;j++)require(c[j]=='0'||c[j]=='1'||(j>=k && free && c[j]=='2'));
            long scale=free?100000000L:1L,rho=free?int.Parse(args[5]):0;
            char u=c[k+classes.IndexOf(a)],v=c[k+classes.IndexOf(b)];
            long score=-D*scale;
            checked {
              for(int i=0;i<k;i++){
                for(int j=0;j<i;j++)if(edge(f,i,j)&&c[i]==c[j])score+=scale;
                if(edge(g,i,k))score+=L*(c[i]==u?scale:(u=='2'?scale/2:0));
              }
              if(e){
                 if(u=='2' && v=='2')score+=q*(scale-80000*rho);
                 else if(u=='2' || v=='2')score+=q*(scale/2);
                 else if(u==v)score+=q*scale;
              }
              if(u=='2')score+=4*rho*rho*L*(v=='2'?L:1);
            }
            if(args[1]=="gain"){
               require((mode&128)!=0 && k>=3 && k<=5 && k+3<=r);
               int[] sel=args[5].Split(',').Select(int.Parse).ToArray();
               require(sel.Aggregate((x,y)=>x&y)!=0);
               score*=5040;
               if(sel.Contains(a)){
                  int fixedU=0;
                  for(int j=0;j<k;j++)if(edge(g,j,k))fixedU+=(c[j]==u?1:-1);
                  int diff=11-pop(a)-fixedU;
                  int z=e?(v==u?1:-1):0;
                  int a2=links(g,k+2)&((1<<k)-1);
                  int w=edge(g,k,k+2)?(c[k+classes.IndexOf(a2)]==u?1:-1):0;
                  long num=fixedU*(fixedU+diff)+(L-1)*z*(2*fixedU+diff+z+(L-2)*w);
                  score-=num*L*(5040/(22-2*pop(a)));
               }
            }
            return score;
        }
        default:throw new Exception("unrecognized row "+args[1]);
      }
   }
   public BigInteger score(int g){
      BigInteger sum=0;
      if(local.Count!=0){
        int key=g&lowmask(Math.Min(r,k+3));
        if(!cache.TryGetValue(key,out sum)){
          foreach(var p in local)sum+=p.Item1*term(p.Item2,key);
          cache.Add(key,sum);
        }
      }
      if(B==null)return sum;
      int left=lab[g&lowmask(k+t)];
      for(int h=0;h<=t;h++){
        // The first h vertices of the first t-set are reused. Take t-h
        // fresh vertices, reconstruct all edges of the second flag.
        int v=g&lowmask(k+h);
        for(int i=k+h;i<k+t;i++)for(int j=0;j<i;j++)
          if(edge(g,i+t-h,j<k+h?j:j+t-h))v|=bit(i,j);
        int right=lab[v];sum+=coeff[h]*B[Math.Max(left,right),Math.Min(left,right)];
      }
      return sum;
   }
 }
 static void exact(){
   var lines=File.ReadAllLines(certPath());
   if(lines[0]!=String.Format("{0} {1} {2} {3} {4}",N,D,m,r,mode))throw new Exception("wrong case");
   var tabs=new Dictionary<int,IntBlock>[r];
   for(int j=0;j<r;j++)tabs[j]=new Dictionary<int,IntBlock>();
   foreach(string s in lines.Skip(1)){
     var a=s.Split(' ');int j=a[0]=="flags"?1:2;
     int k=int.Parse(a[j]),f=int.Parse(a[j+1]);
     if(!tabs[k].ContainsKey(f))tabs[k].Add(f,new IntBlock(k,f));
     tabs[k][f].add(a);
   }
   Deck d=new Deck(0,null);
   for(int i=1;i<=r;i++)d=new Deck(i,d);
   var score=new BigInteger[d.reps.Count];
   foreach(var item in d.id){
      int g=item.Key;
      BigInteger z=0;
      for(int k=0;k<r;k++){
         IntBlock tab;
         if(tabs[k].TryGetValue(g&lowmask(k),out tab))z+=tab.score(g);
      }
      score[item.Value]+=z;
   }
   int index=Array.IndexOf(score,score.Max());
   Console.WriteLine("integer replay graphs {0} classes {1} negative {2} max {3} at {4} sec {5:F3}",d.id.Count,d.reps.Count,score.Count(z=>z<0),score[index],d.reps[index],clock.Elapsed.TotalSeconds);
   if(score[index]>=0)throw new Exception("nonnegative type score");
 }

}
