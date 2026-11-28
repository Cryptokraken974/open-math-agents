#define SEVEN
#include "csp.cpp"
int shiftpoint(int b,int t){int z=0;for(int i=0;i<22;i++)if(b&(1<<i))z|=1<<(11*(i/11)+(i+t)%11);return z;}
int main(int argc,char**argv){
 seven=true;FILE*f=fopen("order11-reps.txt","r");int q=0,b,sol=0,start=argc>1?atoi(argv[1]):0,stride=argc>2?atoi(argv[2]):1;
 while(fscanf(f,"%d",&b)==1){
  for(int j=0;j<7;j++){if(j && fscanf(f,"%d",&b)!=1)return 2;for(int t=0;t<11;t++)block[11*j+t]=shiftpoint(b,t);}
  if(q++%stride!=start)continue;
  domains();
  Domains d;for(int i=0;i<77;i++)for(int j=0;j<(int)existrow[i].size();j++)d[i].push_back(j);
  branches=0;passes=0;
  if(dfs(d)){sol++;printf("SURVIVES %d\n",q-1);}
  if((q-1)/stride%200==0)printf("processed index %d, survivors %d\n",q-1,sol);
  fflush(stdout);
 }
 printf("Finished %d reps; partition %d/%d; survivors %d\n",q,start,stride,sol);
}
