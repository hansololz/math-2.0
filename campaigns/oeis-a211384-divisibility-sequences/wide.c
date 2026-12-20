/* Exact positive-integer operations using the local Win64 GMP ABI.
   The largest index is WIDE_BLOCKS * 100000. Allow headroom for
   one more prime stride in both uint32_t factorization loops.
   Native words for GMP's bit size and for import/export use size_t. */
#include <stdint.h>
#include <stddef.h>
typedef struct { int alloc, size; void *limbs; } Z;
#define API __declspec(dllexport)
#define B 100000u
#ifndef WIDE_BLOCKS
#define WIDE_BLOCKS 30000
#endif
#if WIDE_BLOCKS < 1 || WIDE_BLOCKS > 35865
#error "Check index capacity and prime coverage before increasing WIDE_BLOCKS"
#endif
void __gmpz_init(Z*);
void __gmpz_set_ui(Z*,unsigned long);
void __gmpz_clear(Z*);
void __gmpz_set(Z*,const Z*);
void __gmpz_import(Z*,size_t,int,size_t,int,size_t,const void*);
void *__gmpz_export(void*,size_t*,int,size_t,int,size_t,const Z*);
void __gmpz_lcm(Z*,const Z*,const Z*);
void __gmpz_gcd(Z*,const Z*,const Z*);
void __gmpz_divexact(Z*,const Z*,const Z*);
void __gmpz_mul(Z*,const Z*,const Z*);
void __gmpz_add(Z*,const Z*,const Z*);
void __gmpz_add_ui(Z*,const Z*,unsigned long);
void __gmpz_sub(Z*,const Z*,const Z*);
void __gmpz_tdiv_q(Z*,const Z*,const Z*);
void __gmpz_tdiv_r(Z*,const Z*,const Z*);
int __gmpz_cmp(const Z*,const Z*);
int __gmpz_cmp_ui(const Z*,unsigned long);
size_t __gmpz_sizeinbase(const Z*,int);

#ifdef DIRECT_LIMBS
/* Optional fast path for the direct calculation only. This build requires
   little endian, a 64-bit limb and no nails. All our calls use order -1,
   size 1 and nonempty, unsigned byte strings. The replay uses GMP's
   ordinary byte import/export and checks the entire block hash. */
extern const int __gmp_bits_per_limb;
uint64_t *__gmpz_limbs_write(Z*,ptrdiff_t);
void __gmpz_limbs_finish(Z*,ptrdiff_t);
const uint64_t *__gmpz_limbs_read(const Z*);
static void import_bytes(Z *z,size_t n,const void *buf) {
    if (__gmp_bits_per_limb!=64 || !n) __builtin_trap();
    size_t count=(n+7)/8;
    uint64_t *dst=__gmpz_limbs_write(z,count);
    dst[count-1]=0;
    __builtin_memcpy(dst,buf,n);
    __gmpz_limbs_finish(z,count);
}
static void export_bytes(void *dst,size_t *n,const Z *z) {
    *n=(__gmpz_sizeinbase(z,2)+7)/8;
    __builtin_memcpy(dst,__gmpz_limbs_read(z),*n);
}
#define __gmpz_import(z,n,o,s,e,k,b) import_bytes(z,n,b)
#define __gmpz_export(b,n,o,s,e,k,z) export_bytes(b,n,z)
#endif

static int load_term(Z *x, const uint32_t *const *blocks, uint32_t count,
                     const uint32_t *lengths, uint32_t d) {
    if (!d || (d-1)/B>=count) return 1;
    uint32_t k=(d-1)/B,j=(d-1)%B;
    const uint32_t *b=blocks[k];
    if (!b || lengths[k]<4*(B+1)) return 1;
    uint32_t l=b[j],r=b[j+1];
    if (l<4*(B+1) || r<=l || r>lengths[k]) return 1;
    __gmpz_import(x,r-l,-1,1,0,0,(const uint8_t*)b+l);
    return x->size<=0;
}

int __gmpz_perfect_power_p(const Z*);

API void sieve(uint16_t *spf,uint32_t n) {
    for (uint32_t p=2; p<=n/p; ++p)
        if (!spf[p])
            for (uint32_t m=p*p; m<=n; m+=p)
                if (!spf[m]) spf[m]=(uint16_t)p;
}

API int power_test(const uint8_t *s, size_t len) {
    Z z;
    __gmpz_init(&z);
    __gmpz_import(&z,len,-1,1,0,0,s);
    int ans=__gmpz_perfect_power_p(&z);
    __gmpz_clear(&z);
    return ans;
}

/* Each block has its own initial term, then positive differences.
   The digest of the expanded block must be checked after decoding. */
API int delta(const uint32_t *src,uint32_t len,uint32_t *out,uint32_t cap,int pack) {
    if (len<4*(B+1) || cap<4*(B+1)) return 1;
    Z prev,x,v;
    __gmpz_init(&prev); __gmpz_init(&x); __gmpz_init(&v);
    int err=0;
    out[0]=4*(B+1);
    for (uint32_t j=0; j<B; ++j) {
        uint32_t l=src[j],r=src[j+1];
        if (l<4*(B+1) || r<=l || r>len) {err=2;break;}
        __gmpz_import(&x,r-l,-1,1,0,0,(const uint8_t*)src+l);
        if (pack) {
            __gmpz_sub(&v,&x,&prev);
            __gmpz_set(&prev,&x);
        } else {
            __gmpz_add(&v,&x,&prev);
            __gmpz_set(&prev,&v);
        }
        size_t bytes=(__gmpz_sizeinbase(&v,2)+7)/8,written;
        if (v.size<=0 || bytes>cap-out[j]) {err=3;break;}
        __gmpz_export((uint8_t*)out+out[j],&written,-1,1,0,0,&v);
        if (written!=bytes) {err=4;break;}
        out[j+1]=out[j]+(uint32_t)bytes;
    }
    __gmpz_clear(&prev); __gmpz_clear(&x); __gmpz_clear(&v);
    return err;
}

/* Store the same binary format as the Python scan. On any failure discard
   the whole new block. Record unit jumps at composite indices. */
API int replay(uint32_t idx, const uint32_t *const *blocks, uint32_t count,
               const uint32_t *lengths, const uint16_t *spf, size_t spf_len,
               const uint8_t *seed, size_t seed_len,
               uint32_t *out, uint32_t capacity, uint32_t *events, int mode) {
    if (idx==0 || idx>=WIDE_BLOCKS || spf_len<=(idx+1)*B ||
        !seed_len || capacity<4*(B+1) || count<=(idx-1)/2) return 1;
    Z prev,lcm,a,b,u;
    __gmpz_init(&prev); __gmpz_init(&lcm);
    __gmpz_init(&a); __gmpz_init(&b); __gmpz_init(&u);
    __gmpz_import(&prev,seed_len,-1,1,0,0,seed);
    unsigned jumps=0, records=0, primes=0, squares=0, hits=0;
    uint32_t min_index=0;
    Z least;
    __gmpz_init(&least);
    out[0]=4*(B+1);
    int err=0;
    for (uint32_t i=0; i<B; ++i) {
        uint32_t n=idx*B+i+1;
        uint32_t p0=spf[n];
        int square=p0 && p0*p0==n;
        if (!p0) {
            ++primes;
            __gmpz_add_ui(&prev,&prev,1);
        } else {
            uint32_t m=n;
            int first=1;
            while (m>1) {
                uint32_t p=spf[m] ? spf[m] : m;
                if (p<2 || m%p) {err=2;goto end;}
                if (load_term(&a,blocks,count,lengths,n/p)) {err=3;goto end;}
                if (first) {
                    __gmpz_set(&lcm,&a); first=0;
                } else if (!mode) {
                    __gmpz_lcm(&lcm,&lcm,&a);
                } else {
                    __gmpz_gcd(&b,&lcm,&a);
                    __gmpz_divexact(&a,&a,&b);
                    __gmpz_mul(&lcm,&lcm,&a);
                }
                do {m/=p;} while (m%p==0);
            }
            if (__gmpz_cmp(&prev,&lcm)<0) records++;
            if (!mode) {
                __gmpz_tdiv_r(&b,&prev,&lcm);
                __gmpz_sub(&u,&lcm,&b);

                __gmpz_add(&prev,&prev,&u);
            } else {
                __gmpz_tdiv_q(&u,&prev,&lcm);
                __gmpz_add_ui(&u,&u,1);
                __gmpz_mul(&a,&lcm,&u);
                __gmpz_sub(&b,&a,&prev);
                if (b.size<=0 || __gmpz_cmp(&b,&lcm)>0) {err=4;goto end;}
                __gmpz_set(&u,&b);
                __gmpz_set(&prev,&a);
            }
            if (!min_index || __gmpz_cmp(&u,&least)<0) {
                min_index=n;
                __gmpz_set(&least,&u);
            }
            if (__gmpz_cmp_ui(&u,1)==0) events[8+jumps++]=n;
        }
        if (square) ++squares;
        if ((!p0 || square) && __gmpz_perfect_power_p(&prev))
            events[B+8+hits++]=n;
        size_t bytes=(__gmpz_sizeinbase(&prev,2)+7)/8, written;
        if (bytes>capacity-out[i]) {err=5;goto end;}
        __gmpz_export((uint8_t*)out+out[i],&written,-1,1,0,0,&prev);
        if (written!=bytes) {err=6;goto end;}
        out[i+1]=out[i]+(uint32_t)bytes;
    }
    events[0]=jumps;
    events[1]=records;
    events[2]=primes;
    events[3]=squares;
    events[4]=hits;
    events[5]=min_index;
    events[6]=(uint32_t)__gmpz_sizeinbase(&least,2);
end:
    __gmpz_clear(&least);
    __gmpz_clear(&prev); __gmpz_clear(&lcm);
    __gmpz_clear(&a); __gmpz_clear(&b); __gmpz_clear(&u);
    return err;
}
