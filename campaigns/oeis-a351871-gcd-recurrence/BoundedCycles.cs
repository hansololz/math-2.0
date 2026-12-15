using System;
using System.Collections.Generic;
using System.Diagnostics;
public static class BoundedCycles{
    static uint gcd(uint x,uint y){
        while(y>0){uint r=x%y;x=y;y=r;}return x;
    }
    static uint z(uint x,uint y){uint d=gcd(x,y);return d+(x+y)/d;}
    static void report(uint x,uint y){
        uint a=x,b=y,m=x,n=y,H=x;
        long len=0;
        do{
            uint t=z(a,b);a=b;b=t;len++;
            if(a<m || (a==m&&b<n)){m=a;n=b;}
            if(a>H)H=a;
        }while(a!=x||b!=y);
        Console.WriteLine("cycle {0} {1} {2} {3}",len,m,n,H);
    }
    public static void Run(uint H){
        if(H>120000)throw new ArgumentException();
        var timer=Stopwatch.StartNew();
        byte[][] state=new byte[H+1][];
        for(uint i=1;i<=H;i++)state[i]=new byte[(i+3)/4];
        var path=new List<ulong>();
        long visits=0,trans=0;
        for(uint i=2;i<=H;i++){
            uint jump=(i&1)+1;
            for(uint k=jump;k<i;k+=jump){
                if((state[i][k>>2]&(3<<((int)(k&3)*2)))!=0)continue;
                uint x=k,y=i;
                while(x<=H && y<=H){
                    if(x<y){
                        int shift=(int)(x&3)*2;
                        byte[] row=state[y];
                        int mark=(row[x>>2]>>shift)&3;
                        if(mark!=0){
                            if(mark==1)report(x,y);
                            break;
                        }
                        row[x>>2]|=(byte)(1<<shift);
                        path.Add(((ulong)y<<32)|x);
                        visits++;
                    }
                    uint w=z(x,y);x=y;y=w;
                    trans++;
                }
                foreach(ulong key in path){
                    uint a=(uint)key,b=(uint)(key>>32);
                    state[b][a>>2]|=(byte)(2<<((int)(a&3)*2));
                }
                path.Clear();
            }
            if(i%5000==0)Console.WriteLine("through {0} {1} {2} {3}",i,visits,trans,timer.Elapsed.TotalSeconds);
        }
        long expected=0;
        for(uint i=2;i<=H;i++)expected+=(i-1)/((i&1)+1);
        if(visits!=expected)throw new Exception("miss");
        Console.WriteLine("done {0} {1} {2} {3}",H,visits,trans,timer.Elapsed.TotalSeconds);
    }
}
