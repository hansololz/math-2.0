// B=220, s=196. Reverse prefix projection at the 2-part of N.
// At k-1 require the unique balanced completion to pass the exact fold.
using System;
using System.Diagnostics;
using System.Numerics;
public sealed class Even220 {
    const long N=48620,T=N*N;
    const int S=196,E=899972;
    readonly int[] starts=new int[256],steps=new int[256],word=new int[51];
    readonly int[] ps={5,11,13,17},caps={16,52,60,32},exp={22,12,1,13};
    readonly Stopwatch timer=Stopwatch.StartNew();
    readonly int[,] price=new int[4,197];
    readonly int[,] pay=new int[4,51];
    struct Fee {public int open,left,hits,closed;}
    readonly Fee[,] state=new Fee[51,4];
    int k,sec,depth,next;
    long visits,refills;
    int Charges(int j,int r){
        int due=160;
        for(int i=0;i<4;i++){
            Fee a=state[j,i];
            if(price[i,r]>0){
                if(a.hits==j)a.left+=price[i,r];
                else a.open+=price[i,r];
                a.hits++;
            } else {
                if(a.open>=caps[i])a.closed=caps[i];
                a.open=0;
            }
            int credit=Math.Max(a.closed,Math.Max(pay[i,a.hits],a.left+a.open));
            due-=Math.Min(credit,caps[i]);
            state[j+1,i]=a;
        }
        return due;
    }
    int Q(int j){return Math.Max(0,4*j+2-(2*k-59));}
    void Refill(int j,out ulong x,out ulong v){
        BigInteger u=1,w=-N;
        for(int i=0;i<j;i++){
            BigInteger t=word[i]*u+w;
            w=T*u;u=t;
        }
        int s=Q(j);
        BigInteger mask=(BigInteger.One<<64)-1;
        if(((u>>s)<<s)!=u||((w>>s)<<s)!=w)throw new Exception("not exact");
        x=(ulong)((u>>s)&mask);
        v=(ulong)((w>>s)&mask);
        refills++;
    }
    bool Finish(int j,int a,int b){
        if(b!=S||a>=S)return false;
        word[j]=S-a;
        BigInteger x=1,y=1;
        for(int i=j;i>=0;i--){
            BigInteger t=word[i]*x+N*y;
            y=N*x;x=t;
        }
        if(x!=y)return false;
        Console.WriteLine("Check possible return "+string.Join(" ",word));
        return true;
    }
    bool Visit(int j,int a,int b,int e,int area,int time,int twos,ulong x,ulong v,int bits,ulong X,ulong V){
        if(++visits%1048576==0){
            if(timer.Elapsed.TotalSeconds>sec)throw new TimeoutException("incomplete k="+k);
            if(timer.Elapsed.TotalSeconds>next){
                Console.WriteLine("{0:F2}s k {1} depth {2} visits {3} first {4} refills {5}",
                    timer.Elapsed.TotalSeconds,k,depth,visits,word[0],refills);
                next+=30;
            }
        }
        if(j>depth)depth=j;
        if(j>=k-1)return Finish(j,a,b);
        if(bits<4){Refill(j,out x,out v);bits=64;}
        int delta=Q(j+1)-Q(j),mod=1<<delta;
        int u0=(int)(x&15),v0=(int)(v&15);
        int index=(u0*(16/mod))*16%256+v0*(16/mod)%16;
        int step=steps[index];
        if(step==0)return false;
        int z=a-b,high=Math.Min(S-a-(k-j-1)/2,76-z);
        int t=a+b;
        for(int r=starts[index];r<=high;r+=step){
            int nw=z+r,az=Math.Abs(nw),ee=e+nw*nw*nw-z*z*z;
            int h=E-ee-az*az*az;
            if(h<0)break;
            int c=twos+((r%2==1)?0:(r%4==0?2:1));
            int pairs=(k-j-1)/2;
            int minEven=((S-a-r-pairs)&1)+((S-b-(k-j-1-pairs))&1);
            if(c+minEven>2*k-59)continue;
            int q=area+nw*nw-z*z,R=392-t-r;
            int gap=Math.Abs(q+nw*az)-36;
            if(gap>0&&3L*gap*gap>4L*(R-az)*h)continue;
            if(R-(k-j-1)<Charges(j,r))continue;
            // A = twice the integral of z, time = 12 times integral t*z.
            int tt=time+6*t*(nw*nw-z*z)+6*z*r*r+4*r*r*r;
            int center=3*(392+t+r);
            int baseTerm=Math.Abs(center*q-tt);
            int scale=6*(48620-S)+center;
            int dist=Math.Min(Math.Abs(baseTerm-scale*28),
                     Math.Min(Math.Abs(baseTerm-scale*32),Math.Abs(baseTerm-scale*36)));
            // The opposite sign of the N term is allowed upon reversal.
            int alt=6*(48620+S)-center;
            dist=Math.Min(dist,Math.Min(Math.Abs(baseTerm-alt*28),
                     Math.Min(Math.Abs(baseTerm-alt*32),Math.Abs(baseTerm-alt*36))));
            dist=Math.Max(0,dist-12*3000);
            int amin=Math.Max(0,Math.Abs(q)-36);
            if(3L*R*R*amin*amin+(long)dist*dist>4L*R*R*R*(E-ee))continue;
            ulong xx,vv,hi1=0,hi2=0;
            unchecked{
                ulong f=(ulong)r*x+v,g=(ulong)T*x;
                xx=f>>delta;vv=g>>delta;
                if(bits>64){
                    ulong left=(ulong)r*(uint)x+(uint)v;
                    ulong carry=((ulong)r*(x>>32)+(v>>32)+(left>>32))>>32;
                    ulong carry2=((ulong)T*(x>>32)+(((ulong)T*(uint)x)>>32))>>32;
                    ulong l=(ulong)r*X+V+carry,m=(ulong)T*X+carry2;
                    if(delta!=0){xx|=l<<(64-delta);vv|=m<<(64-delta);}
                    hi1=l>>delta;hi2=m>>delta;
                }
            }
            word[j]=r;
            if(Visit(j+1,b,a+r,ee,-q,-tt,c,xx,vv,bits-delta,hi1,hi2))return true;
        }
        return false;
    }
    public void Run(int lo,int hi,int seconds,string table){
        if(lo<31||hi>50||lo>hi)throw new Exception("range");
        sec=seconds;next=30;
        string[] data=table.Split(',');
        for(int i=0;i<4;i++)for(int r=1;r<=196;r++){
            price[i,r]=int.Parse(data[i*196+r-1]);
            if((r%ps[i]==0)!=(price[i,r]>0))throw new Exception("price");
        }
        for(int x=0;x<16;x++)for(int v=0;v<16;v++){
            int j=x*16+v;
            for(int r=1;r<=16;r++)if((r*x+v)%16==0){
                starts[j]=r;
                int s=1;while(s*x%16!=0)s++;
                steps[j]=s;break;
            }
        }
        for(k=lo;k<=hi;k++){
            for(int i=0;i<4;i++)for(int j=0;j<=k;j++)
                pay[i,j]=(caps[i]*j+k-exp[i]-1)/(k-exp[i]);
            visits=0;refills=0;depth=0;
            double t=timer.Elapsed.TotalSeconds;
            bool pending=Visit(0,0,0,0,0,0,0,1,unchecked((ulong)(-N)),128,0,ulong.MaxValue);
            Console.WriteLine("k {0} depth {1} visits {2} refills {3} pending {4} seconds {5:F3}",
                k,depth,visits,refills,pending,timer.Elapsed.TotalSeconds-t);
        }
        Console.WriteLine("Even220 complete {0}..{1}",lo,hi);
    }
}
