// Build on the local search.c, retaining its exact propagation order.
// Per-node rebranching only. No alternative is kept unless its complete
// replacement tree is smaller in weighted cost than the previous one.
#include "search.c"
static int loBound,hiBound,tries,stride;
static int improved,pruned;
static B trial[200000];
static int shortlist(State *s,int first,int *bestp){
  U best[12]={0};
  int score[N]={0};
  for(int k=0;k<K;k++) for(U v=s->open[k];v;v&=v-1) {
    int j=k*64+__builtin_ctzll(v);
    int n=0; Bits b;
    for(int q=0;q<4;q++){
      b.w[q]=row[j].w[q]&s->free.w[q];
      n+=__builtin_popcountll(b.w[q]);
    }
    if(n<=1)return 0;
    EACH(i,b)score[i]+=weight[n];
  }
  int n=0;
  EACH(i,s->free){
    if(!score[i] || i==first)continue;
    Bits attack={{0,0,0,0}};
    EACH(j,s->red) for(int q=0;q<4;q++)attack.w[q]|=ban[i][j].w[q];
    U impact=0;
    EACH(l,attack)impact+=score[l];
    U val=(U)score[i]*(impact+((U)score[i]*bias)/16+1);
    int j=n;
    while(j>0 && val>best[j-1]){
      if(j<tries){best[j]=best[j-1];bestp[j]=bestp[j-1];}
      j--;
    }
    if(j<tries){best[j]=val;bestp[j]=i;}
    if(n<tries)n++;
  }
  return n;
}
static void tune(State *s,int depth,int branchDepth) {
  if(failed)return;
  if(used>=cap || depth>218){failed=1;return;}
  if(depth>longest)longest=depth;
  int p=decide_point(s);
  if(p==-1){tape[used++]=255;nleaf++;return;}
  if(p<0){failed=2;return;}
  if(p>=N){tape[used++]=254;nforce++;mark(s,p-N);tune(s,depth+1,branchDepth);return;}
  int a=used,left=nleaf,units=nforce;
  tape[used++]=(B)p;
  State red=*s,blue=*s;
  mark(&red,p);tune(&red,depth+1,branchDepth+1);
  del(&blue.free,p);tune(&blue,depth+1,branchDepth+1);
  if(failed || branchDepth%stride || nleaf-left<loBound || nleaf-left>hiBound)return;
  int pts[12];
  int n=shortlist(s,p,pts);
  int len=used-a,leaves=nleaf-left,forces=nforce-units;
  B *buf=tape;
  int size=cap;
  for(int j=0;j<n;j++){
    int q=pts[j];
    int target=leaves*20+forces;
    tape=trial;
    cap=target;
    if(cap>190000)cap=190000;
    used=1;trial[0]=(B)q;nleaf=nforce=failed=0;
    red=*s;blue=*s;
    mark(&red,q);visit(&red,depth+1);
    if(!failed && nleaf*20+nforce<target){
      del(&blue.free,q);visit(&blue,depth+1);
      if(!failed && nleaf*20+nforce<target && a+used<=size){
        improved++;pruned+=leaves-nleaf;
        for(int t=0;t<used;t++)buf[a+t]=trial[t];
        leaves=nleaf;forces=nforce;len=used;
      }
    }
  }
  tape=buf;cap=size;used=a+len;nleaf=left+leaves;nforce=units+forces;failed=0;
}
__declspec(dllexport) int optimize(const B* colors,B* out,int size,int *stats,int ratio,int pref,int lo,int hi,int width,int step){
  if(lo<2||hi>6000||hi<lo||step<1||width<1||width>12)return -4;
  B dummy[1];
  if(solve(colors,dummy,1,stats,ratio,pref)==-3)return -3;
  tape=out;cap=size;used=nleaf=nforce=longest=failed=0;
  loBound=lo;hiBound=hi;tries=width;stride=step;improved=pruned=0;
  State s={0};
  for(int j=0;j<L;j++)s.open[j>>6]|=1ULL<<(j&63);
  for(int i=0;i<N;i++)if(colors[i]!=2)add(&s.free,i);
  for(int i=0;i<N;i++)if(colors[i]==1)mark(&s,i);
  tune(&s,0,0);
  stats[0]=nleaf;stats[1]=nforce;stats[2]=longest;stats[3]=used;
  stats[4]=improved;stats[5]=pruned;
  return failed?-failed:used;
}
