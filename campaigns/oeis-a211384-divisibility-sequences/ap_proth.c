/* Win64 GMP. Direct base-three test and an optional extra order factor.
   The caller checks t-1 divisible by D*r and (D*r)^2>t.
   For the large intervals r=1, and this only checks the GPU witnesses. */
#include <stdint.h>
#include <stddef.h>
typedef struct { int alloc, size; void *limbs; } Z;
void __gmpz_init(Z*);
void __gmpz_clear(Z*);
void __gmpz_set_ui(Z*,unsigned long);
void __gmpz_import(Z*,size_t,int,size_t,int,size_t,const void*);
void __gmpz_sub_ui(Z*,const Z*,unsigned long);
void __gmpz_powm(Z*,const Z*,const Z*,const Z*);
void __gmpz_gcd(Z*,const Z*,const Z*);
void __gmpz_divexact_ui(Z*,const Z*,unsigned long);
int __gmpz_cmp_ui(const Z*,unsigned long);
int __gmpz_cmp(const Z*,const Z*);

__declspec(dllexport) unsigned proth_test(const uint8_t *data, unsigned width,
                   unsigned count,unsigned r,uint8_t *flags) {
    Z t,x,e,y,b;
    __gmpz_init(&t);
    __gmpz_init(&x);
    __gmpz_init(&e);
    __gmpz_init(&y);
    __gmpz_init(&b);
    __gmpz_set_ui(&b,3);
    unsigned passed=0;
    for(unsigned i=0;i<count;i++){
        flags[i]=0;
        __gmpz_import(&t,width,-1,1,0,0,data+(size_t)i*width);
        __gmpz_sub_ui(&x,&t,1);
        __gmpz_divexact_ui(&e,&x,2);
        __gmpz_powm(&y,&b,&e,&t);
        if(__gmpz_cmp(&y,&x)) continue;
        if(r>1){
            __gmpz_divexact_ui(&e,&x,r);
            __gmpz_powm(&y,&b,&e,&t);
            __gmpz_sub_ui(&y,&y,1);
            __gmpz_gcd(&e,&y,&t);
            if(__gmpz_cmp_ui(&e,1)) continue;
        }
        flags[i]=1;
        passed++;
    }
    __gmpz_clear(&t);
    __gmpz_clear(&x);
    __gmpz_clear(&e);
    __gmpz_clear(&y);
    __gmpz_clear(&b);
    return passed;
}
