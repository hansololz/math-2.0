// Explore alternative splits whose two children close by propagation alone.
// Same C code for the CPU control and NVRTC kernel. No result is trusted
// outside the separate replay and Lean proof checker.
#ifdef __CUDACC__
typedef unsigned long long U;
typedef unsigned char B;
typedef struct { U w[4]; } Bits;
enum { N=218, L=1590, K=(L+63)/64 };
typedef struct { Bits free, red; U open[K]; } State;
#define D __device__ __forceinline__
#define CTZ(a) (__ffsll(a)-1)
#define POP(a) __popcll(a)
#else
#include "search.c"
#define D static inline
#define CTZ(a) __builtin_ctzll(a)
#define POP(a) __builtin_popcountll(a)
#endif
typedef struct { Bits conflict[N][N]; Bits lines[L]; U cover[N][K]; } Tables;
typedef struct { State s; Bits options; } Task;

D void putred(State* s, int p,const Tables* db){
  for(int i=0;i<4;i++)for(U t=s->red.w[i];t;t&=t-1){
    const Bits *bad=&db->conflict[p][i*64+CTZ(t)];
    for(int k=0;k<4;k++)s->free.w[k]&=~bad->w[k];
  }
  s->red.w[p>>6]|=1ULL<<(p&63);
  s->free.w[p>>6]&=~(1ULL<<(p&63));
  for(int i=0;i<K;i++)s->open[i]&=~db->cover[p][i];
}

D int unit(const State* s,const Tables* db){
  int force=-2;
  for(int k=0;k<K;k++)for(U v=s->open[k];v;v&=v-1){
    const Bits* line=&db->lines[64*k+CTZ(v)];
    int n=0;
    for(int l=0;l<4;l++)n+=POP(line->w[l]&s->free.w[l]);
    if(n==0)return -1;
    if(n==1 && force<0){
      for(int l=0;l<4;l++){
        U t=line->w[l]&s->free.w[l];
        if(t)force=64*l+CTZ(t);
      }
    }
  }
  return force;
}

D int testboth(const Tables* db, const Task* task, int p){
  if(!(task->options.w[p>>6]&(1ULL<<(p&63))))return 0;
  int n=1;
  for(int b=0;b<2;b++){
    State s=task->s;
    if(b)putred(&s,p,db);
    else s.free.w[p>>6]&=~(1ULL<<(p&63));
    for(;;){
      int f=unit(&s,db);
      if(f==-1)break;
      if(f<0 || n>=240)return 0;
      n++;putred(&s,f,db);
    }
  }
  return n;
}
#ifdef __CUDACC__
extern "C" __global__ void both(const Tables* db,const Task* tasks,U count,B* results){
  U j=(U)blockIdx.x*blockDim.x+threadIdx.x;
  if(j<count*224)results[j]=(j%224<N)?testboth(db,&tasks[j/224],j%224):0;
}
#else
#define EXPORT __declspec(dllexport)
EXPORT void testall(const Tables* db,const Task* tasks,U count,B* results){
  for(U i=0;i<count;i++)for(int j=0;j<224;j++)results[i*224+j]=j<N?testboth(db,tasks+i,j):0;
}
static Task *tasks;
static int *meta;
static int nodes,capacity;
static void collect(State *s,int depth){
  if(failed)return;
  if(depth>218 || used>=cap){failed=1;return;}
  int p=tape[used++];int old=used-1;
  if(p==255)return;
  if(p==254){
    int f=decide_point(s);
    if(f<N || f>=N*2){failed=3;return;}
    mark(s,f-N);collect(s,depth+1);return;
  }
  if(nodes>=capacity || p>=N || !(s->free.w[p>>6]&(1ULL<<(p&63)))){failed=4;return;}
  int j=nodes++;
  Task* a=tasks+j;
  a->s=*s;
  for(int k=0;k<4;k++)a->options.w[k]=0;
  // Blue can only force something if it changes a two-cell line.
  for(int k=0;k<K;k++)for(U v=s->open[k];v;v&=v-1){
    const Bits *line=&row[64*k+CTZ(v)];
    int n=0;
    for(int l=0;l<4;l++)n+=POP(line->w[l]&s->free.w[l]);
    if(n<2){failed=5;return;}
    if(n==2)for(int l=0;l<4;l++)a->options.w[l]|=line->w[l]&s->free.w[l];
  }
  State red=*s;
  mark(&red,p);collect(&red,depth+1);
  del(&s->free,p);collect(s,depth+1);
  meta[3*j]=old;meta[3*j+1]=used;meta[3*j+2]=nodes;
}
EXPORT int extract(const B* colors,B* data,int len,Tables* db,Task* dest,int maxNodes,int* info){
  if(sizeof(Task)!=296 || sizeof(Tables)!=(N*N+L)*32+N*K*8)return -1;
  B dummy[1];int stats[4];
  solve(colors,dummy,1,stats,23,12);
  for(int i=0;i<N;i++){
    for(int j=0;j<N;j++)db->conflict[i][j]=ban[i][j];
    for(int k=0;k<K;k++)db->cover[i][k]=thru[i][k];
  }
  for(int j=0;j<L;j++)db->lines[j]=row[j];
  tape=data;cap=len;used=nodes=failed=0;
  capacity=maxNodes;tasks=dest;meta=info;
  State s={0};
  for(int j=0;j<L;j++)s.open[j>>6]|=1ULL<<(j&63);
  for(int i=0;i<N;i++)if(colors[i]!=2)add(&s.free,i);
  for(int i=0;i<N;i++)if(colors[i]==1)mark(&s,i);
  collect(&s,0);
  return failed?-failed:used!=cap?-6:nodes;
}
#endif

// Rebuild a complete propagation trace for the shortened decision list.
#ifndef __CUDACC__
static const B* decisions;
static int moves,total;
static void replay_new(State *s, const Tables* db, int depth){
  if(failed)return;
  if(depth>218 || used>=cap){failed=1;return;}
  int p=unit(s,db);
  if(p==-1){tape[used++]=255;return;}
  if(p>=0){tape[used++]=254;mark(s,p);replay_new(s,db,depth+1);return;}
  if(moves>=total){failed=2;return;}
  p=decisions[moves++];
  if(p>=N || !(s->free.w[p>>6]&(1ULL<<(p&63)))){failed=3;return;}
  tape[used++]=(B)p;
  State red=*s;
  mark(&red,p);replay_new(&red,db,depth+1);
  del(&s->free,p);replay_new(s,db,depth+1);
}
EXPORT int rebuild(const B* colors,B* src,int n,B* out,int len,Tables* db){
  B dummy[1];int stats[4];
  solve(colors,dummy,1,stats,23,12);
  for(int i=0;i<N;i++){
    for(int j=0;j<N;j++)db->conflict[i][j]=ban[i][j];
    for(int k=0;k<K;k++)db->cover[i][k]=thru[i][k];
  }
  for(int j=0;j<L;j++)db->lines[j]=row[j];
  tape=out;cap=len;used=failed=moves=0;total=n;decisions=src;
  State s={0};
  for(int j=0;j<L;j++)s.open[j>>6]|=1ULL<<(j&63);
  for(int i=0;i<N;i++)if(colors[i]!=2)add(&s.free,i);
  for(int i=0;i<N;i++)if(colors[i]==1)mark(&s,i);
  replay_new(&s,db,0);
  return failed?-failed:moves!=total?-4:used;
}
#endif
// Report decision trees of depth <=2 after unit propagation. 0 means no suggestion.
D int center_rank(const Bits *free,int p){
  int lo=p<=108?p+1:109,hi=p<=108?109:p;
  int count=0;
  for(int i=0;i<4;i++){
    int a=lo-64*i,b=hi-64*i;
    U lower=a<=0?~0ULL:a>=64?0ULL:~0ULL<<a;
    U upper=b<=0?0ULL:b>=64?~0ULL:(1ULL<<b)-1;
    count+=POP(free->w[i]&lower&upper);
  }
  return count;
}
D int child(const Tables *db,const Task *in,int p,int b,int *cost){
  Task m;
  m.s=in->s;
  if(b)putred(&m.s,p,db);
  else m.s.free.w[p>>6]&=~(1ULL<<(p&63));
  for(;;){
    int u=unit(&m.s,db);
    if(u==-1)return 0;
    if(u==-2)break;
    (*cost)++;
    putred(&m.s,u,db);
  }
  for(int k=0;k<4;k++)m.options.w[k]=0;
  for(int k=0;k<K;k++)for(U v=m.s.open[k];v;v&=v-1){
    const Bits *line=&db->lines[64*k+CTZ(v)];
    int n=0;
    for(int l=0;l<4;l++)n+=POP(line->w[l]&m.s.free.w[l]);
    if(n==2)for(int l=0;l<4;l++)m.options.w[l]|=line->w[l]&m.s.free.w[l];
  }
  int best=99999,res=-1,price=0;
  for(int k=0;k<4;k++)for(U t=m.options.w[k];t;t&=t-1){
    int q=64*k+CTZ(t);
    int rank=center_rank(&m.s.free,q);
    int base=rank*2+(q>108?3:0);
    if(base>=best)continue;
    int x=testboth(db,&m,q);
    if(!x)continue;
    int score=base+3*(x-1);
    if(score<best){res=q+1;best=score;price=x-1;}
  }
  *cost+=price;
  return res;
}
D unsigned depthtwo(const Tables *db,const Task *in,int p){
  if(!(in->s.free.w[p>>6]&(1ULL<<(p&63))))return 0;
  int rank=center_rank(&in->s.free,p);
  if(rank>3 && !(in->options.w[p>>6]&(1ULL<<(p&63))))return 0;
  int cost=0;
  int red=child(db,in,p,1,&cost);
  if(red<0)return 0;
  int blue=child(db,in,p,0,&cost);
  if(blue<0 || cost>511)return 0;
  return 0x80000000U|(unsigned)red|((unsigned)blue<<8)|((unsigned)cost<<16)|((unsigned)(rank>63?63:rank)<<25);
}
#ifdef __CUDACC__
extern "C" __global__ void pairs(const Tables* db,const Task* tasks,U count,unsigned* results){
  U j=(U)blockIdx.x*blockDim.x+threadIdx.x;
  if(j<count*224)results[j]=(j%224<N)?depthtwo(db,&tasks[j/224],j%224):0;
}
#else
EXPORT void testpairs(const Tables* db,const Task* tasks,U count,unsigned* results){
  for(U i=0;i<count;i++)for(int j=0;j<224;j++)results[i*224+j]=j<N?depthtwo(db,tasks+i,j):0;
}
#endif
