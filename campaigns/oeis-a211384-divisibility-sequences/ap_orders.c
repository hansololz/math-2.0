/* Win64 GMP. Evaluate the order tests directly for a progression.
   The caller proves divisibility by all three primes before calling.
   flags[i] is zero for discarded positions, one for positions to test. */
#include <stdint.h>
#include <stddef.h>

typedef struct { int alloc, size; void *limbs; } Z;
void __gmpz_init(Z*);
void __gmpz_clear(Z*);
void __gmpz_set_ui(Z*,unsigned long);
void __gmpz_import(Z*,size_t,int,size_t,int,size_t,const void*);
void __gmpz_addmul_ui(Z*,const Z*,unsigned long);
void __gmpz_sub_ui(Z*,const Z*,unsigned long);
void __gmpz_powm(Z*,const Z*,const Z*,const Z*);
void __gmpz_gcd(Z*,const Z*,const Z*);
void __gmpz_divexact(Z*,const Z*,const Z*);
int __gmpz_cmp_ui(const Z*,unsigned long);

__declspec(dllexport) unsigned check_orders(const uint8_t *params,
                                            uint8_t *flags, unsigned n) {
    Z p[5],a,b,c,base;
    for (int i=0;i<5;i++){
        __gmpz_init(p+i);
        __gmpz_import(p+i,16,-1,1,0,0,params+16*i);
    }
    __gmpz_init(&a);
    __gmpz_init(&b);
    __gmpz_init(&c);
    __gmpz_init(&base);
    __gmpz_set_ui(&base,2);
    unsigned prev=0,passed=0;
    for(unsigned i=0;i<n;i++) {
        if (!flags[i]) continue;
        flags[i]=0;
        __gmpz_addmul_ui(p,p+1,i-prev);
        prev=i;
        __gmpz_sub_ui(&a,p,1);
        __gmpz_powm(&c,&base,&a,p);
        if (__gmpz_cmp_ui(&c,1)) continue;
        int ok=1;
        for(int j=2;j<5;j++){
            __gmpz_divexact(&b,&a,p+j);
            __gmpz_powm(&c,&base,&b,p);
            __gmpz_sub_ui(&c,&c,1);
            __gmpz_gcd(&c,&c,p);
            if (__gmpz_cmp_ui(&c,1)) {ok=0; break;}
        }
        flags[i]=(uint8_t)ok;
        passed+=(unsigned)ok;
    }
    for (int i=0;i<5;i++) __gmpz_clear(p+i);
    __gmpz_clear(&base);
    __gmpz_clear(&a);
    __gmpz_clear(&b);
    __gmpz_clear(&c);
    return passed;
}
