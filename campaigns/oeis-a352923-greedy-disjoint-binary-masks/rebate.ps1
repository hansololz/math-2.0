# Sequential traversal through saved successor data. No new sequence generation.
param([ValidateRange(2,22)][int]$Through=22,[int]$Seconds=300)
$ErrorActionPreference='Stop'
$proc=[Diagnostics.Process]::GetCurrentProcess()
$proc.ProcessorAffinity=($proc.ProcessorAffinity.ToInt64() -band 14)
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
[void]$cp.ReferencedAssemblies.Add("System.Core.dll")
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.IO;
using System.IO.MemoryMappedFiles;
public class Rebate {
    public static void Run(string file, int through, int seconds) {
        var end=DateTime.UtcNow.AddSeconds(seconds);
        using (var mm=MemoryMappedFile.CreateFromFile(file,FileMode.Open,null,0,MemoryMappedFileAccess.Read))
        using (var f=mm.CreateViewAccessor(0,0,MemoryMappedFileAccess.Read)){
            var seen=new uint[1<<22];
            for(int n=2;n<=through;n++){
                Array.Clear(seen,0,seen.Length);
                int N=1<<n,M=N-1;
                int x=0,count=0,prev=0,dep=-1;
                long acc=0,raw=0,disc=0,earned=0,ord=0;
                long minA=0,minB=0,minC=0,minR=0;
                int bad=0,first=-1,big=0;
                while(x!=M) {
                    if((count&1048575)==0 && DateTime.UtcNow>=end)throw new Exception("time cap");
                    if(x<0 || x>=(1<<27) || (seen[x>>5]&(1u<<(x&31)))!=0)throw new Exception("value");
                    seen[x>>5]|=1u<<(x&31);
                    int y=f.ReadInt32(4L*x);
                    if(y<=0 || (y&x)!=0)throw new Exception("value");
                    if(x<N && y>=N) {
                        if(dep>=0 || y/N>50)throw new Exception("departure");
                        dep=(y%N==M-x)?y/N:0;
                        if(dep!=0) {
                            long cost=1L<<dep;
                            raw-=cost; acc-=cost; disc-=cost; ord-=cost;
                        }
                    } else if(x>=N && y<N) {
                        int h=x/N,d=x%N;
                        if((dep>0)!=(prev>=N)||dep<0||h>50)throw new Exception("edge");
                        int g=0;
                        for(int z=d; z<(1<<27) && (seen[z>>5]&(1u<<(z&31)))!=0; z+=N)g++;
                        if(g>51 || g==h)throw new Exception("height");
                        long bonus=g>h?(1L<<g)-(1L<<h):0;
                        if(dep>0){
                            raw+=1L<<h;
                            acc+=bonus;
                            if(g>h)disc+=1L<<h;
                            int final=f.ReadInt32(4L*(M-d))/N;
                            if(h<final)ord+=1L<<h;
                            if(g<h){
                                bad++;
                                if(first<0)first=count;
                            }
                        } else {
                            if(g<h)throw new Exception("arrival");
                            earned+=bonus-(1L<<h);
                            if(g>h+1)big++;
                        }
                        minA=Math.Min(minA,acc); minB=Math.Min(minB,disc);
                        minC=Math.Min(minC,ord); minR=Math.Min(minR,raw);
                        dep=-1;
                    }
                    count++;
                    prev=x;x=y;
                }
                int p=f.ReadInt32(4L*M)/N;
                if(dep!=-1||p>50||acc+earned+N!=(1L<<p)||ord+N!=(1L<<p))throw new Exception("flow");
                Console.WriteLine("n={0} s={1} p={2} skip={3} first={4} bonus={5} extra={6} actual={7} unit={8} raw={9} minA={10} minB={11} minC={12} minR={13} floor={14}",
                    n,count,p,bad,first,big,earned,acc,disc,raw,minA,minB,minC,minR,-N/2);
            }
        }
    }
}
'@
$file=(Resolve-Path "$PSScriptRoot\..\..\.local\a352923\low27.bin").Path
[Rebate]::Run($file,$Through,$Seconds)
