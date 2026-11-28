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
void leaf(){
 // The two unknown unordered signed pairs have displacement 1..5. Their
 // two nonzero autocorrelations (one each, at that displacement) are rem.
 if(rem[5]||rem[0]+rem[1]+rem[2]+rem[3]+rem[4]!=2)return;
 int singles=0,doubles=0;
 for(int i=0;i<12;i++){if(avail[i]==1)singles|=1<<i;if(avail[i]==2)doubles|=1<<i;}
 for(int s=singles;;s=(s-1)&singles){
  int a=s|doubles,b=(s^singles)|doubles;
  if(a<b&&pc(a)==2&&pc(b)==2&&dist[a]<6&&dist[b]<6){
    bool ok=true;for(int t=1;t<=5;t++)if((dist[a]==t)+(dist[b]==t)!=rem[t-1])ok=false;
    if(ok){
     printf("%d %d",a,b);
     vector<pair<int,int>> edges;
     for(int d=1;d<=5;d++)for(int p=0;p<12;p++)if(chosen[d]>>p&1){int q=(p+d)%12;edges.push_back(minmax(p,q));}
     sort(edges.begin(),edges.end());for(auto e:edges)printf(" %d-%d",e.first,e.second);puts("");number++;
    }
  }
  if(!s)break;
 }
}
void dfs(int d,int k,int orderedPairs){
 if(d==6){if(k==8&&orderedPairs==16)leaf();return;}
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
 dfs(1,0,0);fprintf(stderr,"total %d\n",number);
}
