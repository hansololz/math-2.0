[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity=15
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition @'
using System;
using System.Diagnostics;
public static class DisjointTrial {
    public static void Run(int nMax){
        var timer = Stopwatch.StartNew();
        int cap=1<<28;
        int[] f=new int[cap]; // 1 GiB. 0 unseen, -1 current, otherwise successor
        int[] published={0,1,2,4,4,6,7,8,9,10,11,12,14,14,16,18,18,18,20};
        int x=0, prev=0, s=0;
        f[0]=-1;
        for(int n=1; n<=nMax;n++){
            int block=1<<n;
            for(;;){
                int v=0;
                for(int t=x;t!=0;t&=t-1){
                    int z=f[x^(t&-t)];
                    if(z<=0)throw new Exception("missing submask");
                    if(z>v)v=z;
                }
                do{
                    v=((v|x)+1)&~x;
                    if(v>=cap)throw new Exception("increase cap");
                }while(f[v]!=0);
                if(s<4096){
                    int control=1;
                    while(f[control]!=0 || (control&x)!=0)control++;
                    if(control!=v)throw new Exception("greedy");
                }
                f[x]=v; f[v]=-1;
                bool stop=x==block-1;
                if(stop){
                    int m=prev/block, r=v/block;
                    if(n<published.Length && Math.Max(m,r)!=published[n])throw new Exception("published");
                    int[] counts=new int[r+1];
                    int errors=0;
                    for(int i=0;i<block;i++){
                        if(f[i]<=0)throw new Exception("incomplete block");
                        counts[f[i]/block]++;
                        if(i<block/2 && f[i]/(block/2) > f[i+block/2]/block)errors++;
                    }
                    for(int j=r;j>0;j--)counts[j-1]+=counts[j];
                    string miss="";
                    for(int q=1;q<=n;q+=2){
                        if(q>r || counts[q]<(block>>q))miss+=" "+q;
                    }
                    Console.WriteLine("n={0} index={1} m={2} r={3} liftMiss={4} oddMiss={5} time={6:F2}",n,s,m,r,errors,miss,timer.Elapsed.TotalSeconds);
                    if(n>=17)Console.WriteLine(String.Join(",",counts));
                }
                prev=x;x=v;s++;
                if(stop)break;
                if((s&65535)==0 && timer.Elapsed.TotalSeconds>240)throw new Exception("time cap");
            }
        }
    }
}
'@
[DisjointTrial]::Run(22)
