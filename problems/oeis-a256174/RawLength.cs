// Direct raw continuants for B=285. Independent of the normalized pair code.
// Only odd loss bounds, so every required exponent is even.
using System;
using System.Diagnostics;
using System.Numerics;

public sealed class RawLength {
    const long N=81510;
    const int Width=6, Stride=24;
    int p,pp,loss,sign,s,k,E,sec,B,depth;
    Stopwatch clock=Stopwatch.StartNew();
    long count;
    int[] word=new int[64],precision=new int[64],residue=new int[64];
    long[] carry=new long[64];
    int[] value=new int[64*Stride],pow=new int[Width+1];
    int[] order=new int[64],unit,step;

    // U[0]=1, U[1]=r1+sign*N, U[j]=rj U[j-1]+N^2 U[j-2].
    // Fill only as many radix-B limbs as are actually read in this branch.
    void Supply(int j,int n){
        if(precision[j]>=n)return;
        if(j>=2){Supply(j-1,n);Supply(j-2,n);}
        for(int i=precision[j];i<n;i++){
            int pos=j*Stride+i;
            long v=carry[j];
            if(j>=2)v+=word[j]*(long)value[pos-Stride]+N*N*value[pos-2*Stride];
            int r=(int)(v%B);
            if(r<0)r+=B;
            value[pos]=r;
            carry[j]=(v-r)/B;
        }
        precision[j]=n;
    }
    void Push(int j,int r) {
        word[j]=r;
        precision[j]=0;
        carry[j]=j==1?r+sign*N:0;
    }
    int Read(int j) {
        int q=order[j],limb=q/Width;
        Supply(j,limb+1);
        int t=value[j*Stride+limb];
        int d=pow[q%Width];
        if(t%d!=0)throw new Exception("bad lower digits");
        return t/d%pp;
    }
    void Visit(int j,int a,int b,int e) {
        if((++count&1048575)==0&&clock.Elapsed.TotalSeconds>sec)
            throw new TimeoutException("incomplete");
        if(j>depth)depth=j;
        if(j>=k-1||j>=60)throw new Exception("prefix still open "+j);
        int first=1,inc=1;
        if(order[j+1]>0){
            int u=residue[j]=Read(j);
            int v=j==0?(int)((N*sign%pp+pp)%pp):order[j]==0?0:
                (int)((N/p)*(N/p)*residue[j-1]%pp);
            first=unit[u*pp+v];
            if(first==0)return;
            inc=step[u*pp+v];
        }
        int z=a-b,limit=s-a-(k-j-1)/2;
        for(int r=first;r<=limit;r+=inc) {
            int h=z+r,g=e+h*h*h-z*z*z;
            if(g+Math.Abs(h*h*h)>E)break;
            Push(j+1,r);
            Visit(j+1,b,a+r,g);
        }
    }
    void Setup(){
        pp=p*p;pow[0]=1;
        for(int i=1;i<=Width;i++)pow[i]=pow[i-1]*p;
        B=pow[Width];
        if(B<=N+285||(N*N+286)*B>=long.MaxValue)throw new Exception("radix");
        for(int j=0;j<64;j++)order[j]=Math.Max(0,2*j+1-loss);
        unit=new int[pp*pp];step=new int[pp*pp];
        for(int x=0;x<pp;x++)for(int r=1;r<=pp;r++) {
            int i=x*pp+(pp-x*r%pp)%pp;
            if(unit[i]==0) {
                unit[i]=r;
                step[i]=x==0?1:x%p==0?p:pp;
            }else if((r-unit[i])%step[i]!=0)throw new Exception("progression");
        }
        for(int x=0;x<pp;x++)for(int y=0;y<pp;y++){
            int i=x*pp+y;
            if(unit[i]>0&&((unit[i]*x+y)%pp!=0||x*step[i]%pp!=0))
                throw new Exception("incorrect progression");
        }
        precision[0]=0;carry[0]=1;
    }
    void Control(){
        Random rng=new Random(81510+sign*p);
        for(int rep=0;rep<100;rep++) {
            BigInteger x=1,y=N*sign;
            for(int j=1;j<=48;j++){
                int r=rng.Next(1,285);
                BigInteger t=r*x+y;
                y=N*N*x;x=t;
                Push(j,r);
                int n=1+rng.Next(Stride);
                Supply(j,n);
                BigInteger u=0;
                for(int i=n-1;i>=0;i--)u=u*B+value[j*Stride+i];
                if((u-x)%BigInteger.Pow(B,n)!=0)throw new Exception("raw control");
            }
        }
    }
    public void Run(string table,int seconds) {
        sec=seconds;
        foreach(string row in table.Split(';')){
            int[] a=Array.ConvertAll(row.Split(','),int.Parse);
            p=a[0];sign=a[1];loss=a[2];s=a[3];k=a[4];E=a[5];
            if(a.Length!=6||(p!=11&&p!=13&&p!=19)||Math.Abs(sign)!=1||
                loss<=0||loss%2==0||s>=285||k<4||E<=0)throw new Exception("row");
            Setup();Control();
            count=0;depth=0;
            Visit(0,0,0,0);
            Console.WriteLine("raw {0} checked {1} depth {2} elapsed {3:F2}",row,count,depth,clock.Elapsed.TotalSeconds);
        }
        Console.WriteLine("Raw length checks complete");
    }
}
