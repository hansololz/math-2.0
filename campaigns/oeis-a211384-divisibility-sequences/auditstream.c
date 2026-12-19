/* Independent factorization and recurrence for the extension. All inputs
   are positive. Use only GMP declarations and constants from wide.c. */
#include "wide.c"

typedef struct {uint32_t rem,nf,p[10];} factors;
void __gmpz_fdiv_r(Z*,const Z*,const Z*);

#ifdef LONG_SCREEN
#define DIGITS 1280
#else
#define DIGITS 1024
#endif
API uint32_t filter_digits(void) { return DIGITS; }

/* With at most 1280 base-2^32 digits and weights below 2^20,
   the unsigned sum is strictly below 2^63. The weights are powers
   of 2^32 modulo m, one row for each test, computed by auditstream.py. */
static uint32_t residue(const uint32_t *x,uint32_t n,const uint32_t *weights,
                        uint32_t index,uint32_t m) {
    const uint32_t *w=weights+DIGITS*index;
    uint64_t sum=0;
    for (uint32_t i=0;i<n;++i) sum+=(uint64_t)x[i]*w[i];
    return (uint32_t)(sum%m);
}

/* Fast necessary conditions only. Return 1 for a full Python check.
   If a prime p<=1024 divides x=p^k, k>=2, p^2 divides x. Otherwise the base
   exceeds 1024 and a prime exponent e satisfies 10e < bit length.
   filters[e] has up to seven pairs (ell,(ell-1)/e), ell prime. */
API int filter_index(const unsigned char *bytes,size_t len,const uint32_t *small,
                     uint32_t nsmall,const uint32_t *filters,uint32_t rows,
                     const uint32_t *weights) {
    if (!len || len>4*DIGITS) return 1;
    uint32_t x[DIGITS],bits=(uint32_t)(8*len),n=(uint32_t)((len+3)/4);
    x[n-1]=0;
    for (size_t i=0;i<len;++i) ((unsigned char*)x)[i]=bytes[i];
    for (uint32_t i=0;i<nsmall;++i) {
        uint32_t p=small[i];
        uint32_t u=residue(x,n,weights,i,p*p);
        if (u%p==0) return u==0;
    }
    for (uint32_t i=0;i<rows;++i) {
        const uint32_t *r=filters+i*15;
        if (10*r[0]>=bits) return 0;
        int ruled=0;
        for (uint32_t j=1;j<=13 && r[j];j+=2) {
            uint32_t ell=r[j],k=r[j+1];
            uint64_t u=residue(x,n,weights,nsmall+7*i+j/2,ell),v=1;
            if (!u) continue;
            while (k) {
                if (k&1) v=(v*u)%ell;
                u=(u*u)%ell;
                k>>=1;
            }
            if (v!=1) {ruled=1;break;}
        }
        if (!ruled) return 1;
    }
    return 1; /* no sentinel for this size */
}

static int cofactor(Z *a,uint32_t n,const void *const *view,
                    const uint32_t *sz,uint32_t count) {
    if (!n) return 1;
    uint32_t b=(n-1)/100000,i=n-1-b*100000;
    if (b>=count || view[b]==0 || sz[b]<400004) return 2;
    const uint32_t *f=view[b];
    if (f[i]<400004 || f[i]>=f[i+1] || f[i+1]>sz[b]) return 3;
    __gmpz_import(a,f[i+1]-f[i],-1,1,0,0,(const unsigned char*)f+f[i]);
    return __gmpz_cmp_ui(a,0)<=0;
}

/* events[]: prime count, prime squares, index of minimum composite
   increment, records, then all prime and prime-square indices. */
API int review(uint32_t index,const void *const *view,const uint32_t *sz,
               uint32_t count,const uint32_t *ps,uint32_t np,factors *work,
               const void *seed,size_t seed_len,uint32_t *raw,size_t capacity,
               uint32_t *events) {
    if (index<1 || index>=WIDE_BLOCKS || capacity<=400004 || !seed_len) return 1;
    uint32_t start=index*100000,hi=start+100000;
    if (!np || ps[0]!=2 || ps[np-1]<23174 || ps[np-1]<hi/ps[np-1]) return 2;
    for (uint32_t i=0;i<100000;++i) {
        work[i].rem=start+i+1;
        work[i].nf=0;
    }
    /* Enumerate each factor once in the segment. */
    for (uint32_t t=0;t<np;++t) {
        uint32_t p=ps[t];
        if (p<2 || (t && p<=ps[t-1])) return 3;
        if (p>hi/p) break;
        for (uint32_t n=(start/p+1)*p;n<=hi;n+=p) {
            factors *f=work+(n-start-1);
            if (f->nf>=10 || f->rem%p) return 4;
            f->p[f->nf++]=p;
            do f->rem/=p; while (f->rem%p==0);
        }
    }
    Z x,mod,t,step,least;
    __gmpz_init(&x); __gmpz_init(&mod); __gmpz_init(&t);
    __gmpz_init(&step); __gmpz_init(&least);
    __gmpz_import(&x,seed_len,-1,1,0,0,seed);
    uint32_t bad=0,u=0,v=0,least_i=0,reset=0,pos=400004;
    for (uint32_t i=0;i<100000;++i) {
        uint32_t n=start+i+1;
        factors *f=work+i;
        if (f->rem>1) {
            if (f->nf>=10) {bad=5; break;}
            f->p[f->nf++]=f->rem;
        }
        if (!f->nf) {bad=6; break;}
        if (f->nf==1 && f->p[0]==n) {
            events[4+u+v]=n;
            ++u;
            __gmpz_add_ui(&x,&x,1);
        } else {
            if (f->nf==1 && f->p[0]==n/f->p[0]) {
                events[4+u+v]=n;
                ++v;
            }
            /* Reverse order, native lcm and a floor remainder. */
            for (uint32_t j=f->nf;j>0;--j) {
                uint32_t p=f->p[j-1];
                if (n%p || cofactor(&t,n/p,view,sz,count)) {bad=7;goto done;}
                if (j==f->nf) __gmpz_set(&mod,&t);
                else __gmpz_lcm(&mod,&t,&mod);
            }
            if (__gmpz_cmp(&mod,&x)>0) ++reset;
            __gmpz_fdiv_r(&t,&x,&mod);
            __gmpz_sub(&step,&mod,&t);
            if (__gmpz_cmp_ui(&step,1)<=0) {bad=8;break;}
            if (!least_i || __gmpz_cmp(&least,&step)>0) {
                least_i=n;
                __gmpz_set(&least,&step);
            }
            __gmpz_add(&x,&x,&step);
        }
        raw[i]=pos;
        if ((__gmpz_sizeinbase(&x,2)+7)/8>capacity-pos) {bad=9;break;}
        size_t len=0;
        __gmpz_export((char*)raw+pos,&len,-1,1,0,0,&x);
        if (!len || len>capacity-pos) {bad=10;break;}
        pos+=(uint32_t)len;
    }
    raw[100000]=pos;
    events[0]=u;events[1]=v;events[2]=least_i;events[3]=reset;
done:
    __gmpz_clear(&x); __gmpz_clear(&mod); __gmpz_clear(&t);
    __gmpz_clear(&step); __gmpz_clear(&least);
    return (int)bad;
}
