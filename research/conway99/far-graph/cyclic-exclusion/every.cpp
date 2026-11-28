#include <algorithm>
#include <array>
#include <cstdio>
#include <string>
#include <vector>
using namespace std;
using U=unsigned long long;
struct O {int m,k; array<char,6> c; array<char,12> v;};
vector<O> domains[6];int maxima[12],avail[12],rem[6],chosen[6],number=0,dist[4096];
int rot(int s,int i){return ((s<<i)|(s>>(12-i)))&4095;}
int pc(int s){return __builtin_popcount((unsigned)s);}
unsigned long long leaves=0,lifted=0,allsol=0;
int opA[12][6],opB[12][6],no[12],ar[12],br[12],eRow[12],chosenOpt[12],gs[12][12];
int freq[36][36];bool usedA[4096],usedB[4096];
bool can(int i,int a,int b) {
 if(usedA[a]||usedB[b])return false;
 for(int j=0;j<i;j++)if(pc(a&ar[j])+pc(b&br[j])!=gs[i][j])return false;
 int col[6],h=0;
 for(int y=0;y<3;y++){
  int m=y==0?eRow[i]:y==1?a:b;
  for(;m;m&=m-1)col[h++]=12*y+__builtin_ctz((unsigned)m);
 }
 for(int j=0;j<6;j++)for(int k=j+1;k<6;k++){
  int u=col[j],v=col[k];int cap=2;
  if(u/12==v/12)cap=1;
  else if(u%12==v%12||(u/12==0&&((u+6)%12)==v%12))cap=1;
  if(freq[u][v]>=cap)return false;
 }
 return true;
}
void change(int i,int a,int b,int inc) {
 usedA[a]=(inc==1);usedB[b]=(inc==1);
 int col[6],h=0;
 for(int y=0;y<3;y++){
  int m=y==0?eRow[i]:y==1?a:b;
  for(;m;m&=m-1)col[h++]=12*y+__builtin_ctz((unsigned)m);
 }
 for(int j=0;j<6;j++)for(int k=j+1;k<6;k++)freq[col[j]][col[k]]+=inc;
}
void display();
bool complete(int i){
 if(i==12){allsol++;display();return false;}
 for(int t=0;t<no[i];t++){
  int a=opA[i][t],b=opB[i][t];
  if((i||a<b)&&can(i,a,b)){
   ar[i]=a;br[i]=b;change(i,a,b,1);bool yes=complete(i+1);change(i,a,b,-1);
   if(yes)return true;
  }
 }
 return false;
}
void leaf(){
 leaves++;
 int singles=0,doubles=0;
 for(int p=0;p<12;p++){if(avail[p]==1)singles|=1<<p;if(avail[p]==2)doubles|=1<<p;}
 if(!singles)return;
 for(int i=0;i<12;i++){
  no[i]=0;eRow[i]=rot(3,i);
  for(int j=0;j<i;j++){int t=i-j;gs[i][j]=rem[min(t,12-t)-1];}
 }
 for(int s=singles;;s=(s-1)&singles){
  int a=s|doubles,b=(s^singles)|doubles;
  if(pc(a)==2&&pc(b)==2){
   for(int i=0;i<12;i++){
    opA[i][no[i]]=rot(a,i);opB[i][no[i]]=rot(b,i);no[i]++;
   }
  }
  if(!s)break;
 }
 auto saved=allsol;complete(0);lifted+=allsol!=saved;
}
void display(){
  printf("candidate %llu D",allsol);
  vector<pair<int,int>> edges;
  for(int d=1;d<=5;d++)for(int p=0;p<12;p++)if(chosen[d]>>p&1){int q=(p+d)%12;edges.push_back(minmax(p,q));}
  sort(edges.begin(),edges.end());for(auto e:edges)printf(" %d-%d",e.first,e.second);
  printf(" AB");for(int i=0;i<12;i++)printf(" %d,%d",ar[i],br[i]);puts("");
}
void dfs(int d,int k,int orderedPairs){
 if(d==6){if(k==8)leaf();return;}
 for(const O& a:domains[d]){
  if(k+a.k>8||orderedPairs+a.k*(a.k-1)+(d==1?a.k:0)>16)continue;
  bool ok=true;
  for(int l=0;l<6;l++)if(a.c[l]>rem[l]){ok=false;break;}if(!ok)continue;
  for(int p=0;p<12;p++)if(a.v[p]>avail[p]){ok=false;break;}if(!ok)continue;
  chosen[d]=a.m;for(int p=0;p<12;p++)avail[p]-=a.v[p];for(int l=0;l<6;l++)rem[l]-=a.c[l];
  dfs(d+1,k+a.k,orderedPairs+a.k*(a.k-1)+(d==1?a.k:0));
  for(int p=0;p<12;p++)avail[p]+=a.v[p];for(int l=0;l<6;l++)rem[l]+=a.c[l];
 }
}
int main(){
 for(int p=0;p<12;p++)maxima[p]=avail[p]=2-(p==0||p==1||p==6||p==7);
 for(int t=1;t<=6;t++)rem[t-1]=2-(t==1);
 for(int p=0;p<12;p++)for(int t=1;t<=6;t++)dist[(1<<p)|(1<<((p+t)%12))]=t;
 for(int d=1;d<=5;d++)for(int s=0;s<(1<<12);s++){
   O r{};r.m=s;r.k=pc(s);if(r.k*(r.k-1)+(d==1?r.k:0)>16)continue;
   if(d==1){bool ok=!(s&1);for(int j=1;j<6;j++)if(((s>>j)^(s>>(12-j)))&1)ok=false;if(!ok)continue;}
   bool ok=true;int hit[12]={};
   for(int p=0;p<12;p++)if(s>>p&1){
     r.v[p]++;r.v[(p+d)%12]++;
     int t=(12-p)%12;hit[t]++;hit[(t+1)%12]++;
   }
   for(int j=0;j<12;j++)if(r.v[j]>maxima[j]||(d!=1&&hit[j]>2-(j==0||j==6||j==d||j==(d+6)%12)))ok=false;
   for(int t=1;t<=6;t++){
     r.c[t-1]=pc(s&rot(s,t))+(d==1?(s>>t&1):0);if(r.c[t-1]>rem[t-1])ok=false;
   }
   if(ok)domains[d].push_back(r);
 }
 dfs(1,0,0);fprintf(stderr,"unsigned local starters %llu; with one or more arbitrary signed lifts %llu, signed profiles %llu\n",leaves,lifted,allsol);
}
