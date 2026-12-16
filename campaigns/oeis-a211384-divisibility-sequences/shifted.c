/* Additional audit of the prime-power premise before any index filter.
   Use the exact GMP import declarations and checks in wide.c. */
#include "wide.c"

/* With m the term index, record m+1 when A(m)+1 is a perfect power.
   Ignore m+1 beyond the requested upper endpoint. */
API int shifted(uint32_t idx, const uint32_t *buf, uint32_t bytes,
                uint32_t stop, uint32_t *hits) {
    if (idx>=20000 || bytes<4*(B+1) || buf[0]!=4*(B+1) || buf[B]!=bytes)
        return 1;
    Z x;
    __gmpz_init(&x);
    uint32_t count=0;
    for (uint32_t j=0;j<B;++j) {
        uint32_t n=idx*B+j+2;
        if (n>stop) break;
        uint32_t l=buf[j],r=buf[j+1];
        if (r<=l || r>bytes) {__gmpz_clear(&x);return 2;}
        __gmpz_import(&x,r-l,-1,1,0,0,(const uint8_t*)buf+l);
        if (x.size<=0) {__gmpz_clear(&x);return 3;}
        __gmpz_add_ui(&x,&x,1);
        if (__gmpz_perfect_power_p(&x)) hits[++count]=n;
    }
    __gmpz_clear(&x);
    hits[0]=count;
    return 0;
}
