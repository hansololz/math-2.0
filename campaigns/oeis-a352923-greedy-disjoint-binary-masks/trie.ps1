# Prefix exactly determined by the downset of masks already used.
param([ValidateRange(4,31)][int]$MaxN=23,
      [ValidateRange(0,27)][int]$StoreN=15,
      [ValidateRange(10,30000)][int]$Seconds=1800,[string]$Name="pilot",
      [switch]$Potential,[switch]$Excursions)
$ErrorActionPreference='Stop'
if($Name -notmatch '^[a-z0-9_-]+$' -or $MaxN -lt $StoreN){throw 'Invalid settings'}
$proc=[Diagnostics.Process]::GetCurrentProcess()
$proc.ProcessorAffinity=($proc.ProcessorAffinity.ToInt64() -band 14)
$dir=Join-Path $PSScriptRoot '..\..\.local\a352923'
[void][IO.Directory]::CreateDirectory($dir)
$file=Join-Path $dir "$Name.bin"
if($StoreN -and (Test-Path $file)){throw 'Use a different name'}
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.IO;
public class MaskTrie {
    const int K=26;
    const ulong mask=(1ul<<K)-1;
    // 8 MiB pages, one bit per integer. Pages are added on first reaching a new power.
    byte[][] seen=new byte[2048][];
    long[] bins=new long[37];
    uint[] dest;
    public int pages=0,n=1;
    public long index=0;
    public ulong x=0,prev=0,limit=1,high=0;
    public DateTime stop;
    public bool need=true;
    public bool test=false;
    public bool extra=false;
    int[] open=new int[32];
    long[] actual=new long[32],unit=new long[32],raw=new long[32],lowA=new long[32],lowB=new long[32],lowR=new long[32];
    long[] skip=new long[32],gains=new long[32],paid=new long[2048],deferred=new long[2048];
    void settle(int k, int q, int h){
        if((prev>=(1ul<<k))!=(open[k]>0))throw new Exception("excursion mismatch");
        if(open[k]==0) {
            if(h<=q)throw new Exception("isolated miss");
            if(h>q+1)gains[k]++;
            return;
        }
        checked {
            long cost=1L<<open[k], due=1L<<q;
            actual[k]+=(h>q?(1L<<h)-due:0)-cost;
            unit[k]+=(h>q?due:0)-cost;
            raw[k]+=due-cost;
            if(h<=q){skip[k]++;deferred[(k<<6)+q]++;}
            else paid[(k<<6)+q]++;
            lowA[k]=Math.Min(lowA[k],actual[k]);
            lowB[k]=Math.Min(lowB[k],unit[k]);
            lowR[k]=Math.Min(lowR[k],raw[k]);
        }
        open[k]=0;
    }
    void balances(int k){
        if(open[k]!=0)throw new Exception("open excursion");
        Console.WriteLine("balance n={0} skip={1} bonus={2} extra={3} actual={4} unit={5} raw={6} minA={7} minB={8} minR={9} floor={10}",
            k,skip[k],gains[k],surplus[k]-actual[k],actual[k],unit[k],raw[k],lowA[k],lowB[k],lowR[k],-(1L<<(k-1)));
        for(int j=1;j<=59;j++){
            int i=(k<<6)+j;
            if(paid[i]+deferred[i]!=bridges[i])throw new Exception("terminal count");
            if(bridges[i]>0)Console.WriteLine("pay {0} {1} {2} {3}",k,j,paid[i],deferred[i]);
        }
    }
    long[] surplus=new long[32],lo=new long[32],hi=new long[32],drops=new long[32];
    long[] outs=new long[2048],exact=new long[2048],returns=new long[2048],bridges=new long[2048];
    void report(int k,int p){
        long B=1L<<(k-1);
        for(int q=1;q<=59;q++){
            int i=(k<<6)+q;
            if(q==p){outs[i]++;exact[i]++;}
            long next=B-outs[i];
            if(B<0 || next<0 || returns[i]<next || outs[i]-exact[i]!=returns[i]-bridges[i])
                throw new Exception("profile identity");
            if(B>0 || returns[i]>0)
                Console.WriteLine("row {0} {1} {2} {3} {4} {5} {6}",k,q,B,exact[i],returns[i],bridges[i],returns[i]-next);
            if(q<=k && (q&1)!=0 && B<(1L<<(k-q)))Console.WriteLine("odd shortage {0} {1}",k,q);
            B=next;
        }
        if(B!=0)throw new Exception("profile tail");
    }
    public MaskTrie(int store){dest=new uint[store==0?0:1<<store];}
    public void Reserve(){
        int nb=checked((int)((limit-1)>>K))+1;
        if(nb>seen.Length)throw new Exception("page capacity");
        while(pages<nb)seen[pages++]=new byte[1<<(K-3)];
        need=false;
    }
    bool used(ulong z){
        return (seen[z>>K][(z&mask)>>3]&(1<<(int)(z&7)))!=0;
    }
    static int width(ulong z){
        if(z==0)return 0;
        int n=1;
        if(z>=1ul<<32){z>>=32;n+=32;}
        if(z>=1ul<<16){z>>=16;n+=16;}
        if(z>=1ul<<8){z>>=8;n+=8;}
        if(z>=1ul<<4){z>>=4;n+=4;}
        if(z>=1ul<<2){z>>=2;n+=2;}
        return z>=2?n+1:n;
    }
    long remaining(int k){
        long missing=1L<<k;
        for(int i=0;i<=k;i++)missing-=bins[i];
        return missing;
    }
    // At each low visit evaluate sum_{M-d unseen} 2^mex(column d) minus N
    // immediately before processing that visit. Record changes across excursions.
    void update(ulong v,int end){
        int wx=width(x),wv=width(v);
        int last=Math.Min(end,Math.Max(wx,wv)-1);
        for(int k=Math.Max(n,Math.Min(wx,wv));k<=last;k++){
            if(wx<wv){
                int q=checked((int)(v>>k));
                if(q>59)throw new Exception("q cap");
                int i=(k<<6)+q;
                outs[i]++;
                if((x|v)==(((ulong)q+1ul)<<k)-1ul){
                    exact[i]++;
                    if(extra)open[k]=q;
                }
                surplus[k]=checked(surplus[k]-(1L<<q));
            } else {
                ulong B=1ul<<k;
                int q=checked((int)(x>>k)),h=0;
                if(q>59)throw new Exception("q cap");
                int i=(k<<6)+q;
                returns[i]++;
                if(prev>=B)bridges[i]++;
                ulong z=x&(B-1);
                if(used(B-1-z))throw new Exception("return complement");
                while(z<limit && used(z)){z+=B;h++;}
                if(h>59)throw new Exception("h cap");
                if(extra)settle(k,q,h);
                if(h>q)surplus[k]=checked(surplus[k]+(1L<<h)-(1L<<q));
                if(surplus[k]<0)drops[k]++;
                if(surplus[k]<lo[k]){
                    if(lo[k]==0)Console.WriteLine("negative n={0} j={1} x={2} v={3} surplus={4}",k,index,x,v,surplus[k]);
                    lo[k]=surplus[k];
                }
                hi[k]=Math.Max(hi[k],surplus[k]);
            }
        }
    }
    public void Batch(int size,int end){
        for(int j=0;j<size;j++){
            if((j&65535)==0 && DateTime.UtcNow>stop)throw new Exception("time cap");
            if(used(x))throw new Exception("repeat");
            seen[x>>K][(x&mask)>>3]|=(byte)(1<<(int)(x&7));
            bins[width(x)]++;
            ulong v=limit-1-x;
            if(used(v)){v=limit;}
            else {
                for(ulong b=limit>>1;b!=0;b>>=1){
                    if((v&b)!=0 && !used(v-b))v-=b;
                }
            }
            if((x&v)!=0 || v==0)throw new Exception("invalid");
            if(index<4096){
                ulong i=1;
                while(i<limit && ((x&i)!=0 || used(i)))i++;
                if(i!=v)throw new Exception("control");
            }
            if(x<(ulong)dest.Length)dest[x]=checked((uint)v);
            if(test && (x==8369911 || x==16758519))
                Console.WriteLine("lift j={0} prev={1} x={2} y={3}",index,prev,x,v);
            if(x!=0 && (x&((1ul<<n)-1))==0){
                for(int w=n;w<=end && (x&((1ul<<w)-1))==0;w++){
                    Console.WriteLine("multiple {0} {1} {2} {3} {4} {5}",w,x>>w,index,remaining(w),prev,v);
                }
            }
            high=Math.Max(high,v);
            bool completed=(x+1)==(1ul<<n);
            if(completed){
                if(remaining(n)!=0 || (prev&x)!=0)throw new Exception("low interval");
                Console.WriteLine("n={0} s={1} m={2} p={3} max={4}",n,index,prev>>n,v>>n,high);
                if(test){
                    Console.WriteLine("surplus n={0} final={1} lo={2} hi={3} negativeReturns={4}",n,surplus[n],lo[n],hi[n],drops[n]);
                    if(v>>n>59 || surplus[n]!=(1L<<(int)(v>>n))-(1L<<n))throw new Exception("potential mismatch");
                    report(n,(int)(v>>n));
                    if(extra)balances(n);
                }
                n++;
            }
            if(test)update(v,end);
            if(v==limit){
                limit*=2;
                need=limit>((ulong)pages<<K);
            }
            prev=x;x=v;index++;
            if(completed || need)return;
        }
    }
    public void Save(string file){
        if(dest.Length==0)return;
        var buf=new byte[Math.Min(1<<20,dest.Length*4)];
        using(var st=new FileStream(file,FileMode.CreateNew,FileAccess.Write)){
            for(int off=0;off<dest.Length*4;off+=buf.Length){
                Buffer.BlockCopy(dest,off,buf,0,buf.Length);
                st.Write(buf,0,buf.Length);
            }
        }
    }
}
'@
$state=& $lab Memory -PlannedGiB 1
if(!$state.WorkerReady){throw 'Deferred for memory'}
$run=[MaskTrie]::new($StoreN)
$run.extra=$Excursions.IsPresent
$run.test=$Potential.IsPresent -or $Excursions.IsPresent
$run.stop=[datetime]::UtcNow.AddSeconds($Seconds)
$next=[datetime]::MinValue
while ($run.n -le $MaxN) {
    if ($run.need -or [datetime]::UtcNow -ge $next){
        $extra=[math]::Ceiling([math]::Max([double]0,$run.limit/8-$run.pages*8MB)/1GB)+1
        $state=& $lab Memory -PlannedGiB $extra
        if (!$state.WorkerReady){throw 'Headroom stop'}
        Write-Output ("{0:u} index={1} H={2} RAM={3} commit={4}" -f [datetime]::UtcNow,$run.index,$run.limit,$state.AvailableRamGiB,$state.CommitHeadroomGiB)
        $next=[datetime]::UtcNow.AddSeconds(120)
        if ($run.need){$run.Reserve()}
    }
    $run.Batch(1048576,$MaxN)
}
$run.Save($file)
