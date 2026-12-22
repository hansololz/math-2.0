// One-thread certificate search, compiled as a freestanding Windows DLL.
// State: red positions, still possible uncolored positions and unhit blue clauses.
typedef unsigned long long U;
typedef unsigned char B;
typedef struct { U w[4]; } Bits;
enum { N=218, L=1590, K=(L+63)/64 };
typedef struct { Bits free, red; U open[K]; } State;
static Bits ban[N][N], row[L];
static U thru[N][K];
static B *tape;
static int used, cap, longest, nleaf, nforce, failed;
static int weight[16], bias;
static void add(Bits *s,int i) {if ((unsigned)i<N)s->w[i>>6]|=1ULL<<(i&63);}
static void del(Bits *s,int i){s->w[i>>6]&=~(1ULL<<(i&63));}
#define EACH(i,b) for(int w##i=0,i;w##i<4;w##i++) for(U t##i=(b).w[w##i];t##i && (i=64*w##i+__builtin_ctzll(t##i),1);t##i&=t##i-1)
static void mark(State *s,int p) {
  EACH(i,s->red) for(int q=0;q<4;q++)s->free.w[q]&=~ban[p][i].w[q];
  add(&s->red,p);del(&s->free,p);
  for(int k=0;k<K;k++)s->open[k]&=~thru[p][k];
}
static int decide_point(State *s) {
  int score[N]; for(int i=0;i<N;i++)score[i]=0;
  int forced=-1;
  for(int k=0;k<K;k++) for(U v=s->open[k];v;v&=v-1) {
    int j=k*64+__builtin_ctzll(v);
    int n=0; Bits b;
    for(int q=0;q<4;q++){
      b.w[q]=row[j].w[q]&s->free.w[q];
      n+=__builtin_popcountll(b.w[q]);
    }
    if(!n)return -1;
    if(forced>=0)continue;
    if(n==1){EACH(i,b)forced=i;continue;}
    EACH(i,b)score[i]+=weight[n];
  }
  if(forced>=0)return forced+N;
  U best=0; int choice=-2;
  EACH(i,s->free){
    if(!score[i])continue;
    Bits attack={{0,0,0,0}};
    EACH(j,s->red) for(int q=0;q<4;q++)attack.w[q]|=ban[i][j].w[q];
    U impact=0;
    EACH(l,attack)impact+=score[l];
    U val=(U)score[i]*(impact+((U)score[i]*bias)/16+1);
    if(val>best){best=val;choice=i;}
  }
  return choice;
}
static void visit(State *s, int depth){
  if(failed)return;
  if(used>=cap || depth>218){failed=1;return;}
  if(depth>longest)longest=depth;
  int p=decide_point(s);
  if(p==-1){tape[used++]=255;nleaf++;return;}
  if(p<0){failed=2;return;}
  if(p>=N){tape[used++]=254;nforce++;mark(s,p-N);visit(s,depth+1);return;}
  tape[used++]=(B)p;
  State red;
  for(int q=0;q<4;q++){red.free.w[q]=s->free.w[q];red.red.w[q]=s->red.w[q];}
  for(int k=0;k<K;k++)red.open[k]=s->open[k];
  mark(&red,p);visit(&red,depth+1);
  del(&s->free,p);visit(s,depth+1);
}
__declspec(dllexport) int solve(const B *colors, B *out, int size, int *stats, int ratio, int pref) {
  State s;
  for(int i=0;i<4;i++){s.free.w[i]=0;s.red.w[i]=0;}
  for(int k=0;k<K;k++)s.open[k]=0;
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j){
    add(&ban[i][j],2*i-j);add(&ban[i][j],2*j-i);
    if(!((i+j)&1))add(&ban[i][j],(i+j)/2);
  }
  int j=0;
  for(int d=1;d<=15;d++)for(int a=0;a+14*d<N;a++,j++){
    if(j>=L)return -3;
    for(int t=0;t<15;t++){
      int p=a+t*d;add(&row[j],p);thru[p][j>>6]|=1ULL<<(j&63);
    }
    s.open[j>>6]|=1ULL<<(j&63);
  }
  if(j!=L || ratio<11 || ratio>99 || pref<0 || pref>80)return -3;
  for(int i=0;i<N;i++)if(colors[i]!=2)add(&s.free,i);
  for(int i=0;i<N;i++)if(colors[i]==1)mark(&s,i);
  weight[2]=1000000;
  for(int i=3;i<=15;i++)weight[i]=1+weight[i-1]*10/ratio;
  bias=pref; tape=out;cap=size;used=longest=nleaf=nforce=failed=0;
  visit(&s,0);
  stats[0]=nleaf;stats[1]=nforce;stats[2]=longest;stats[3]=used;
  return failed?-failed:used;
}
