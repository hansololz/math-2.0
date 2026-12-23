# Sequential independent verifier and first/last row comparison for excursions.
param([ValidateRange(4,30)][int]$MaxN=20,[ValidateRange(10,19500)][int]$Seconds=900,[switch]$Means)
$ErrorActionPreference='Stop'
$proc=[Diagnostics.Process]::GetCurrentProcess()
$proc.ProcessorAffinity=($proc.ProcessorAffinity.ToInt64() -band 14)
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
public class Bracket {
    const int K=26;
    const ulong blockMask=(1ul<<(K-6))-1;
    // At most 4 GiB plus one page, sufficient through the predecessor at n=30.
    ulong[][] page=new ulong[513][];
    ulong[] compat=new ulong[64];
    int[] pop=new int[65536];
    int[] enter=new int[31];
    long[] start=new long[31];
    ulong[] from=new ulong[31];
    long[] count=new long[31*4096], losses=new long[31];
    long[] flow=new long[31];
    ulong x=0,prev=0,mex=0;
    public int n=1,pages=0;
    int record=0;
    public long index=0;
    public bool means=false;
    long[] labels=new long[32],degrees=new long[32];
    public DateTime stop;
    public Bracket(){
        for(int i=0;i<64;i++)for(int j=0;j<64;j++)
            if((i&j)==0)compat[i]|=1ul<<j;
        for(int j=1;j<pop.Length;j++)pop[j]=pop[j>>1]+(j&1);
    }
    static int high(ulong v){
        // Arguments are positive integers below 2^38 or a single set bit.
        if(v==(1ul<<63))return 63;
        return (int)(BitConverter.DoubleToInt64Bits((double)(long)v)>>52)-1023;
    }
    ulong word(ulong z){
        ulong i=z>>K;
        if(i>=513 || page[i]==null)return 0;
        return page[i][(z>>6)&blockMask];
    }
    bool seen(ulong z){return (word(z)&(1ul<<(int)(z&63)))!=0;}
    ulong next(){
        // The least compatible integer >=mex, and an unused compatible
        // integer made by adding the first bit missing from both last terms.
        ulong a=((mex-1|x)+1)&~x;
        if(!seen(a))return a;
        ulong holes=~(x|prev), b=prev+(holes&(~holes+1));
        if(a>=b || (b&x)!=0 || seen(b))throw new Exception("upper endpoint");
        // a and b both avoid x. Bisect at their highest differing bit.
        while((a^b)>=64){
            ulong bit=1ul<<high(a^b);
            ulong u=(a|(bit-1))&~x;
            if(seen(u))a=((u|x)+1)&~x;
            else b=u;
        }
        ulong left=(~word(a))&compat[x&63];
        if(left==0)throw new Exception("empty block");
        ulong y=(a&~63ul)+(ulong)high(left&(~left+1));
        if(y<a || y>b)throw new Exception("bracket " + index + " " + a + " " + b + " " + y);
        return y;
    }
    void crossing(int k,ulong y){
        ulong N=1ul<<k;
        if(x<N){
            int q=checked((int)(y>>k));
            if(q==0 || q>59 || enter[k]!=0)throw new Exception("departure");
            enter[k]=((x+y)&(N-1))==N-1?q:-q;
            start[k]=index;
            from[k]=x;
        }else{
            int q=enter[k], h=checked((int)(x>>k));
            if(h==0 || h>59 || q==0)throw new Exception("arrival");
            if(q<0){
                if(-q!=h || index!=start[k]+1)throw new Exception("strict");
            }else{
                if(index==start[k]+1)throw new Exception("exact");
                count[(k<<12)+(q<<6)+h]++;
                if(h+2-(q&1)<q){
                    if(++losses[k]<=3)
                        Console.WriteLine("drop {0} {1} {2} {3} {4} {5} {6} {7}",k,q,h,start[k],index,from[k],x,y);
                }
                flow[k]=checked(flow[k]+(1L<<h)-(1L<<q));
            }
            enter[k]=0;
        }
    }
    void report(int k,ulong y){
        if(enter[k]!=0 || mex<(1ul<<k) || (prev&x)!=0 || (x&y)!=0)
            throw new Exception("Mersenne");
        long total=0;
        for(int q=1;q<=59;q++){
            for(int h=1;h<=59;h++){
                long v=count[(k<<12)+(q<<6)+h];
                if(v==0)continue;
                total+=v;
                Console.WriteLine("pair {0} {1} {2} {3}",k,q,h,v);
            }
        }
        Console.WriteLine("n={0} s={1} m={2} p={3} exact={4} longDrops={5} raw={6} mex={7}",
            k,index,prev>>k,y>>k,total,losses[k],flow[k],mex);
    }
    public void Batch(int end){
        for(int j=0;j<(1<<20);j++){
            if((j&65535)==0 && DateTime.UtcNow>=stop)throw new Exception("deadline");
            if(x>>K>=513 || seen(x))throw new Exception("range or duplicate");
            if(page[x>>K]==null){page[x>>K]=new ulong[1<<(K-6)];pages++;}
            page[x>>K][(x>>6)&blockMask]|=1ul<<(int)(x&63);
            if(x==mex)while(seen(mex))mex++;
            ulong y=next();
            if(y==0 || (x&y)!=0 || seen(y) || y>=(1ul<<38))throw new Exception("choice");
            if(index<8192){
                ulong u=0;
                while(seen(u) || (u&x)!=0)u++;
                if(u!=y)throw new Exception("literal");
            }
            int weight=pop[x&65535]+pop[(x>>16)&65535]+pop[x>>32];
            if(weight>record){
                record=weight;
                Console.WriteLine("first {0} {1} {2}",record,index,x);
            }
            if(y>prev && index>0){
                ulong bit=1ul<<high(y^prev);
                if(((prev|x)&(bit-1))!=bit-1)throw new Exception("rise");
            }
            bool last=x+1==(1ul<<n);
            if(means){
                ulong mask=(1ul<<end)-1;
                if(x<=mask && y>mask){
                    int k=x==mask?0:1+high(mask-x);
                    labels[k]+=(long)(y>>end);
                }
                if(y<=mask){
                    ulong d=x&mask;
                    degrees[d==0?0:1+high(d)]++;
                }
                if(last && n==end){
                    long l=0,g=0;
                    for(int k=0;k<=end;k++){
                        l+=labels[k];
                        g+=degrees[k];
                        Console.WriteLine("means {0} {1} {2} {3} {4}",end,k,l,g,(long)(end-k)<<k);
                    }
                    if(g!=(long)mask)throw new Exception("degree");
                }
            }
            if(last){report(n,y);n++;}
            int a=x==0?-1:high(x), b=high(y);
            for(int k=Math.Max(n,1+Math.Min(a,b));k<=end && k<=Math.Max(a,b);k++)
                crossing(k,y);
            prev=x;
            x=y;
            index++;
            if(last)return;
        }
    }
}
'@
$required=if($MaxN -gt 27){6}else{2}
if(!(& $lab Memory -PlannedGiB $required).WorkerReady){throw 'Memory'}
$run=[Bracket]::new()
$run.means=$Means.IsPresent
$run.stop=[datetime]::UtcNow.AddSeconds($Seconds)
$next=[datetime]::MinValue
while($run.n -le $MaxN){
    if([datetime]::UtcNow -ge $next){
        $extra=[math]::Max(1,$required-[math]::Floor($run.pages/128))
        $r=& $lab Memory -PlannedGiB $extra
        if(!$r.WorkerReady){throw 'Headroom'}
        Write-Output ("{0:u} index={1} pages={2} RAM={3} commit={4}" -f [datetime]::UtcNow,$run.index,$run.pages,$r.AvailableRamGiB,$r.CommitHeadroomGiB)
        $next=[datetime]::UtcNow.AddSeconds(120)
    }
    $run.Batch($MaxN)
}
