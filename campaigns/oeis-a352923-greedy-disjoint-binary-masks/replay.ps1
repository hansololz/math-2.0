# Independent replay for n through 24. Use the submask bound and upward candidate scan.
$ErrorActionPreference='Stop'
$proc=[Diagnostics.Process]::GetCurrentProcess()
$proc.ProcessorAffinity=($proc.ProcessorAffinity.ToInt64() -band 14)
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.IO;
public class Independent {
    const int K=24;
    const int Mask=(1<<K)-1;
    int[][] f=new int[32][];
    public int index=0,x=0,prev=0,n=1;
    public long probes=0;
    public DateTime stop;
    int succ(int y){return f[y>>K][y&Mask];}
    public Independent(){
        for(int i=0;i<32;i++)f[i]=new int[1<<K];
    }
    public void Step(){
        for(int j=0;j<1048576;j++){
            if((j&65535)==0 && DateTime.UtcNow>=stop)throw new Exception("time");
            if(succ(x)!=0)throw new Exception("repeat");
            int y=0;
            for(int u=x;u!=0;u&=u-1){
                int s=succ(x^(u&-u));
                if(s<=0)throw new Exception("unseen submask");
                if(s>y)y=s;
            }
            int stride=0;
            for(;;){
                y=((y|x)+1)&~x;
                probes++;
                if(succ(y)==0)break;
                if(index<4096)continue;
                // When the upper endpoint of a compatible suffix block is
                // already used, its submasks certify the whole interval.
                // All other cases advance one compatible candidate at a time.
                if(stride==0){stride=7;continue;}
                int z=y|(((1<<stride)-1)&~x);
                if(z!=y && succ(z)!=0){
                    y=z;
                    if(stride<26)stride+=2;
                }else if(stride>3)stride-=2;
                else stride=0;
            }
            if(y==0 || (y&x)!=0 || y==x)throw new Exception("invalid");
            f[x>>K][x&Mask]=y;
            if(x==8369911 || x==16758519)Console.WriteLine("lift j={0} prev={1} x={2} y={3}",index,prev,x,y);
            if(x+1==(1<<n)){
                Console.WriteLine("n={0} s={1} m={2} p={3} probes={4}",n,index,prev>>n,y>>n,probes);
                n++;
            }
            prev=x;x=y;index++;
            if(n>24)return;
        }
    }
    public void Compare(string file){
        using(var b=new BinaryReader(File.OpenRead(file))){
            int differences=0;
            for(int i=0;i<=Mask;i++){
                if(succ(i)!=b.ReadInt32())differences++;
            }
            Console.WriteLine("low-source comparisons {0} differences {1}",1<<K,differences);
            if(differences!=0)throw new Exception("disagreement");
        }
    }
}
'@
if(!(& $lab Memory -PlannedGiB 3).WorkerReady){throw 'Memory'}
$run=[Independent]::new()
$run.stop=[datetime]::UtcNow.AddSeconds(7200)
$next=[datetime]::MinValue
while($run.n -le 24){
    if([datetime]::UtcNow -ge $next){
        $state=& $lab Memory -PlannedGiB 1
        if(!$state.WorkerReady){throw 'Memory'}
        Write-Output ("{0:u} index={1} RAM={2} commit={3}" -f [datetime]::UtcNow,$run.index,$state.AvailableRamGiB,$state.CommitHeadroomGiB)
        $next=[datetime]::UtcNow.AddSeconds(120)
    }
    $run.Step()
}
$run.Compare((Join-Path $PSScriptRoot '..\..\.local\a352923\low27.bin'))
