using System;
using System.Diagnostics;
using System.IO;
using System.Threading.Tasks;
using System.Threading;
public static class TailWindows {
    static ulong gcd(ulong a,ulong b){while(b>0){ulong r=a%b;a=b;b=r;}return a;}
    public static void Check(string path) {
        var watch=Stopwatch.StartNew();
        long count=0;int rows=0;
        var opts=new ParallelOptions{MaxDegreeOfParallelism=7};
        foreach(var chunk in Chunks(path)){
            Parallel.ForEach(chunk,opts,line=>{
                ulong[] t=Array.ConvertAll(line.Split(' '),ulong.Parse);
                ulong x=t[1],y=t[3],m=t[5],N=t[6];
                checked{
                    if(N==0 || m+t[4]*(N-1)>1000000000000000000UL) throw new Exception();
                    for(ulong i=0;i<N;i++){
                        ulong a=x,b=y;
                        int s=0;
                        while(a<=m && b<=m){
                            if(++s>20000)throw new Exception("check "+line+" at "+i);
                            ulong g=gcd(a,b);
                            ulong c=g+(a+b)/g;
                            a=b;b=c;
                        }
                        if(i+1<N){x+=t[0];y+=t[2];m+=t[4];}
                    }
                }
                Interlocked.Add(ref count,(long)N);
            });
            rows+=chunk.Count;
            Console.WriteLine("through {0} {1} {2}",rows,count,watch.Elapsed.TotalSeconds);
            if(watch.Elapsed.TotalSeconds>1140)return;
        }
        Console.WriteLine("complete {0} {1}",rows,count);
    }
    static System.Collections.Generic.IEnumerable<System.Collections.Generic.List<string>> Chunks(string path){
        var list=new System.Collections.Generic.List<string>();long n=0;
        foreach(string s in File.ReadLines(path)){
            list.Add(s);
            n+=long.Parse(s.Split(' ')[6]);
            if(n>=40000000){yield return list;list=new System.Collections.Generic.List<string>();n=0;}
        }
        if(list.Count>0)yield return list;
    }
}
