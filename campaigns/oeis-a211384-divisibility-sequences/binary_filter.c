/* Find large possible moduli using the shared cofactors from gap.md.
   No term beyond high/2 is needed. All blocks have width B.
   Each retained pair gives (n, b) with L(n) < 2^b. */
#include "wide.c"
typedef struct { uint32_t left, count, ps[10]; } fact;

API uint32_t peak(const uint32_t *a,uint32_t count) {
    uint32_t b=0;
    for (uint32_t i=0;i<count;++i) if (a[i]>b) b=a[i];
    return b;
}

API int shortlist(uint32_t low,uint32_t high,uint32_t goal,
                  const uint32_t *bits,uint32_t nb,
                  const uint32_t *ps,uint32_t np,
                  fact *work,const uint32_t *const *blocks,
                  const uint32_t *lengths,uint32_t nblocks,uint32_t *out) {
    if (!low || high<low || high-low>=B || high>WIDE_BLOCKS*B ||
        nb<=((high/2+B-1)/B) || !np || ps[np-1]<46340 ||
        ps[np-1]<high/ps[np-1]) return 1;
    for (uint32_t i=0;i<=high-low;++i) {
        work[i].left=low+i;
        work[i].count=0;
    }
    for (uint32_t t=0;t<np;++t) {
        uint32_t p=ps[t];
        if (p<2 || p>60000) return 2;
        if (p>high/p) break;
        for (uint32_t m=(low+p-1)/p*p;m<=high;m+=p) {
            fact *r=work+(m-low);
            if (r->count==10 || r->left%p) return 3;
            r->ps[r->count++]=p;
            do r->left/=p; while (r->left%p==0);
        }
    }
    Z z,d;
    __gmpz_init(&z); __gmpz_init(&d);
    int err=0;
    for (int i=0;i<4;++i) out[i]=0;
    for (uint32_t n=low;n<=high;++n) {
        fact *r=work+(n-low);
        uint32_t *a=r->ps;
        if (r->left!=1) {
            if (r->count==10) {err=4;break;}
            a[r->count++]=r->left;
        }
        uint32_t count=r->count;
        int64_t s=0;
        for (uint32_t j=0;j<count;++j) {
            if (j && a[j]<=a[j-1]) {err=5;goto done;}
            uint32_t m=n/a[j];
            s+=bits[(m+B-1)/B];
            if (j) s-=bits[m/a[0]/B]-1;
        }
        if (!goal) {out[4+n-low]=(uint32_t)s;continue;}
        if (s<goal) continue;
        ++out[1];
        /* Extra deductions can only lower s. */
        for (uint32_t j=count;j-->2 && s>=goal;) {
            uint32_t m=n/a[j];
            __gmpz_set_ui(&z,1);
            for (uint32_t i=j;i-->0;) {
                if (load_term(&d,blocks,nblocks,lengths,m/a[i])) {err=6;goto done;}
                __gmpz_lcm(&z,&z,&d);
            }
            uint32_t len=(uint32_t)__gmpz_sizeinbase(&z,2);
            if (len<bits[m/a[0]/B]) {err=7;goto done;}
            s-=len-bits[m/a[0]/B];
        }
        if (s<=0 || s>1000000) {err=8;break;}
        if (s>out[2]) {out[2]=(uint32_t)s; out[3]=n;}
        if (s>=goal) {
            out[4+2*out[0]]=n;
            out[5+2*out[0]++]=(uint32_t)s;
        }
    }
done:
    __gmpz_clear(&d); __gmpz_clear(&z);
    return err;
}
