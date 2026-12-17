/* Exhaustive interval check without a support search. Reuse only the
   local GMP ABI and binary table reader from wide.c for arithmetic. */
#include "wide.c"

typedef struct {
    uint32_t left, count, primes[10];
} entry;

/* Return zero on success. Write all indices needing a refinement and
   the largest refined exponent estimate, to compare with gap_bound.py. */
API int interval(uint32_t low, uint32_t high, uint32_t goal,
                 const uint32_t *bits, size_t nbits,
                 const uint32_t *ps, size_t np,
                 entry *work, const uint32_t *const *blocks,
                 const uint32_t *lengths, uint32_t *out) {
    if (!low || high<low || high-low>=B || high>1005740962u ||
        nbits<=((high/2+B-1)/B) || !np) return 1;
    if (high>451853158u && (ps[np-1]<31713 || low<=502900000u)) return 9;
    for (uint32_t i=0;i<=high-low;++i) {
        work[i].left=low+i;
        work[i].count=0;
    }
    for (size_t t=0;t<np;++t) {
        uint32_t p=ps[t];
        if (p<2 || p>32500) return 2;
        if (p>high/p) break;
        uint32_t first=(low+p-1)/p*p;
        for (uint32_t m=first;m<=high;m+=p) {
            entry *r=work+(m-low);
            if (r->count==10 || r->left%p) return 3;
            r->primes[r->count++]=p;
            do r->left/=p; while (r->left%p==0);
        }
    }
    Z z,d;
    __gmpz_init(&z);
    __gmpz_init(&d);
    int err=0;
    out[0]=out[1]=out[2]=0;
    for (uint32_t n=low;n<=high;++n) {
        entry *r=work+(n-low);
        uint32_t *a=r->primes;
        if (r->left!=1) {
            if (r->count==10) {err=4; break;}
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
        if (s<goal) continue;
        out[3+out[0]++]=n;
        /* Use every intersection, in reverse order to the Python run. */
        for (uint32_t j=count;j-->2;) {
            uint32_t m=n/a[j];
            __gmpz_set_ui(&z,1);
            for (uint32_t i=j;i-->0;) {
                uint32_t cap=high>451853158u ? 1006 : 500;
                if (load_term(&d,blocks,cap,lengths,m/a[i])) {err=6;goto done;}
                __gmpz_lcm(&z,&z,&d);
            }
            uint32_t len=(uint32_t)__gmpz_sizeinbase(&z,2);
            if (len<bits[m/a[0]/B]) {err=7;goto done;}
            s-=len-bits[m/a[0]/B];
        }
        if (s<=0 || s>1000000) {err=8;break;}
        if ((uint32_t)s>out[1]) {out[1]=(uint32_t)s; out[2]=n;}
    }
done:
    __gmpz_clear(&d);
    __gmpz_clear(&z);
    return err;
}
