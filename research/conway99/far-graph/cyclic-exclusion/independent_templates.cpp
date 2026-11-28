// Enumerate a local twelve-row patch. Its rotation need not extend outside the patch.
#include <array>
#include <cstdint>
#include <cstdio>
#include <algorithm>
using Mask=std::uint64_t;
int lo[60],hi[60],indexOf[12][12],rot[12][60],vrow[12],order[60];
int ends[60],cap[12],chosen[8],n=0;
long long all=0, symmetricLists=0, reciprocityOK=0, grams=0, profiles=0;
int printed=0; bool alternate=false;
int count(Mask x){return __builtin_popcountll(x);}
int rotate(int mask,int s){return ((mask<<s)|(mask>>(12-s)))&4095;}
int shape[12],asgn[12],bsgn[12],optsA[12][6],optsB[12][6],pairsUsed[36][36],incidents[12][6],want[7],ndom;
bool visit(int t){
 if(t==12){
  profiles++; if(printed<2){std::printf("lift D");for(int v:chosen)std::printf(" %d-%d",lo[v],hi[v]);std::puts("");printed++;}
  return true;
 }
 bool any=false;
 for(int i=0;i<ndom;i++){
  int a=optsA[t][i], b=optsB[t][i];
  if(t==0&&a>=b)continue;
  bool ok=true;
  for(int s=0;s<t;s++){
   int dist=std::min(t-s,12-t+s);
   if(count(asgn[s]&a)+count(bsgn[s]&b)!=want[dist]){ok=false;break;}
  }
  if(!ok)continue;
  int *col=incidents[t];int h=0;
  for(int k=0;k<3;k++){
   int mask=k==0?rotate(3,t):(k==1?a:b);
   for(int j=0;j<12;j++)if((mask>>j)&1)col[h++]=12*k+j;
  }
  for(int j=0;j<h;j++)for(int k=j+1;k<h;k++){
   int u=col[j],v=col[k],up=u%12,vp=v%12;
   int limit=2-(u/12==v/12||up==vp||(u<12&&((up+6)%12==vp)));
   if(pairsUsed[u][v]>=limit)ok=false;
  }
  if(!ok)continue;
  asgn[t]=a;bsgn[t]=b;
  for(int j=0;j<h;j++)for(int k=j+1;k<h;k++)pairsUsed[col[j]][col[k]]++;
  any=visit(t+1)||any;
  for(int j=0;j<h;j++)for(int k=j+1;k<h;k++)pairsUsed[col[j]][col[k]]--;
 }
 return any;
}
void checkRows(Mask z){
 ++all;
 for(int t=1;t<6;t++)if(((z>>vrow[t])^(z>>vrow[12-t]))&1)return;
 ++symmetricLists;
 Mask dz[12]={};
 for(int t=0;t<12;t++)for(int a:chosen)dz[t]|=1ULL<<rot[t][a];
 // Already prescribed incident edges of outside rows must respect their label capacities.
 for(int d=2;d<=5;d++){
  int y=indexOf[0][d],hits[12]={};
  for(int t=0;t<12;t++)if((dz[t]>>y)&1){++hits[t];++hits[(t+1)%12];}
  for(int p=0;p<12;p++)if(hits[p]>2-(p==0||p==6||p==d||p==(d+6)%12))return;
 }
 ++reciprocityOK;
 int desired[7]={},ones=0,both=0;
 for(int p=0;p<12;p++){if(cap[p]==1)ones|=1<<p;else if(cap[p]==2)both|=1<<p;}
 for(int t=1;t<=6;t++){
  desired[t]=2-count(3&rotate(3,t))-count(dz[0]&dz[t])-((z>>vrow[t])&1);
  if(desired[t]<0||desired[t]>4)return;
 }
 for(int j=1;j<=6;j++)want[j]=desired[j];
 ndom=0;
 for(int s=ones;;s=(s-1)&ones){
  int a=s|both,b=(ones^s)|both;
  if(count(a)==2&&count(b)==2){
   for(int t=0;t<12;t++){optsA[t][ndom]=rotate(a,t);optsB[t][ndom]=rotate(b,t);}ndom++;
  }
  if(!s)break;
 }
 if(visit(0))grams++;
}
void dfs(int pos,int k,Mask z){
 if(k==8){checkRows(z);return;}
 for(int u=pos;u<=59-(8-k);u++){
  int i=order[u],a=lo[i],b=hi[i];
  if(!cap[a]||!cap[b])continue;
  chosen[k]=i;--cap[a];--cap[b];dfs(u+1,k+1,z|(1ULL<<i));++cap[a];++cap[b];
 }
}
int main(int argc,char**){
 alternate=argc>1;
 for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)if(j-i!=6){
  indexOf[i][j]=indexOf[j][i]=n;lo[n]=i;hi[n]=j;ends[n++]=(1<<i)|(1<<j);
 }
 for(int t=0;t<12;t++){
  vrow[t]=indexOf[t][(t+1)%12];
  for(int i=0;i<60;i++)rot[t][i]=indexOf[(lo[i]+t)%12][(hi[i]+t)%12];
  cap[t]=2-(t==0||t==1||t==6||t==7);
 }
 int k=0;for(int i=0;i<60;i++)if(i!=vrow[0])order[k++]=i;
 dfs(0,0,0);std::printf("raw %lld reciprocal %lld outsideCap %lld farRankAndUniquePairs %lld signedUpToSwap %lld\n",all,symmetricLists,reciprocityOK,grams,profiles);
}
