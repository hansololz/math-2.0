/* Second modulus upper bound, shared GMP ABI and import code. Use
   binary_filter.shortlist(goal=0) to populate one segmented factor table.
   Its entire coarse exponent array is checked against the GPU digests.
   This pass visits longer intersections from rank three upwards. */
#include "auditstream.c"

API int cascade(uint32_t start, uint32_t count, const factors *fs,
                const uint32_t *coarse, const uint32_t *bits,
                const void *const *view, const uint32_t *sz, uint32_t nb,
                uint32_t threshold, uint32_t *out) {
    if (!count || count>B || start<1074000000u || start>(WIDE_BLOCKS-1)*B ||
        !threshold || nb<2148) return 1;
    Z acc,y,h;
    __gmpz_init(&acc); __gmpz_init(&y); __gmpz_init(&h);
    uint32_t initial=0,final=0;
    int err=0;
    for (uint32_t i=0;i<count;i++) {
        if (coarse[i]<threshold) continue;
        initial++;
        const factors *f=fs+i;
        uint32_t n=start+i+1;
        if (!f->nf || f->nf>10) {err=2;break;}
        int64_t b=coarse[i];
        for (uint32_t j=2;j<f->nf && b>=threshold;++j) {
            uint32_t m=n/f->p[j], a=m/f->p[0];
            if (cofactor(&acc,a,view,sz,nb)) {err=3; goto done;}
            for (uint32_t k=1;k<j;k++) {
                uint32_t d=m/f->p[k];
                if (d*f->p[k]!=m || cofactor(&y,d,view,sz,nb)) {err=4; goto done;}
                __gmpz_gcd(&h,&y,&acc);
                __gmpz_divexact(&y,&y,&h);
                __gmpz_mul(&acc,&acc,&y);
            }
            int64_t extra=(int64_t)__gmpz_sizeinbase(&acc,2)-bits[a/B];
            if (extra<0 || extra>=b) {err=5; goto done;}
            b-=extra;
        }
        if (b>=threshold) {
            out[2+final*2]=n;
            out[3+final*2]=(uint32_t)b;
            ++final;
        }
    }
done:
    __gmpz_clear(&acc); __gmpz_clear(&y); __gmpz_clear(&h);
    out[0]=initial; out[1]=final;
    return err;
}
