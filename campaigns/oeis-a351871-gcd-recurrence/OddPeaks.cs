using System;
using System.Threading.Tasks;
using System.Diagnostics;
public static class OddPeaks {
    static uint Gcd(uint a,uint b){
        while (b!=0){uint r=a%b; a=b; b=r;}
        return a;
    }
    public static void Check(uint lo,uint H,int workers) {
        if(H>10000000||H<=lo)throw new ArgumentException();
        var timer=Stopwatch.StartNew();
        object gate=new object();
        long raw=0, pairs=0, edges=0;
        uint longest=0, witness=0, peak=0;
        var opts=new ParallelOptions {MaxDegreeOfParallelism=workers};
        Parallel.For(0,workers*16,opts,index=>{
            long r=0,p=0,e=0;
            uint jmax=0,a0=0,b0=0;
            uint stride=2*(uint)(16*workers);
            for(uint g=3;g<=H/3;g+=2){
                uint last=H/g;
                uint first=Math.Max(3U,((lo/g+1)|1U));
                for(uint m=first+2*(uint)index;m<=last;m+=stride){
                    uint M=g*m;
                    r+=m/2;
                    for(uint u=1;u<m;u+=2){
                        uint z=g+m+u;
                        if(z>M)continue;
                        uint d=Gcd(M,z);
                        if(d==1||Gcd(m,u)!=1) continue;
                        ++p;
                        uint x=M,y=z,j=0;
                        while(true){
                            uint w=d+(x+y)/d;
                            ++j;
                            if(w>M)break;
                            if(j>=20000)throw new Exception("unresolved "+(u*g)+" "+M);
                            x=y;y=w;d=Gcd(x,y);
                        }
                        e+=j;
                        if(j>jmax){jmax=j;a0=g*u;b0=M;}
                    }
                }
            }
            lock(gate){
                raw+=r;pairs+=p;edges+=e;
                if(jmax>longest){longest=jmax;witness=a0;peak=b0;}
            }
        });
        Console.WriteLine("checked {0} {1} {2} {3} {4} {5} {6} {7} {8}",lo,H,raw,pairs,edges,longest,witness,peak,timer.Elapsed.TotalSeconds);
    }
}
