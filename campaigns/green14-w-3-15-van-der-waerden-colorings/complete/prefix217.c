/* Independent enumeration of prefixes of length 217. Single threaded.
   Terminal codes for a closed row or a remaining coloring. All data are hints
   for validation, not assumptions. Visit longer differences first. */
typedef unsigned long long U64;
typedef unsigned int Word;
typedef unsigned char Byte;
enum { S = 217, Rows = 1575, Words = 25 };
typedef struct { U64 x[4]; } Mask;
typedef struct { Mask uncolored, reds; U64 need[Words]; } Board;
static Mask rule[S][S], line[Rows];
static U64 incident[S][Words];
static Word label[Rows], costs[16];
static Mask *answers;
static Word *path;
static int limit, maxwins, at, wins, failures, forced, deepest, error;
#define FOR_CELL(i,m) for(int w##i=0,i;w##i<4;w##i++) for(U64 b##i=(m).x[w##i]; b##i && ((i=64*w##i+__builtin_ctzll(b##i)),1); b##i &= b##i-1)
static void insert(Mask *a,int p){a->x[p>>6]|=1ULL<<(p&63);}
static void take(Mask *a,int p){a->x[p>>6]&=~(1ULL<<(p&63));}
static int member(Mask a,int p){return (int)((a.x[p>>6]>>(p&63))&1);}
static void put(Board *s,int p){
  FOR_CELL(q,s->reds){
    const Mask *ban=&rule[p][q];
    for(int t=0;t<4;t++)s->uncolored.x[t]&=~ban->x[t];
  }
  insert(&s->reds,p);
  take(&s->uncolored,p);
  for(int t=0;t<Words;t++)s->need[t]&=~incident[p][t];
}
static int tables(void){
  int k=0;
  for(int d=1;d*2<S;d++)for(int a=0;a+2*d<S;a++){
    int b=a+d,c=a+2*d;
    insert(&rule[a][b],c);insert(&rule[b][a],c);
    insert(&rule[a][c],b);insert(&rule[c][a],b);
    insert(&rule[b][c],a);insert(&rule[c][b],a);
  }
  for(int d=15;d;d--)for(int a=S-1-14*d;a>=0;a--,k++){
    if(k>=Rows)return 1;
    label[k]=(a<<12)|(d<<8);
    for(int i=0;i<15;i++){
      int p=a+i*d;
      insert(&line[k],p);
      incident[p][k>>6]|=1ULL<<(k&63);
    }
  }
  costs[2]=100000;
  for(int n=3;n<=15;n++)costs[n]=1+costs[n-1]*10/24;
  return k!=Rows;
}
static Word next_move(Board *s){
  Word score[S];for(int j=0;j<S;j++)score[j]=0;
  Word unit=0;
  for(int w=0;w<Words;w++)for(U64 bits=s->need[w];bits;bits&=bits-1){
    int j=64*w+__builtin_ctzll(bits);
    Mask m;int n=0;
    for(int t=0;t<4;t++){
      m.x[t]=line[j].x[t]&s->uncolored.x[t];
      n+=__builtin_popcountll(m.x[t]);
    }
    if(!n)return label[j]|255;
    if(unit)continue;
    if(n==1){FOR_CELL(i,m)unit=label[j]|i;continue;}
    FOR_CELL(i,m)score[i]+=costs[n];
  }
  if(unit)return unit;
  U64 best=0;Word choice=0xffffffffU;
  FOR_CELL(p,s->uncolored){
    if(!score[p]){
      if(choice==0xffffffffU)choice=p;
      continue;
    }
    Mask target={{0,0,0,0}};
    FOR_CELL(q,s->reds){
      const Mask *ban=&rule[p][q];
      for(int t=0;t<4;t++)target.x[t]|=ban->x[t];
    }
    U64 loss=0;
    FOR_CELL(q,target)loss+=score[q];
    U64 key=(U64)score[p]*(8*loss+5ULL*score[p]+1);
    if(key>=best){best=key;choice=p;}
  }
  return choice;
}
static void walk(Board *s,int depth){
  if(error)return;
  if(depth>S || at>=limit){error=1;return;}
  if(depth>deepest)deepest=depth;
  Word cmd=next_move(s);
  path[at++]=cmd;
  if(cmd==0xffffffffU){
    for(int i=0;i<Words;i++)if(s->need[i]){error=2;return;}
    for(int i=0;i<4;i++)if(s->uncolored.x[i]){error=3;return;}
    if(wins>=maxwins){error=4;return;}
    answers[wins++]=s->reds;
    return;
  }
  int p=(int)(cmd&255);
  if(p==255){failures++;return;}
  if(p>=S || !member(s->uncolored,p)){error=5;return;}
  if(cmd>=256){
    forced++;put(s,p);walk(s,depth+1);
  }else{
    Board child=*s;put(&child,p);walk(&child,depth+1);
    take(&s->uncolored,p);walk(s,depth+1);
  }
}
__declspec(dllexport) int prefixes(const Byte *colors,Word *out,int cap,Mask *solutions,int nsolutions,int *stats){
  if(tables() || cap<1 || nsolutions<1)return -10;
  Board start;
  for(int t=0;t<4;t++)start.uncolored.x[t]=start.reds.x[t]=0;
  for(int w=0;w<Words;w++)start.need[w]=0;
  for(int i=0;i<Rows;i++)start.need[i>>6]|=1ULL<<(i&63);
  for(int p=0;p<S;p++)if(colors[p]!=2)insert(&start.uncolored,p);
  for(int p=0;p<S;p++)if(colors[p]==1){
    if(!member(start.uncolored,p))return -11;
    put(&start,p);
  }
  at=wins=failures=forced=deepest=error=0;
  path=out;limit=cap;answers=solutions;maxwins=nsolutions;
  walk(&start,0);
  stats[0]=wins;stats[1]=failures;stats[2]=forced;stats[3]=deepest;stats[4]=at;
  return error?-error:at;
}
