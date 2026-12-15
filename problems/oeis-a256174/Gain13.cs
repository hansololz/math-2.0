// Primitive-pair tests for B=272 and the grouped extension at 285.
// Project a primitive vector modulo powers of p. Refill its precision
// from the original word, never by assuming the unknown digits are zero.
using System;
using System.Numerics;
using System.Diagnostics;
public sealed class Gain13 {
    long N=74256,T=5712,Q=23298085122481L; // 13^12 for B=272
    int S=243,E=2125530,p=13,pp=169,D,sign=1,areaLimit=26,heightLimit=102,runLimit=168;
    readonly int[] inv=new int[362],word=new int[573];
    readonly Stopwatch clock=Stopwatch.StartNew();
    bool wide=Environment.GetEnvironmentVariable("BF_LIMBS")=="2";
    long visits,refills;
    int depth,k,seconds;
    void Refill(int j,int d,out long x,out long y,out long X,out long Y) {
        BigInteger a=1,b=sign;
        for(int i=0;i<j;i++){
            BigInteger c=a*word[i]+N*b;
            b=N*a;a=c;
        }
        BigInteger scale=BigInteger.Pow(p,2*j-(D-d));
        if(a%scale!=0||b%scale!=0)throw new Exception("inexact refill");
        a/=scale;b/=scale;
        BigInteger ring=(BigInteger)Q*Q;
        if(a<0)a=a%ring+ring;
        if(b<0)b=b%ring+ring;
        x=(long)(a%Q);y=(long)(b%Q);
        X=(long)(a/Q%Q);Y=(long)(b/Q%Q);
        if(x%p==0&&y%p==0)throw new Exception("nonprimitive");
        refills++;
    }
    // j runs consumed, next parity used a, other parity used b.
    // z and q use next parity positive, q = twice the area.
    void Visit(int j,int a,int b,int e,int q,int d,long x,long y,long mod,long X,long Y,bool two) {
        if((++visits&1048575)==0&&clock.Elapsed.TotalSeconds>seconds)
            throw new TimeoutException("incomplete at k="+k);
        if(j>depth)depth=j;
        if(j>=k-2)throw new Exception("long prefix at k="+k+" needs more work");
        if(mod<p*pp){
            if(two)two=false;
            else{Refill(j,d,out x,out y,out X,out Y);two=wide;}
            mod=Q;
        }
        int z=a-b,high=Math.Min(runLimit,Math.Min(heightLimit-z,S-a-(k-j-1)/2));
        int start=1,step=1;
        bool unit=x%p!=0;
        if(unit){
            // A drop uses two, leaving unit top and nonunit bottom.
            // From that state another unit must be spent, two if all digits are below p^2.
            if(d==0)return;
            if(d<=2||(d==3&&runLimit<pp)){start=p;step=p;}
            if(d==1){
                int h=(int)((p-(T*y%p)*inv[x%pp]%p)%p);
                if(h==0)h=p;
                start=p*h;step=pp;
            }
        } else if(d<=1){
            // Spending one would leave unit top. Thus gain now, and
            // for d=0 the following gain must also be possible.
            if(x%pp==0)return;
            step=d==0?pp:p;
            start=(int)((step-(T*y%step)*inv[(x/p)%pp]%step)%step);
            if(start==0)throw new Exception("zero residue");
        }
        for(int r=start;r<=high;r+=step){
            int w=z+r,v=Math.Abs(w);
            int ee=e+w*w*w-z*z*z;
            int h=E-ee-v*v*v;
            if(h<0)break;
            int qq=q+w*w-z*z;
            int rem=2*S-a-b-r-v;
            int gap=Math.Abs(qq+w*v)-areaLimit;
            if(gap>0&&3L*gap*gap>4L*rem*h)continue;
            long xx=r*x+N*y,yy=N*x;
            int g=0;
            if(xx%p==0)g=(!unit&&xx%pp==0)?2:1;
            int next=d-2+g;
            if(next<0)continue;
            int div=g==2?pp:(g==1?p:1);
            long mm=mod/div;
            word[j]=r;
            if(two){
                // Low words use base Q, high words have modulus mod.
                long f=r*X+N*Y+xx/Q,h2=N*X+yy/Q;
                long q0=Q/div;
                long u=xx%Q/div+(f%div)*q0;
                long lowY=yy%Q/div+(h2%div)*q0;
                Visit(j+1,b,a+r,ee,-qq,next,u,lowY,mm,f%mod/div,h2%mod/div,true);
            } else Visit(j+1,b,a+r,ee,-qq,next,(xx%mod)/div,(yy%mod)/div,mm,0,0,false);
        }
    }
    public void Run(int lo,int hi,int sec){
        if(lo<51||hi>60||lo>hi||BigInteger.Pow(13,12)!=Q)throw new Exception("parameters");
        seconds=sec;
        for(int i=1;i<169;i++)if(i%13!=0)
            for(int j=1;j<169;j++)if((i*j)%169==1)inv[i]=j;
        for(k=lo;k<=hi;k++){
            depth=0;visits=0;refills=0;
            double t=clock.Elapsed.TotalSeconds;
            D=k-50;
            Visit(0,0,0,0,0,k-50,1,1,Q,0,0,wide);
            Console.WriteLine("k={0} visited={1} deepest={2} refills={3} seconds={4:F3}",
                k,visits,depth,refills,clock.Elapsed.TotalSeconds-t);
        }
        Console.WriteLine("Gain13 complete {0}..{1}",lo,hi);
    }
    public void Run285(string table,int sec){
        seconds=sec;N=285*286;wide=true;
        foreach(string entry in table.Split(';')){
            string[] s=entry.Split(',');
            p=int.Parse(s[0]);pp=p*p;T=N/p;
            sign=int.Parse(s[1]);D=int.Parse(s[2]);S=int.Parse(s[3]);
            k=int.Parse(s[4]);E=int.Parse(s[5]);areaLimit=S;
            if((p!=11&&p!=13&&p!=19)||N%p!=0||Math.Abs(sign)!=1||k<4||k>572||
                S<=0||S>=285||D<1||D>15||E<=0||E>2*S*S*S)throw new Exception("row");
            Q=(long)BigInteger.Pow(p,10);
            heightLimit=0;runLimit=0;
            for(int r=1;r<=S;r++){
                if(2*r*r*r<=E)heightLimit=r;
                if(r*r*r<=2*E)runLimit=r;
            }
            for(int i=1;i<pp;i++)if(i%p!=0)
                for(int j=1;j<pp;j++)if((i*j)%pp==1)inv[i]=j;
            depth=0;visits=0;refills=0;
            double t=clock.Elapsed.TotalSeconds;
            Visit(0,0,0,0,0,D,1,sign==1?1:Q-1,Q,0,sign==1?0:Q-1,true);
            Console.WriteLine("group {0} visited={1} deepest={2} refills={3} seconds={4:F3}",
                entry,visits,depth,refills,clock.Elapsed.TotalSeconds-t);
        }
        Console.WriteLine("285 groups complete");
    }
}
