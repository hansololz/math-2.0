# Run from the project root. Writes one array of low-source successors to .local.
param([ValidateRange(4,27)][int]$MaxN=24,[int]$Seconds=1200)
$ErrorActionPreference='Stop'
$proc=[Diagnostics.Process]::GetCurrentProcess()
$proc.ProcessorAffinity=($proc.ProcessorAffinity.ToInt64() -band 14)
$dir=Join-Path $PSScriptRoot '..\..\.local\a352923'
[void][IO.Directory]::CreateDirectory($dir)
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
$end=[datetime]::UtcNow.AddSeconds($Seconds)
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.IO;
public class Wide {
    // Each segment has 2^24 unsigned entries. Zero means no departure yet.
    const int K=24;
    const uint Mask=(1u<<K)-1;
    uint[][] s=new uint[256][];
    public int pages=0, n=1;
    public long index=0;
    public uint x=0,prev=0,high=0;
    public DateTime stop;
    public bool need=false;
    public void Allocate() {s[x>>K]=new uint[1<<K];pages++;need=false;}
    uint get(uint y){var p=s[y>>K];return p==null?0:p[y&Mask];}
    public bool Step(int limit){
        for(int j=0;j<limit;j++){
            if((j&65535)==0 && DateTime.UtcNow>stop)throw new Exception("time cap");
            var a=s[x>>K];
            if(a==null){need=true;return false;}
            uint v=0;
            // Each immediate submask has already taken its smaller successor.
            for(uint t=x;t!=0;t&=t-1){
                uint y=x^(t&(~t+1));
                uint z=s[y>>K][y&Mask];
                if(z==0)throw new Exception("unseen submask");
                if(z>v)v=z;
            }
            do{
                v=((v|x)+1)&~x;
                if(v==0)throw new Exception("uint overflow");
            }while(v==x || get(v)!=0);
            if(index<4096){
                uint c=1;
                while(c==x || (c&x)!=0 || get(c)!=0)c++;
                if(c!=v)throw new Exception("control");
            }
            a[x&Mask]=v;
            if(v>high)high=v;
            if(x==(1u<<n)-1){
                var N=x+1;
                if((prev&x)!=0 || (v&x)!=0)throw new Exception("disjoint");
                Console.WriteLine("n={0} s={1} m={2} p={3} max={4} pages={5}",n,index,prev/N,v/N,high,pages);
                n++;
                prev=x;x=v;index++;return true;
            }
            prev=x;x=v;index++;
        }
        return false;
    }
    public void Save(string filename){
        int count=1<<(n-1);
        int page=Math.Min(1<<K,count);
        var buf=new byte[page*4];
        using(var st=new FileStream(filename,FileMode.CreateNew,FileAccess.Write)){
            for(int j=0;j<count/page;j++){
                Buffer.BlockCopy(s[j],0,buf,0,buf.Length);
                st.Write(buf,0,buf.Length);
            }
        }
    }
}
'@
$run=[Wide]::new()
$run.stop=$end
$nextCheck=[datetime]::MinValue
while ($run.n -le $MaxN) {
    if ($run.need -or [datetime]::UtcNow -ge $nextCheck){
        $mem=& $lab Memory -PlannedGiB 1
        if (!$mem.WorkerReady){throw 'Headroom stop'}
        if ([datetime]::UtcNow -ge $nextCheck){
            Write-Output ("{0:u} index={1} RAM={2} commit={3}" -f [datetime]::UtcNow,$run.index,$mem.AvailableRamGiB,$mem.CommitHeadroomGiB)
            $nextCheck=[datetime]::UtcNow.AddSeconds(90)
        }
        if ($run.need){$run.Allocate()}
    }
    $done=$run.Step(1048576)
    if($done -and $run.n -gt $MaxN){
        $run.Save((Join-Path $dir "low$MaxN.bin"))
    }
}
