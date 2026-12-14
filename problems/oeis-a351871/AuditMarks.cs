// Independent verification via even-even marks. The only initially trusted
// states are checked periodic representatives on each of the five cycles.
using System;
using System.Diagnostics;
public static class AuditMarks {
    const int H=120000, S=H/2;
    static byte[] table=new byte[(long)S*S/8];
    static uint pos(int x,int y){return (uint)((y>>1)-1)*S+(uint)((x>>1)-1);}
    static bool known(uint p){return (table[p>>3]&(1<<((int)p&7)))!=0;}
    static void mark(uint p){table[p>>3]|=(byte)(1<<((int)p&7));}
    static void advance(ref int x,ref int y){
        int a=x,b=y;
        while(b!=0){int u=a%b;a=b;b=u;}
        int z=a+(x+y)/a;
        x=y;y=z;
    }
    static void seed(int x,int y,int p){
        int a=x,b=y;
        uint m=uint.MaxValue;
        for(int i=0;i<p;i++){
            if(x>H||y>H|| (i>0 && x==a && y==b))throw new Exception("seed");
            if(((x|y)&1)==0)m=pos(x,y);
            advance(ref x,ref y);
        }
        if(x!=a||y!=b||m==uint.MaxValue||known(m))throw new Exception("cycle");
        mark(m);
    }
    public static void Run(){
        var timer=Stopwatch.StartNew();
        seed(27,32,3);seed(27,60,3);seed(50,57,9);seed(268,924,12);seed(613,2954,29);
        long count=0,edges=0;
        int longest=0;
        var trail=new uint[1000000];
        for(int y0=2;y0<=H;y0+=2){
            for(int x0=2;x0<=H;x0+=2){
                uint m=pos(x0,y0);
                if(known(m))continue;
                int x=x0,y=y0,n=0;
                while(true){
                    trail[n++]=m;
                    do{
                        advance(ref x,ref y);edges++;
                    }while(y<=H&&((x|y)&1)!=0);
                    if(y>H)break;
                    m=pos(x,y);
                    if(known(m))break;
                }
                if(n>longest)longest=n;
                count+=n;
                while(n>0)mark(trail[--n]);
            }
            if(y0%5000==0){
                Console.WriteLine("through {0} {1} {2} {3} {4}",y0,count,edges,longest,timer.Elapsed.TotalSeconds);
                if(timer.Elapsed.TotalSeconds>675 && y0<H)return;
            }
        }
        if(count+5!=(long)S*S)throw new Exception("coverage");
        Console.WriteLine("complete {0} {1} {2} {3}",H,count+5,edges,longest);
    }
}
