/* Turn a preorder split tree into explicit arithmetic-progression witnesses.
   Freestanding, sequential, using the reviewed campaign board masks.
   This discovers data. Soundness depends only on the Lean checker. */
#include "../search.c"

static const B *src;
static unsigned *tok,*endpos;
static int ad[L],dd[L],length,at;
static int has(const Bits *b,int q){
  return (b->w[q/64]>>(q%64))&1;
}
static int valid_unit(State *s,int *point){
  /* Respect the original preference: first empty row precedes any singleton. */
  int one=-1;
  for(int k=0;k<K;k++)for(U v=s->open[k];v;v&=v-1){
    int j=64*k+__builtin_ctzll(v);
    U b0=row[j].w[0]&s->free.w[0];
    U b1=row[j].w[1]&s->free.w[1];
    U b2=row[j].w[2]&s->free.w[2];
    U b3=row[j].w[3]&s->free.w[3];
    if(!(b0|b1|b2|b3)){*point=255;return j;}
    if(one<0 && __builtin_popcountll(b0)+__builtin_popcountll(b1)+
                __builtin_popcountll(b2)+__builtin_popcountll(b3)==1){
      one=j;
      *point=b0?__builtin_ctzll(b0):b1?64+__builtin_ctzll(b1):b2?128+__builtin_ctzll(b2):192+__builtin_ctzll(b3);
    }
  }
  return one;
}
static int process(State *s,int depth){
  if(at>=length||depth>=96)return 1;
  if(depth>longest)longest=depth;
  int i=at++,p=src[i],error;
  if(p<218){
    if(!has(&s->free,p))return 2;
    tok[i]=p;
    State child;
    for(int j=0;j<4;j++){child.red.w[j]=s->red.w[j];child.free.w[j]=s->free.w[j];}
    for(int j=0;j<K;j++)child.open[j]=s->open[j];
    mark(&child,p);
    if((error=process(&child,depth+1)))return error;
    del(&s->free,p);
    if((error=process(s,depth+1)))return error;
  }else{
    int q=-1;
    int j=valid_unit(s,&q);
    if(j<0||q<0)return 3;
    tok[i]=(ad[j]<<12)+(dd[j]<<8)+q;
    if(p==255){
      if(q!=255)return 4;
      nleaf++;
    }else{
      if(p!=254||q>=N||!has(&s->free,q))return 5;
      nforce++;
      mark(s,q);
      if((error=process(s,depth+1)))return error;
    }
  }
  endpos[i]=at;
  return 0;
}
__declspec(dllexport) int annotate(const B *colors,const B *input,int size,unsigned *output,unsigned *ends,int *stats){
  if(size<1||size>450000000)return -1;
  B dummy[1];
  if(solve(colors,dummy,1,stats,23,12)==-3)return -2;
  State s;
  for(int j=0;j<4;j++){s.red.w[j]=0;s.free.w[j]=0;}
  for(int j=0;j<K;j++)s.open[j]=0;
  int j=0;
  for(int d=1;d<=15;d++)for(int a=0;a+14*d<N;a++,j++){
    ad[j]=a;dd[j]=d;
    s.open[j>>6]|=1ULL<<(j&63);
  }
  for(int i=0;i<N;i++)if(colors[i]!=2)add(&s.free,i);
  for(int i=0;i<N;i++)if(colors[i]==1){
    if(!has(&s.free,i))return -3;
    mark(&s,i);
  }
  at=nleaf=nforce=longest=0;
  length=size;src=input;tok=output;endpos=ends;
  int error=process(&s,0);
  stats[0]=nleaf;stats[1]=nforce;stats[2]=longest;stats[3]=at;
  return error?error:at==size?0:6;
}

/* Low nibbles go first through the checker. Include the terminal one. */
__declspec(dllexport) int encode(const unsigned* data,int n,char *dest){
  int m=0;
  dest[m++]='1';
  for(int i=n-1;i>=0;i--){
    unsigned x=data[i];
    for(int sh=x>255?16:8;sh>=0;sh-=4){
      int d=(x>>sh)&15;
      dest[m++]=(char)(d<10?'0'+d:'a'+d-10);
    }
  }
  return m;
}
