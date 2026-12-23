# Sequential terminal-quotient trace using a flat bitset. On each long
# excursion, test the first gap in the last column, then check the eventual gap.
param([ValidateRange(4,28)][int]$MaxN=18,[ValidateRange(10,5500)][int]$Seconds=1800)
$ErrorActionPreference='Stop'
$process=[Diagnostics.Process]::GetCurrentProcess()
$process.ProcessorAffinity=($process.ProcessorAffinity.ToInt64() -band 14)
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
if(!(& $lab Memory -PlannedGiB 3).WorkerReady){throw 'Memory guard'}
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.Collections.Generic;
public class TerminalTrace {
    ulong[] bits;
    ulong[] accept=new ulong[64];
    ulong last=0,x=0,mex=0;
    long[] hist=new long[30*32768];
    Dictionary<ulong,ulong>[] pending=new Dictionary<ulong,ulong>[30];
    int[] odd=new int[30],bad=new int[30],temp=new int[30],wild=new int[30];
    ulong[] earliest=new ulong[30];
    int end;
    public int n=1;
    public long index=0;
    public DateTime stop;
    public TerminalTrace(int m){
        end=m;
        bits=new ulong[1<<(m-1)];
        for(int i=0;i<64;i++)for(int j=0;j<64;j++)
            if((i&j)==0)accept[i]|=1ul<<j;
        for(int i=1;i<=m;i++)pending[i]=new Dictionary<ulong,ulong>();
    }
    static int top(ulong a){
        if(a==1ul<<63)return 63;
        return (int)(BitConverter.DoubleToInt64Bits((double)(long)a)>>52)-1023;
    }
    bool used(ulong a){
        ulong h=a>>6;
        return h<(ulong)bits.Length && (bits[h]&(1ul<<(int)(a&63)))!=0;
    }
    ulong next(){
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
        ulong v=(a>>6)<(ulong)bits.Length?bits[a>>6]:0;
        ulong w=(~v)&accept[x&63];
        if(w==0)throw new Exception("leaf");
        ulong y=(a&~63ul)+(ulong)top(w&(~w+1));
        if(y<a || y>b)throw new Exception("bounds");
        return y;
    }
    void add(int k,ulong y){
        ulong N=1ul<<k,M=N-1,d=x&M;
        int a=checked((int)(last>>k)),b=checked((int)(x>>k));
        if(a<=0 || b<=0 || a>=64 || b>=64 || ((last|x)&M)==M || used(M-d))
            throw new Exception("tail range");
        int pos=(k<<15)+(a<<9)+(b<<3);
        hist[pos]++;
        if(d==0)hist[pos+1]++;
        if(d+y==M)hist[pos+2]++;
        if(hist[pos+4]==0 || (long)last<hist[pos+4])hist[pos+4]=(long)last;
        if(d+y!=M && (hist[pos+5]==0 || (long)last<hist[pos+5]))hist[pos+5]=(long)last;
        if(d==0)hist[pos+6]=(long)last;
        if((b&1)>0 && a!=2){
            if(odd[k]++<5)Console.WriteLine("odd {0} {1} {2} {3} {4}",k,index,last,x,y);
        }
        if(a>2 && (((a+1)&a)!=0 && ((a+2)&(a+1))!=0 || a>=(b&-b))){
            if(wild[k]++<5)Console.WriteLine("shape {0} {1} {2} {3} {4}",k,index,last,x,y);
        }
        if(d==0 && a>=(b&-b))Console.WriteLine("valuation {0} {1} {2} {3} {4}",k,index,last,x,y);
        int j=0;
        while(j<b && used(d+((ulong)j<<k)))j++;
        if(j==b)return;
        hist[pos+3]++;
        if((b&1)>0 || j+1<b){
            if(temp[k]++<5)Console.WriteLine("temporary {0} {1} {2} {3} {4} {5}",k,index,last,x,y,j);
        }
        ulong key=M-d;
        ulong old;
        pending[k].TryGetValue(key,out old);
        pending[k][key]=old|(1ul<<b);
        if(earliest[k]==0 || key<earliest[k])earliest[k]=key;
        if(pending[k].Count>250000)throw new Exception("pending cap");
    }
    void close(int k,ulong y){
        ulong mask;
        if(!pending[k].TryGetValue(x,out mask))return;
        pending[k].Remove(x);
        if(pending[k].Count==0)earliest[k]=0;
        int g=checked((int)(y>>k));
        while(mask!=0){
            int b=top(mask);
            mask-=1ul<<b;
            if(g==b)throw new Exception("repeated row");
            if(g>b)continue;
            if((b&1)>0 || g+1<b){
                if(bad[k]++<10)Console.WriteLine("gap {0} {1} {2} {3} {4} {5}",k,index,x,y,b,g);
            }
            // Total final holes indexed by terminal row. The preceding
            // row is not needed here, so store at a=0.
            hist[(k<<15)+(b<<3)+7]++;
        }
    }
    void report(ulong y){
        if(pending[n].Count!=0 || mex<1ul<<n)throw new Exception("pending");
        for(int a=0;a<64;a++)for(int b=1;b<64;b++){
            int i=(n<<15)+(a<<9)+(b<<3);
            if(hist[i]+hist[i+7]==0)continue;
            Console.WriteLine("end {0} {1} {2} {3} {4} {5} {6} {7} {8} {9} {10}",
                n,a,b,hist[i],hist[i+1],hist[i+2],hist[i+3],hist[i+4],hist[i+5],hist[i+6],hist[i+7]);
        }
        Console.WriteLine("n={0} s={1} m={2} p={3} odd={4} shape={5} temporary={6} gap={7}",
            n,index,last>>n,y>>n,odd[n],wild[n],temp[n],bad[n]);
    }
    public void Batch(){
        for(int step=0;step<1048576;step++){
            if((step&65535)==0 && DateTime.UtcNow>=stop)throw new Exception("deadline");
            if(used(x) || (x>>6)>=(ulong)bits.Length)throw new Exception("range");
            bits[x>>6]|=1ul<<(int)(x&63);
            if(mex==x)while(used(mex))mex++;
            ulong y=next();
            if((x&y)!=0 || y==0 || used(y))throw new Exception("bad successor");
            if(index<8192){
                ulong i=0;
                while(used(i) || (i&x)!=0)i++;
                if(i!=y)throw new Exception("control");
            }
            for(int k=n;k<=end && x>=(1ul<<k) && last>=(1ul<<k);k++)
                if(y<(1ul<<k))add(k,y);
            for(int k=n;k<=end && y>=(1ul<<k);k++)
                if(x<(1ul<<k) && earliest[k]!=0 && x>=earliest[k])close(k,y);
            bool done=x+1==(1ul<<n);
            if(done){report(y);n++;}
            last=x;x=y;index++;
            if(done)return;
        }
    }
}
'@
$run=[TerminalTrace]::new($MaxN)
$run.stop=[datetime]::UtcNow.AddSeconds($Seconds)
$next=[datetime]::MinValue
while($run.n -le $MaxN){
    if([datetime]::UtcNow -ge $next){
        $mem=& $lab Memory -PlannedGiB 1
        if(!$mem.WorkerReady){throw 'Headroom stop'}
        Write-Output ("{0:u} index={1} RAM={2} commit={3}" -f [datetime]::UtcNow,$run.index,$mem.AvailableRamGiB,$mem.CommitHeadroomGiB)
        $next=[datetime]::UtcNow.AddSeconds(120)
    }
    $run.Batch()
}
