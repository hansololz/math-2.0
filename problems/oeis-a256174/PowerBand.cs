// Independent integer check for the large-subtotal part of power-check.md.
// Build with checked arithmetic. Inputs and output blocks are validated by the launcher.
using System;
using System.Collections.Generic;
using System.Numerics;
using System.Diagnostics;

public sealed class PowerBand {
    readonly int maximum;
    readonly long cut;
    readonly int[] prime;
    readonly byte[][] squares;
    readonly Stopwatch timer = Stopwatch.StartNew();
    readonly int seconds;
    long pairs, inBand, lastStage, maxD, nPlain, gaps, wide;

    public PowerBand(int m, long threshold, int sec) {
        if (m<1 || m>3500 || threshold<2L*m*m || threshold>40000000)
            throw new ArgumentOutOfRangeException();
        maximum=m;
        cut=threshold;
        seconds=sec;
        int limit=3*m*m;
        prime=new int[limit+1];
        for (int p=2;p<=limit;p++) {
            if (prime[p]!=0) continue;
            for (int z=p;z<=limit;z+=p) prime[z]=p;
        }
        int[] moduli={64*9*5*7*11,13*17*19*23,29*31*37,41*43*47,
                      53*59*61,67*71,73*79,83*89,97*101,103*107,
                      109*113,127*131,137*139,149*151};
        squares=new byte[moduli.Length][];
        for (int i=0;i<moduli.Length;i++){
            int m0=moduli[i];
            squares[i]=new byte[m0];
            for (long j=0;j<m0;j++) squares[i][(j*j)%m0]=1;
        }
    }

    static bool Square(BigInteger z) {
        if (z.Sign<0) return false;
        if (z<2) return true;
        BigInteger a=BigInteger.One << (4*z.ToByteArray().Length);
        while (true) {
            BigInteger b=(a+z/a)/2;
            if (b>=a) return a*a==z;
            a=b;
        }
    }

    bool CheckSquare(long s, long x, long y) {
        for(int i=0;i<squares.Length;i++){
            long m=squares[i].Length;
            long a=s%m,b=x%m,c=y%m;
            long u=b*c%m, v=(a-b)*(a-c)%m;
            long e=(2*u-a*a)%m;
            long z=u*(u*((b-c)*(b-c)%m)+4*e*v)%m;
            if(squares[i][z<0 ? z+m:z]==0) return false;
        }
        lastStage++;
        BigInteger U=(BigInteger)x*y;
        BigInteger E=2*U-(BigInteger)s*s;
        return Square(U*(U*(x-y)*(x-y)+4*E*(s-x)*(s-y)));
    }

    static long Root(long t) {
        if(t<=0) return 0;
        long r=(long)Math.Sqrt(t);
        while(r*r>t) r--;
        while((r+1)*(r+1)<=t) r++;
        return r;
    }

    static long BigRoot(decimal t) {
        if(t<=0) return 0;
        long r=(long)Math.Sqrt((double)t);
        while((decimal)r*r>t) r--;
        while((decimal)(r+1)*(r+1)<=t) r++;
        return r;
    }

    const long SMALL=1073741824;
    const long MEDIUM=1L<<46;
    static long FullRoot(BigInteger t) {
        if(t.Sign<=0) return 0;
        long r=(long)Math.Sqrt((double)t);
        while((BigInteger)r*r>t) r--;
        while((BigInteger)(r+1)*(r+1)<=t) r++;
        return r;
    }
    void Test(long s,long x,long y,long L) {
        if(s<=cut || s>=L || x>=s || y>=s || 2*x<s || 2*y<s || x==y) return;
        long rad=Math.Abs(x-y)/2;
        if (s<=SMALL) {
            long e=2*x*y-s*s;
            if(e==0 || Math.Abs(e)>rad) return;
        } else if(s<=MEDIUM) {
            decimal e=2m*x*y-(decimal)s*s;
            if(e==0 || Math.Abs(e)>rad) return;
        } else {
            BigInteger e=2*(BigInteger)x*y-(BigInteger)s*s;
            if(e.IsZero || BigInteger.Abs(e)>rad) return;
        }
        inBand++;
        if(CheckSquare(s,x,y)) throw new ArithmeticException("square "+s+" "+x+" "+y);
    }

    // Positions in [a,x,y,b] are numbered from zero.
    // For equal parity s is fixed. For the other cases complete a square.
    void Pair(int m,long D,int i,long A,int j,long B) {
        pairs++;
        if(D>maxD) maxD=D;
        long L=m*D;
        if (A<=0 || B<=0 || A>=L || B>=L || L<=cut)
            throw new ArithmeticException("bad seed");
        if (j<i) {int k=i; i=j; j=k; long t=A; A=B; B=t;}
        if (i==2 || (i==1 && j==3)) {
            int ii=3-j; j=3-i; i=ii;
            long t=A; A=B; B=t;
        }
        long rad=Math.Abs(A-B)/2;
        bool small=L<=SMALL;
        if(!small) wide++;
        // Above MEDIUM, J > 1 so the positions must be adjacent.
        if(L>MEDIUM && j!=i+1) throw new ArithmeticException("nonadjacent");
        if (i==0 && j==2) {
            long s=A+B;
            if(s<=cut || s>=L || A>B) return;
            long x=small ? (s*s+B)/(2*B) :
                (long)Decimal.Floor(((decimal)s*s+B)/(2*B));
            if ((decimal)x*(2*B)>(decimal)s*s+B ||
                (decimal)(x+1)*(2*B)<=(decimal)s*s+B) throw new ArithmeticException("division");
            Test(s,x,B,L);
        } else if(i==0 && j==3) {
            long h=small ? Root(A*A+B*B+rad) :
                BigRoot((decimal)A*A+(decimal)B*B+rad);
            long s=A+B+h;
            Test(s,s-B,s-A,L);
        } else if(i==1 && j==2) {
            long s=small ? Root(2*A*B+rad) : L<=MEDIUM ?
                BigRoot(2m*A*B+rad) : FullRoot(2*(BigInteger)A*B+rad);
            Test(s,A,B,L);
        } else if(i==0 && j==1) {
            // a=A, x=B, b=s-x in [1,x], E=x(x-2a)-b^2.
            // Necessarily a<=x and |E|<=x/2.
            if(2*A>B || 2*B<=cut) return;
            long hi,lo;
            if(small){
                long t=B*(B-2*A);
                hi=Root(t+B/2);
                lo=Root(t-B/2-1)+1;
            } else if(L<=MEDIUM) {
                decimal t=(decimal)B*(B-2*A);
                hi=BigRoot(t+B/2);
                lo=BigRoot(t-B/2-1)+1;
            } else {
                BigInteger t=(BigInteger)B*(B-2*A);
                hi=FullRoot(t+B/2);
                lo=FullRoot(t-B/2-1)+1;
            }
            lo=Math.Max(lo,cut-B+1);
            hi=Math.Min(hi,L-B-1);
            if(hi>=lo) gaps+=hi-lo+1;
            for(long b=lo;b<=hi;b++) Test(B+b,B,B+b-A,L);
        } else throw new ArithmeticException("placement");
    }

    static int Top(int i,int bound) {
        return (i==0 || i==3) ? (bound-1)/2 : bound-1;
    }
    static int Shift(int i,int m) {
        return i==0 ? -m : (i==3 ? m:0);
    }
    static long Inverse(long x,long k) {
        long a=k,b=(x%k+k)%k,u=0,v=1;
        while(b>0) {
            long q=a/b;
            long r=a-q*b; a=b; b=r;
            r=u-q*v; u=v; v=r;
        }
        if(a!=1 || (u*x-1)%k!=0) throw new ArithmeticException("inverse");
        return u;
    }

    void Seed(int m,int i,int a,int j,int b,int R) {
        int n=Math.Abs(R);
        if(n==0) throw new ArithmeticException("zero projection");
        long threshold=cut/m;
        while(n>threshold) {
            int p=prime[n],k=1;
            do {
                n/=p;
                k*=p;
                if(k>threshold && m%p!=0) {
                    nPlain++;
                    Pair(m,k,i,(long)a*k,j,(long)b*k);
                }
            } while(n%p==0);
        }
    }
    void Higher(int m,int i,int a,int h) {
        int n=Math.Abs(h);
        while(n>1) {
            int p=prime[n],J=1;
            do { n/=p; J*=p; } while(n%p==0);
            if(m%p==0) continue;
            for (long k=p;k<=3*m*m;k*=p) {
                long D=k*J;
                if(m*D<=cut) continue;
                long t=-(long)m*m*Inverse(h/J,k)%k;
                for(int j=i-1;j<=i+1;j+=2){
                    if(j<0 || j>3) continue;
                    long b0=((t-Shift(j,m*J))%k+k)%k;
                    if (b0%p==0) throw new ArithmeticException("nonunit");
                    int end=Top(j,m*J);
                    for(long b=b0;b<=end;b+=k)
                        Pair(m,D,i,a*D,j,b*k);
                }
            }
        }
    }

    public void Run(int first) {
        if(first<1 || first>maximum) throw new ArgumentOutOfRangeException();
        const long z=900000000000000;
        if(FullRoot((BigInteger)z*z-1)!=z-1 || FullRoot((BigInteger)z*z)!=z ||
           FullRoot((BigInteger)z*z+2*z)!=z || FullRoot(-1)!=0)
            throw new ArithmeticException("full root");
        if (!CheckSquare(7,5,5) || !CheckSquare(117,91,75) ||
            !CheckSquare(1160,1025,656) || CheckSquare(117,91,76) ||
            !CheckSquare(11600000000,10250000000,6560000000))
            throw new ArithmeticException("controls");
        lastStage=0;
        Console.WriteLine("PowerBand control squares passed");
        for (int m=first;m<=maximum;m++) {
            for (int i=0;i<4;i++){
                int upper=Top(i,m);
                for(int a=1;a<=upper;a++) {
                    if ((a&63)==1 && timer.Elapsed.TotalSeconds>seconds)
                        throw new TimeoutException("unsolved from m="+m);
                    int h=a+Shift(i,m);
                    for(int j=i+1;j<4;j++){
                        int max=Top(j,m);
                        int baseTerm=h*Shift(j,m)+(j==i+1 ? m*m:0);
                        for(int b=1;b<=max;b++)
                            Seed(m,i,a,j,b,h*b+baseTerm);
                    }
                    Higher(m,i,a,h);
                }
            }
            if(m%25==0 || m==maximum) Console.WriteLine(
                "through {0} pairs {1} J1 {2} wide {3} probes {4} band {5} exact {6} maxD {7} sec {8:F2}",
                m,pairs,nPlain,wide,gaps,inBand,lastStage,maxD,timer.Elapsed.TotalSeconds);
        }
        if(first==1 && cut==20000 && maximum==100 &&
           (pairs!=1717540 || maxD!=3307949)) throw new ArithmeticException("control counts");
        Console.WriteLine("Completed PowerBand {0} {1} cut {2}",first,maximum,cut);
    }
}
