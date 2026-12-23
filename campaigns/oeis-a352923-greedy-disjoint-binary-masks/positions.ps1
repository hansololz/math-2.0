# Invert the initial greedy segment using the stored array of successors.
$ErrorActionPreference='Stop'
$proc=[Diagnostics.Process]::GetCurrentProcess()
$proc.ProcessorAffinity=($proc.ProcessorAffinity.ToInt64() -band 14)
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
if(!(& $lab Memory -PlannedGiB 2).WorkerReady){throw 'Memory'}
$dir=Join-Path $PSScriptRoot '..\..\.local\a352923'
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.IO;
public class PositionArray {
    const int size=1<<27;
    public static void Write(string dir){
        var stop=DateTime.UtcNow.AddMinutes(15);
        var data=File.ReadAllBytes(Path.Combine(dir,"low27.bin"));
        if(data.Length!=4*size)throw new Exception("length");
        var f=new int[size];
        Buffer.BlockCopy(data,0,f,0,data.Length);
        Array.Clear(data,0,data.Length);
        int x=0,index=0,n=1;
        while(n<=22){
            if((index&65535)==0 && DateTime.UtcNow>stop)throw new Exception("timeout");
            int v=f[x];
            if(v<=0 || (v&x)!=0 || BitConverter.ToInt32(data,4*x)!=0)throw new Exception("edge");
            index++;
            data[4*x]=(byte)index;
            data[4*x+1]=(byte)(index>>8);
            data[4*x+2]=(byte)(index>>16);
            data[4*x+3]=(byte)(index>>24);
            if(x+1==(1<<n)){
                Console.WriteLine("n={0} pos={1} next={2}",n,index-1,v);
                n++;
            }
            x=v;
        }
        using(var h=new FileStream(Path.Combine(dir,"pos22.bin"),FileMode.CreateNew,FileAccess.Write)){
            h.Write(data,0,data.Length);
        }
    }
}
'@
[PositionArray]::Write($dir)
