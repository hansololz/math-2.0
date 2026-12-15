using System;
using System.Threading;
using System.Threading.Tasks;
using System.Diagnostics;
public static class AuditOdd {
    static int common(int a,int b){
        while(b!=0){int t=a%b;a=b;b=t;}
        return a;
    }
    static void candidates(int M,int d, ref long pairs,ref long steps,ref int worst){
        for(int x=M-2*d;x>0;x-=2*d){
            int after=(M+x)/d+d;
            if(after>M||common(after,M)==1||common(x,M)!=d)continue;
            int a=M,b=after;
            int left=300;
            do{
                int h=common(b,a);
                int c=(a+b)/h+h;
                a=b;b=c;
                if(--left<0)throw new Exception(x+" "+M);
            }while(b<=M);
            pairs++;
            steps+=300-left;
            if(300-left>worst)worst=300-left;
        }
    }
    public static void Run(){
        var clock=Stopwatch.StartNew();
        for(int first=1;first<1000000;first+=200000){
            long pairs=0,steps=0;
            int worst=0;
            object sync=new object();
            Parallel.For(0,512,new ParallelOptions{MaxDegreeOfParallelism=6},bucket=>{
                long n=0,s=0;int max=0;
                for(int M=first+bucket*2;M<first+200000;M+=1024){
                    for(int d=3;d*d<=M;d+=2){
                        if(M%d!=0)continue;
                        candidates(M,d,ref n,ref s,ref max);
                        if(d*d!=M)candidates(M,M/d,ref n,ref s,ref max);
                    }
                }
                lock(sync){pairs+=n;steps+=s;worst=Math.Max(worst,max);}
            });
            Console.WriteLine("control {0} {1} {2} {3} {4}",first+199999,pairs,steps,worst,clock.Elapsed.TotalSeconds);
            if(clock.Elapsed.TotalSeconds>950)break;
        }
    }
}
