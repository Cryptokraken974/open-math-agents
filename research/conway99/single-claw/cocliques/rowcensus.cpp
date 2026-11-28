#include <cstdio>
#include <cstdlib>
#include <array>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <chrono>
using namespace std;
using W=unsigned __int128;
using U=unsigned;
W bit(int i){return W(1)<<i;}
int first(W v){return (uint64_t)v?__builtin_ctzll((uint64_t)v):64+__builtin_ctzll((uint64_t)(v>>64));}
W pop(W &v){W t=v&-v;v^=t;return t;}
int card(W v){return __builtin_popcountll((uint64_t)v)+__builtin_popcountll((uint64_t)(v>>64));}
int ct(U x){return __builtin_popcount(x);}
int firstu(U x){return __builtin_ctz(x);}
int block[77],pivot;
W slots[22],compatible[77];int deg[22];
vector<W> existrow[77];
long long calls;
bool match(W v){
 if(!v)return true;int a=first(pop(v));
 W w=v;while(w){int j=first(pop(w));if(!(block[a]&block[j])&&match(v^bit(j)))return true;}
 return false;
}
void rec(W av,W sel,int count){
 ++calls;
 if(count==10){
   W v=sel;W out=0;while(v){int i=first(pop(v));if(!(block[i]&block[pivot]))out|=bit(i);}
   if(match(out))existrow[pivot].push_back(sel);return;
 }
 int ways=100000,chosen=-1;
 for(int i=0;i<22;i++)if(deg[i]){
  int n=card(av&slots[i]);
  if(n<deg[i])return;
  int k=deg[i]==1?n:n*(n-1)/2;
  if(k<ways){ways=k;chosen=i;}
 }
 if(chosen<0)return;
 int n=deg[chosen];W opts=av&slots[chosen];av&=~slots[chosen];
 while(opts){int i=first(pop(opts));W compatibleOpts=opts&compatible[i];W a=av&compatible[i];
   for(U b=block[i];b;b&=b-1){int j=firstu(b);if(--deg[j]==0)a&=~slots[j];}
   if(n==1)rec(a,sel|bit(i),count+1);
   else while(compatibleOpts){
    int k=first(pop(compatibleOpts));W aa=a&compatible[k];bool ok=true;
    for(U b=block[k];b;b&=b-1){int j=firstu(b);int d=--deg[j];if(d<0)ok=false;if(!d)aa&=~slots[j];}
    if(ok)rec(aa,sel|bit(i)|bit(k),count+2);
    for(U b=block[k];b;b&=b-1)deg[firstu(b)]++;
   }
   for(U b=block[i];b;b&=b-1)deg[firstu(b)]++;
 }
}
bool seven=false;
int shift(int i,int t){if(seven)return 11*(i/11)+(i+t)%11;int ofs=i<11?0:i<33?11:i<55?33:55;int len=ofs?22:11;return ofs+(i+t-ofs)%len;}
void domains(){
 for(auto &r:existrow)r.clear();
 for(int i=0;i<22;i++){
 slots[i]=0;for(int j=0;j<77;j++)if(block[j]&(1<<i))slots[i]|=bit(j);}
 for(int i=0;i<77;i++){compatible[i]=0;for(int j=0;j<77;j++)if(ct(block[i]&block[j])<=1)compatible[i]|=bit(j);}
 for(int p:(seven?vector<int>{0,11,22,33,44,55,66}:vector<int>{0,11,33,55})){
 pivot=p;for(int j=0;j<22;j++)deg[j]=2-((block[p]>>j)&1);
 rec(compatible[p],0,0);
 for(int t=1;t<(seven||p==0?11:22);t++)for(W v:existrow[p]){
 W w=0;while(v)w|=bit(shift(first(pop(v)),t));existrow[p+t].push_back(w);
 }
 }
}
bool solve();
#ifndef SEVEN
int main(int argc,char **argv){
 FILE*f=fopen("points.txt","r");int only=argc>1?atoi(argv[1]):-1;
 for(int d=0;d<36;d++){
 for(int &b:block)if(fscanf(f,"%d",&b)!=1)return 1;
 if(only>=0&&d!=only)continue;
 domains();printf("%d %zu %zu %zu %zu",d,existrow[0].size(),existrow[11].size(),existrow[33].size(),existrow[55].size());fflush(stdout);
 if(argc>2)printf(" %d",solve());puts("");fflush(stdout);
 }
}

#endif
