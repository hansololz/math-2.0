# Exact forced-potential minimum over inclusion ideals. Mode 0 of forced.py.
param([ValidateRange(2,22)][int]$From=2,[ValidateRange(2,22)][int]$Through=16,
      [ValidateRange(20,14000)][int]$Seconds=1800)
$ErrorActionPreference='Stop'
if($Through -lt $From){throw 'Empty interval'}
$current=[Diagnostics.Process]::GetCurrentProcess()
$current.ProcessorAffinity=($current.ProcessorAffinity.ToInt64() -band 14)
$lab=Join-Path $PSScriptRoot '..\..\lab.ps1'
$dir=Join-Path $PSScriptRoot '..\..\.local\a352923'
$cp=New-Object System.CodeDom.Compiler.CompilerParameters
$cp.CompilerOptions='/optimize'
[void]$cp.ReferencedAssemblies.Add('System.dll')
$cp.GenerateInMemory=$true
Add-Type -CompilerParameters $cp -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.IO;

// Each low node has one supply unit, including the sink. Unused units
// are allowed. A residual BFS identifies a cut of equal value.
public class Forced {
    int n,N,M,V,E;
    int[] f,offset,first,cursor,to,cap,next,dist,excess,queue;
    Queue<int> active=new Queue<int>();
    DateTime stop;
    long work;
    int rounds;
    bool counting,checking;
    void time(){
        if(DateTime.UtcNow>stop)throw new Exception("deadline");
    }
    int gate(int d,int q) {
        if(q<0||q>=(f[M-d]>>n))throw new Exception("gate");
        return offset[d]+q;
    }
    void edge(int a,int b,int v) {
        if(counting){E+=2;return;}
        if(checking){
            if(to[E]!=b || to[E+1]!=a || cap[E]<0 || cap[E+1]<0 ||
               cap[E]+cap[E+1]!=v)throw new Exception("residual pair");
            int flow=cap[E+1];
            excess[a]-=flow;excess[b]+=flow;E+=2;
            return;
        }
        to[E]=b;cap[E]=v;next[E]=first[a];first[a]=E++;
        to[E]=a;cap[E]=0;next[E]=first[b];first[b]=E++;
    }
    void graph() {
        int inf=N+1;
        E=0;
        for(int x=0;x<N;x++){
            if((x&65535)==0)time();
            for(int t=x;t!=0;t&=t-1)edge(x,x-(t&-t),inf);
            int d=M-x,q=f[x]>>n,y=f[x]&M;
            if((f[x]&x)!=0||f[x]==0||q>29)throw new Exception("input");
            for(int i=0;i<q;i++){
                int a=gate(d,i);
                edge(a,x,1<<i);
                if(i>0)edge(a,a-1,inf);
                for(int t=d;t!=0;t&=t-1)edge(a,gate(d-(t&-t),i),inf);
            }
            if(x==M)continue;
            if(q!=0)edge(x,gate(y,q-1),inf);
            for(int t=y;t!=0;t&=t-1)edge(x,gate(y-(t&-t),q),inf);
        }
    }
    void bfs(){
        time();
        rounds++;
        active.Clear();
        for(int i=0;i<V;i++)dist[i]=V;
        Array.Copy(first,cursor,V);
        int top=1;
        queue[0]=M;dist[M]=0;
        for(int j=0;j<top;j++){
            int x=queue[j];
            if((j&65535)==0)time();
            if(x!=M && excess[x]>0)active.Enqueue(x);
            for(int i=first[x];i!=-1;i=next[i]){
                int y=to[i];
                if(cap[i^1]>0 && dist[y]==V){
                    dist[y]=dist[x]+1;
                    queue[top++]=y;
                }
            }
        }
        work=0;
    }
    void solve(){
        for(int x=0;x<N;x++)excess[x]=1;
        int count=0;
        bfs();
        while(active.Count>0){
            int x=active.Dequeue();
            if((count++&65535)==0)time();
            while(excess[x]>0 && dist[x]<V){
                int i=cursor[x];
                if(i==-1){
                    int best=V;
                    for(int j=first[x];j!=-1;j=next[j]){
                        if(cap[j]>0 && dist[to[j]]<best)best=dist[to[j]];
                        work++;
                    }
                    if(best<dist[x])throw new Exception("bad relabel");
                    dist[x]=best<V?best+1:V;
                    cursor[x]=first[x];
                }else{
                    int y=to[i];
                    if(cap[i]>0 && dist[x]==dist[y]+1){
                        int a=Math.Min(excess[x],cap[i]);
                        if(y!=M && excess[y]==0)active.Enqueue(y);
                        excess[x]-=a;excess[y]+=a;
                        cap[i]-=a;cap[i^1]+=a;
                    }
                    else cursor[x]=next[i];
                    work++;
                }
            }
            if(work>E*2L)bfs();
        }
        bfs();
        if(active.Count!=0)throw new Exception("incomplete");
    }
    string verify(){
        int value=excess[M];
        for(int i=0;i<V;i++)excess[i]=i<N?1:0;
        checking=true;
        graph();
        for(int i=0;i<V;i++)if(excess[i]<0)throw new Exception("overdraw");
        if(excess[M]!=value)throw new Exception("value");
        // Direct cost, independent of residual routing details.
        int[] trigger=new int[N], high=new int[N];
        int used=0;
        for(int x=0;x<N;x++){
            trigger[x]=-1;
            high[x]=-1;
        }
        for(int x=0;x<N;x++){
            if(dist[x]<V)continue;
            used++;
            for(int t=x;t!=0;t&=t-1)
                if(dist[x-(t&-t)]<V)throw new Exception("not ideal");
            int y=f[x]&M;
            trigger[y]=Math.Max(trigger[y],f[x]>>n);
        }
        long cost=0;
        var sample=new List<int>();
        for(int d=M;d>=0;d--){
            int strict=-1;
            for(int t=M-d;t!=0;t&=t-1)
                strict=Math.Max(strict,high[d+(t&-t)]);
            high[d]=Math.Max(strict,trigger[d]);
            if(dist[M-d]<V){
                int h=Math.Max(strict+1,trigger[d]);
                cost+=1L<<h;
                if(sample.Count<16)sample.Add(d);
            }
        }
        if(cost!=value)throw new Exception("cut value");
        return "n="+n+" vertices="+V+" edges="+(E/2)+" min="+value+" half="+(N/2)+
               " full="+(N-used)+" rounds="+rounds+" active="+string.Join(",",sample);
    }
    public string Test(string dir,int size,DateTime deadline){
        stop=deadline;n=size;N=1<<n;M=N-1;V=N;
        f=new int[N];offset=new int[N];
        using(var reader=new BinaryReader(File.OpenRead(Path.Combine(dir,"low27.bin")))){
            for(int x=0;x<N;x++)f[x]=reader.ReadInt32();
        }
        for(int d=0;d<N;d++){
            offset[d]=V;
            V+=f[M-d]>>n;
        }
        counting=true;graph();counting=false;
        if(V>2*N || E>100L*N || E>=500000000)throw new Exception("allocation bound");
        first=new int[V];cursor=new int[V];dist=new int[V];queue=new int[V];excess=new int[V];
        next=new int[E];cap=new int[E];to=new int[E];
        for(int j=0;j<V;j++)first[j]=-1;
        graph();
        solve();
        return verify();
    }
}
'@
$deadline=[datetime]::UtcNow.AddSeconds($Seconds)
for($n=$From;$n -le $Through;$n++){
    [GC]::Collect()
    $planned=1+[math]::Ceiling((1L -shl $n)*1280/1GB)
    $mem=& $lab Memory -PlannedGiB $planned
    if(!$mem.WorkerReady){throw 'Memory guard'}
    $start=[datetime]::UtcNow
    Write-Output ("{0:u} n={1} planned={2} RAM={3} commit={4}" -f $start,$n,$planned,$mem.AvailableRamGiB,$mem.CommitHeadroomGiB)
    $result=[Forced]::new().Test($dir,$n,$deadline)
    Write-Output ("{0} seconds={1:n2}" -f $result,([datetime]::UtcNow-$start).TotalSeconds)
}
