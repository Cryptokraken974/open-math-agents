#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
using Bits=__uint128_t;
int pc(Bits m){return __builtin_popcountll(uint64_t(m))+__builtin_popcountll(uint64_t(m>>64));}
int first(Bits m){return uint64_t(m)?__builtin_ctzll(uint64_t(m)):64+__builtin_ctzll(uint64_t(m>>64));}
Bits bit(int i){return Bits(1)<<i;}
struct MaxClique{
 vector<Bits> adj;int best=0;
 void search(Bits nodes,int size){
  best=max(best,size); if(pc(nodes)+size<=best)return;
  int vs[128],colors[128],l=0,c=0;Bits left=nodes;
  while(left){c++;Bits free=left;while(free){int u=first(free);vs[l]=u;colors[l++]=c;left^=bit(u);free&=~(bit(u)|adj[u]);}}
  for(int i=l-1;i>=0;i--){if(size+colors[i]<=best)return;int u=vs[i];nodes^=bit(u);search(nodes&adj[u],size+1);}
 }
 int solve(bool transitive){
  int n=adj.size();if(!n)return 0;
  assert(n<128);if(transitive)search(adj[0],1);else search(bit(n)-1,0);return best;
 }
};
int n,p[120][120],inv[120],cn[120],has[120],target=12;
vector<int> atoms,s;
long long visits=0,solutions=0,reps=0;
set<Bits> known;int boundmax=0,rmax=0,insideMax=0,starMax=0;char*fname;
void analyze(){
 solutions++;Bits mask=0;for(int x:s)mask|=bit(x);if(known.count(mask))return;
 reps++;
 for(int a=0;a<n;a++){Bits b=0;for(int x:s)b|=bit(p[a][p[x][inv[a]]]);known.insert(b);}
 Bits raw[120]={};for(int i=0;i<n;i++)for(int x:s)raw[i]|=bit(p[i][x]);
 auto can=[&](int u,int v){
  if(raw[u]&bit(v))return false;
  auto slack=[&](int x,int y){return 2-pc(raw[x]&raw[y])-int(bool(raw[x]&bit(y)));};
  if(slack(u,v)<=0)return false;
  for(Bits l=raw[u];l;l&=l-1)if(slack(v,first(l))<=0)return false;
  for(Bits l=raw[v];l;l&=l-1)if(slack(u,first(l))<=0)return false;
  return true;
 };
if(n==100){
 // Vertex 0 is removed. Left translations cover every single deletion.
 raw[0]=0;for(int i=1;i<n;i++)raw[i]&=~bit(0);
 vector<pair<int,int>> opt;for(int i=1;i<n;i++)for(int j=1;j<i;j++)if(can(i,j))opt.push_back({j,i});
 rmax=max(rmax,(int)opt.size());
 int inum=opt.size();
 if(opt.size()<128){
  MaxClique inside;inside.adj.assign(opt.size(),Bits(0));
  for(int i=0;i<opt.size();i++){auto [u,v]=opt[i];raw[u]|=bit(v);raw[v]|=bit(u);
   for(int j=0;j<i;j++){auto [x,y]=opt[j];if(can(x,y)){inside.adj[i]|=bit(j);inside.adj[j]|=bit(i);}}
   raw[u]^=bit(v);raw[v]^=bit(u);
  }
  inum=inside.solve(false);
 }
 insideMax=max(insideMax,inum);int bound=588+inum;
 if(bound>boundmax||bound>615){boundmax=max(boundmax,bound);printf("REP %s upper %d options %d :",fname,bound,(int)opt.size());for(int a:s)printf(" %d",a);puts("");fflush(stdout);}

return;}
 MaxClique outside;outside.adj.assign(n,Bits(0));vector<int>possible;
 for(int j=1;j<n;j++)if(can(0,j))possible.push_back(j);
 rmax=max(rmax,(int)possible.size());
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j && cn[p[inv[i]][j]]+has[p[inv[i]][j]]<2)outside.adj[i]|=bit(j);
 int star=outside.solve(true);starMax=max(starMax,star);
 vector<pair<int,int>> opt;for(int i=0;i<n;i++)for(int a:possible){int j=p[i][a];if(i<j)opt.push_back({i,j});}
 MaxClique inside;int inum=0;
 if(opt.size()<128){inside.adj.assign(opt.size(),Bits(0));for(int i=0;i<opt.size();i++){auto [u,v]=opt[i];raw[u]|=bit(v);raw[v]|=bit(u);
   for(int j=0;j<i;j++){auto [x,y]=opt[j];if(can(x,y)){inside.adj[i]|=bit(j);inside.adj[j]|=bit(i);}}
   raw[u]^=bit(v);raw[v]^=bit(u);
  }inum=inside.solve(possible.size()==1);
 }else inum=opt.size();
 insideMax=max(insideMax,inum);
 int bound=n*12/2+inum+(99-n)*star+(99-n)*(98-n)/2;
 if(bound>boundmax||bound>615){boundmax=max(boundmax,bound);printf("REP %s star %d inner %d bound %d options %d :",fname,star,inum,bound,(int)opt.size());for(int a:s)printf(" %d",a);puts("");fflush(stdout);}
}

bool extendible(int a,int*changes,int &l){
 int b=inv[a],t=1+(a!=b);
 if(cn[a]>1||cn[b]>1)return false;
 l=0;
 for(int x:s){
  changes[l++]=p[a][x];changes[l++]=p[x][a];
  if(t==2){changes[l++]=p[b][x];changes[l++]=p[x][b];}
 }
 if(t==2){changes[l++]=p[a][a];changes[l++]=p[b][b];}
 has[a]=has[b]=1;bool ok=true;
 for(int i=0;i<l;i++)if(++cn[changes[i]]>2-has[changes[i]])ok=false;
 if(!ok){while(l)--cn[changes[--l]];has[a]=has[b]=0;}
 return ok;
}
void enumerate(const vector<int>& avail){
 visits++;
 int remaining=target-s.size();vector<int> next;
 // All single-atom extensions must already extend this state.
 int total=0;
 for(int a:avail){int b=inv[a],nxt=1+(a!=b);if(nxt>remaining)continue;
  int changes[72],l=0;if(!extendible(a,changes,l))continue;
  if(nxt==remaining){s.push_back(a);if(a!=b)s.push_back(b);if(target==12)analyze();else solutions++;s.pop_back();if(a!=b)s.pop_back();}
  else{next.push_back(a);total+=nxt;}
  while(l)--cn[changes[--l]]; has[a]=has[b]=0;
 }
 if(total<remaining)return;
 for(int j=0;j<next.size()&&total>=remaining;j++){
  int a=next[j],b=inv[a];int changes[72],l=0;bool ok=extendible(a,changes,l);assert(ok);s.push_back(a);if(a!=b)s.push_back(b);
  enumerate(vector<int>(next.begin()+j+1,next.end()));s.pop_back();if(a!=b)s.pop_back();
  while(l)--cn[changes[--l]];has[a]=has[b]=0;total-=1+(a!=b);
 }
}
int main(int argc,char**argv){fname=argv[1];n=atoi(argv[2]);target=argc>3?atoi(argv[3]):12;FILE*f=fopen(fname,"rb");assert(f);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){p[i][j]=fgetc(f);assert(p[i][j]>=0&&p[i][j]<n);}
 for(int i=0;i<n;i++){assert(p[0][i]==i&&p[i][0]==i);for(int j=0;j<n;j++)if(p[i][j]==0)inv[i]=j;if(i&&i<=inv[i]&&(target!=14||i!=inv[i]))atoms.push_back(i);}
 stable_sort(atoms.begin(),atoms.end(),[](int a,int b){return (inv[a]==a)<(inv[b]==b);});enumerate(atoms);
 fprintf(stderr,"RESULT %s %d %lld %lld %lld %d %d %d %d\n",fname,target,visits,solutions,reps,rmax,starMax,insideMax,boundmax);
}
