// Compare short fully automatic subtrees with the recorded hint tree.
// The CPU version is compiled directly, NVRTC gets alternatives.c inlined.
#include "../alternatives.c"

D int branch_hint(const State* s,const Tables* db,int mode) {
  // Find any empty row, then the first forced point. Otherwise choose
  // an end of the first pair. A lack of pairs means no implicit solution.
  int forced=-1,choice=-1;
  for(int k=0;k<K;k++)for(U v=s->open[k];v;v&=v-1) {
    const Bits *line=&db->lines[64*k+CTZ(v)];
    int n=0;
    for(int w=0;w<4;w++) n+=POP(line->w[w]&s->free.w[w]);
    if(!n)return -1;
    if(forced<0 && (n==1 || (n==2 && choice<0))) {
      int low=-1,high=-1;
      for(int w=0;w<4;w++) {
        for(U b=line->w[w]&s->free.w[w];b;b&=b-1) {
          high=64*w+CTZ(b);
          if(low<0)low=high;
        }
      }
      if(n==1)forced=low;
      else choice=mode==0?low:mode==1?high:low+high>217?low:high;
    }
  }
  if(forced>=0)return N+forced;
  return choice<0?-2:choice;
}

D U implicit_cost(const Tables* db,const Task* task,int mode,int size){
  if(size<1 || size>30)return 0;
  State stack[12],s=task->s;
  unsigned char level[12];
  int top=0,depth=0,deep=0,units=0,splits=0;
  for(;;){
    if(depth>deep)deep=depth;
    if(depth>63)return 0;
    int point=branch_hint(&s,db,mode);
    if(point==-2)return 0;
    if(point==-1){
      if(!top)return ((U)deep<<32)+((U)units<<16)+splits+1;
      top--;
      s=stack[top];depth=level[top];continue;
    }
    depth++;
    if(point>=N){
      if(++units>size*18+12)return 0;
      putred(&s,point-N,db);
    }else{
      if(++splits>size*4+3||top>=12)return 0;
      stack[top]=s;
      stack[top].free.w[point>>6]&=~(1ULL<<(point&63));
      level[top]=depth;top++;
      putred(&s,point,db);
    }
  }
}

#ifdef __CUDACC__
extern "C" __global__ void estimate(const Tables* db,const Task* tasks,U n,const int* meta,U base,U* costs){
  U j=(U)blockIdx.x*blockDim.x+threadIdx.x;
  if(j>=3*n)return;
  U i=j/3;
  costs[j]=implicit_cost(db,&tasks[i],(int)(j%3),(int)(meta[3*i+2]-base-i));
}
#else
EXPORT void estimate(const Tables* db,const Task* tasks,U n,const int* meta,U base,U* costs){
  for(U i=0;i<n;i++)for(int m=0;m<3;m++) costs[3*i+m]=implicit_cost(db,tasks+i,m,(int)(meta[3*i+2]-base-i));
}
#endif

#ifndef __CUDACC__
EXPORT int center_codes(const Task* items,U count, const int* meta,const B* input,B* output){
  for(U i=0;i<count;i++){
    int p=input[meta[i*3]];
    const State* s=&items[i].s;
    if(p>=N || !(s->free.w[p>>6]&(1ULL<<(p&63))))return 1;
    int r=p>=109?109:0;
    int a=p<109?p+1:109, b=p<109?109:p;
    for(int j=a;j<b;j++)r+=(int)((s->free.w[j>>6]>>(j&63))&1);
    if(r>=N)return 2;
    output[i]=(B)r;
  }
  return 0;
}
#endif
