// A second residual traversal in descending parameter order, signed arithmetic.
using System;
using System.IO;
using System.Diagnostics;
using System.Threading.Tasks;
using System.Threading;
public static class ReplayResidual {
    static long total, steps, rows;
    static long gcd(long x,long y){
        while(x!=0){long t=y%x;y=x;x=t;}
        return y;
    }
    public static void Check(string file){
        var watch=Stopwatch.StartNew();
        var opts=new ParallelOptions{MaxDegreeOfParallelism=8};
        Parallel.ForEach(File.ReadLines(file),opts,(s,state)=>{
            var a=Array.ConvertAll(s.Split(' '),long.Parse);
            long n=a[6],work=0;
            if(a.Length!=7||Array.Exists(a,t=>t<1))throw new Exception("data");
            checked {
                for(long i=n-1;i>=0;--i){
                    long x=a[1]+i*a[0],y=a[3]+i*a[2],M=a[5]+i*a[4];
                    int remaining=5000;
                    while(Math.Max(x,y)<=M){
                        if(remaining--==0)throw new Exception("unresolved "+s);
                        long d=gcd(x,y),z=x/d+y/d+d;
                        x=y;y=z;
                    }
                    work+=5000-remaining;
                }
            }
            Interlocked.Add(ref steps,work);
            Interlocked.Add(ref total,n);
            long row=Interlocked.Increment(ref rows);
            if(row%100000==0){
                Console.WriteLine("partial {0} {1} {2}",row,Interlocked.Read(ref total),watch.Elapsed.TotalSeconds);
                if(watch.Elapsed.TotalSeconds>510)state.Stop();
            }
        });
        if(rows==3346748 && total==4702883092L)
            Console.WriteLine("verified {0} {1} {2} {3}",rows,total,steps,watch.Elapsed.TotalSeconds);
        else Console.WriteLine("incomplete {0} {1}",rows,total);
    }
}
