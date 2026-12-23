# Record every occurrence of a word with at most four set bits.
# Both its neighbours are required for the arbitrary-mask test.
param([ValidateRange(4,30)][int]$End=16,
      [ValidateRange(10,3900)][int]$Seconds=600,
      [ValidateSet('mask','bounds')][string]$Mode='mask',
      [switch]$Numeric,
      [ValidateRange(4,30)][int]$StopAfterWidth=30,
      [string]$Name='sparse-test')
$ErrorActionPreference='Stop'
if($Name -notmatch '^[a-z0-9_-]+$'){throw 'Name'}
$file=Join-Path $PSScriptRoot "$Name.txt"
if(Test-Path -LiteralPath $file){throw 'Output exists'}
$proc=[Diagnostics.Process]::GetCurrentProcess()
$proc.ProcessorAffinity=($proc.ProcessorAffinity.ToInt64() -band 14)
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
$allocation=if($End -eq 30){9}else{3}
if(!(& $lab Memory -PlannedGiB $allocation).WorkerReady){throw 'Memory guard'}
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.IO;
using System.Text;
public class SparseTrace {
    const int K=33;
    const ulong mask=(1ul<<(K-6))-1;
    ulong[][] store=new ulong[8][];
    public bool numeric;
    ulong[] small=new ulong[128],center=new ulong[128];
    long[] spot=new long[128];
    ulong[] accept=new ulong[64];
    ulong last=0,x=0,mex=0,limit=1;
    public int n=1;
    public long index=0;
    public DateTime stop;
    public bool bracket;
    public StreamWriter file;
    public SparseTrace(int m,bool bounds,string path){
        bracket=bounds;
        store[0]=new ulong[1<<Math.Min(27,m-1)];
        // At width 30 the predecessor of M is exactly 2^35. Processing
        // that term also needs the upper half of the 36-bit universe.
        int banks=m==30?8:(m==29?2:1);
        for(int j=1;j<banks;j++)store[j]=new ulong[1<<27];
        if(m==30 && (usedRange(1ul<<35) || usedRange((1ul<<36)-1)))
            throw new Exception("nonzero initial high storage");
        for(int j=0;j<128;j++)small[j]=ulong.MaxValue;
        for(int i=0;i<64;i++)for(int j=0;j<64;j++)
            if((i&j)==0)accept[i]|=1ul<<j;
        file=new StreamWriter(path,false,new UTF8Encoding(false));
    }
    static int top(ulong a){
        if(a==1ul<<63)return 63;
        return (int)(BitConverter.DoubleToInt64Bits((double)(long)a)>>52)-1023;
    }
    ulong bits(ulong a){
        ulong[] b=store[a>>K];
        return b[(a>>6)&mask];
    }
    bool usedRange(ulong a){
        return (bits(a)&(1ul<<(int)(a&63)))!=0;
    }
    bool used(ulong a){
        if(a>=limit)return false;
        return usedRange(a);
    }
    ulong bounded(){
        ulong a=(((mex-1)|x)+1)&~x;
        if(!used(a))return a;
        ulong h=~(last|x);
        ulong b=last+(h&(~h+1));
        if(a>=b || (b&x)!=0 || used(b))throw new Exception("upper");
        while((a^b)>=64){
            ulong t=(1ul<<top(a^b))-1;
            ulong u=(a|t)&~x;
            if(!used(u))b=u;
            else a=((u|x)+1)&~x;
        }
        ulong v=a<limit?bits(a):0;
        ulong w=(~v)&accept[x&63];
        if(w==0)throw new Exception("leaf");
        ulong y=(a&~63ul)+(ulong)top(w&(~w+1));
        if(y<a || y>b)throw new Exception("bounds");
        return y;
    }
    ulong clear(){
        ulong v=limit-1-x;
        if(used(v))return limit;
        for(ulong todo=v;todo>=64;){
            ulong b=1ul<<top(todo);
            todo-=b;
            if(!used(v-b))v-=b;
        }
        ulong block=v&~63ul;
        ulong avail=~bits(block)&accept[x&63];
        if(avail==0)throw new Exception("clear");
        return block+(ulong)top(avail&(~avail+1));
    }
    static int pop(ulong u){
        u-=(u>>1)&0x5555555555555555UL;
        u=(u&0x3333333333333333UL)+((u>>2)&0x3333333333333333UL);
        u=(u+(u>>4))&0x0F0F0F0F0F0F0F0FUL;
        return (int)((u*0x0101010101010101UL)>>56);
    }
    void minima(ulong y){
        int k=pop(x);
        if(y<small[k]){
            small[k]=y;center[k]=x;spot[k]=index;
        }
        if(last<small[k+64]){
            small[k+64]=last;center[k+64]=x;spot[k+64]=index;
        }
    }
    public void Report(){
        if(!numeric)return;
        for(int k=1;k<64;k++)if(small[k]<ulong.MaxValue)
            Console.WriteLine("min {0} {1} {2} {3} {4} {5} {6}",k,
                small[k],center[k],spot[k],small[k+64],center[k+64],spot[k+64]);
    }
    public void Batch(){
        for(int j=0;j<(1<<20);j++){
            if((j&65535)==0 && DateTime.UtcNow>=stop)throw new Exception("deadline");
            if(used(x) || x>=limit)throw new Exception("range");
            store[x>>K][(x>>6)&mask]|=1ul<<(int)(x&63);
            if(bracket && x==mex)while(used(mex))mex++;
            ulong y=bracket?bounded():clear();
            if(y==0 || (y&x)!=0 || used(y) || y>limit)throw new Exception("step");
            if(index<8192){
                ulong z=0;
                while(used(z) || (z&x)!=0)z++;
                if(z!=y)throw new Exception("literal");
            }
            if(y==limit)limit*=2;
            if(numeric)minima(y);
            ulong w=x;
            w&=w-1;w&=w-1;w&=w-1;w&=w-1;
            if(w==0)file.WriteLine("{0} {1} {2} {3}",index,last,x,y);
            bool done=x+1==(1ul<<n);
            if(done){
                file.WriteLine("width {0} {1} {2} {3}",n,index,last,y);
                Console.WriteLine("width {0} {1} {2} {3}",n,index,last>>n,y>>n);
                n++;
            }
            last=x;x=y;index++;
            if(done)break;
        }
        file.Flush();
    }
}
'@
$run=[SparseTrace]::new($End,($Mode -eq 'bounds'),$file)
$run.numeric=[bool]$Numeric
$run.stop=[datetime]::UtcNow.AddSeconds($Seconds)
$next=[datetime]::MinValue
try{
    while($run.n -le [Math]::Min($End,$StopAfterWidth)){
        if([datetime]::UtcNow -ge $next){
            $r=& $lab Memory -PlannedGiB 1
            if(!$r.WorkerReady){throw 'Headroom stop'}
            Write-Output ("{0:u} index={1} RAM={2} commit={3}" -f [datetime]::UtcNow,$run.index,$r.AvailableRamGiB,$r.CommitHeadroomGiB)
            $next=[datetime]::UtcNow.AddSeconds(120)
        }
        $run.Batch()
    }
}finally{$run.file.Dispose();$run.Report()}
