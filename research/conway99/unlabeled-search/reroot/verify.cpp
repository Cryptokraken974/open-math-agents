// Independent pointwise verifier. Normalize no projections: insert every relabeling
// of each listed winning row, then explicitly test all 14-label lifts against them.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <queue>
#include <vector>
#include <set>
#include <map>
#include <unordered_set>
using namespace std;
using U=uint64_t;
using Edge=pair<int,int>;
vector<Edge> points;
int id[12][12];
U mask(const vector<Edge>& es){U m=0;for(auto e:es){assert(e.first!=e.second);m|=U(1)<<id[e.first][e.second];}return m;}
void connect(vector<U>&g,int a,int b){g[a]|=U(1)<<b;g[b]|=U(1)<<a;}
bool match(const vector<Edge>&l, vector<U>&graph,U left){
 if(!left)return true;
 int i=__builtin_ctzll(left);left^=U(1)<<i;
 int ix=(1<<l[i].first)|(1<<l[i].second);
 for(U z=left;z;z&=z-1){
  int j=__builtin_ctzll(z),jx=(1<<l[j].first)|(1<<l[j].second);
  if(!(ix&jx) && match(l,graph,left^(U(1)<<j))){connect(graph,16+i,16+j);return true;}
 }
 return false;
}
vector<int> uncovered_tag(const vector<Edge>&l){
 // Find the path/cycle components by breadth-first traversal rather than following a path.
 vector<U>g(26);int special[2]={-1,-1};U active=0;
 for(int y=0;y<12;y++)for(int p:{l[y].first,l[y].second}){
  if(p==0||p==2){special[p/2]=y+14;continue;}
  connect(g,p,14+y); active|=(U(1)<<p)|(U(1)<<(14+y));
 }
 vector<int> key(2,0);
 while(active){U seen=0,front=active&(~active+1);
  while(front){int i=__builtin_ctzll(front);front&=front-1;if(seen>>i&1)continue;seen|=U(1)<<i;front|=g[i]&~seen;}
  active&=~seen;int le=!!(seen&2)+!!(seen&8),ri=!!(seen&(U(1)<<special[0]))+!!(seen&(U(1)<<special[1]));
  if(le==1)return {};
  int sz=__builtin_popcountll(seen);
  if(le)key[0]=sz-1;else if(ri)key[1]=sz-1;else key.push_back(sz);
 }
 sort(key.begin()+2,key.end());return key;
}
void localmodel(const vector<Edge>&l){
 vector<U>g(28);U t=(U(1)<<12)-1;connect(g,1,2);connect(g,1,4);
 for(int p=0;p<14;p++){connect(g,0,2+p);if(!(p%2))connect(g,2+p,3+p);}
 for(int j=0;j<12;j++){connect(g,1,16+j);for(int p:{l[j].first,l[j].second}){connect(g,2+p,16+j);if(p==0||p==2)t&=~(U(1)<<j);}}
 assert(__builtin_popcountll(t)==10 && match(l,g,t));
 for(int i=0;i<28;i++)for(int j=0;j<i;j++){int a=(g[i]>>j)&1,n=__builtin_popcountll(g[i]&g[j]);assert(n<=2-a);if(j<2)assert(n==2-a);}
}
int main(int argc,char**argv){
 if(argc!=3)return 2;
 for(int a=0;a<12;a++)for(int b=a+1;b<12;b++)if(a/2!=b/2 && !(a==0&&b==2)){
  id[a][b]=id[b][a]=int(points.size());points.emplace_back(a,b);
 }
 ifstream ri(argv[1]),wi(argv[2]);if(!ri||!wi)return 2;
 vector<vector<Edge>>reps;int tag;
 while(ri>>tag){vector<Edge>r;for(int j=0,k;j<8;j++){ri>>k;r.push_back(points[k]);}reps.push_back(r);}
 vector<int> ids;while(wi>>tag)ids.push_back(tag);assert(set<int>(ids.begin(),ids.end()).size()==ids.size());
 unordered_set<U> win; win.reserve(ids.size()*580);
 for(int i:ids){
  array<int,12> xi;for(int j=0;j<12;j++)xi[j]=j;
  // Use the generating transpositions of the permitted label group; traverse the row orbit only.
  vector<vector<int>> actions;
  auto add=[&](initializer_list<pair<int,int>> swaps){vector<int>p(xi.begin(),xi.end());for(auto [x,y]:swaps)swap(p[x],p[y]);actions.push_back(p);};
  add({{0,2},{1,3}});for(int a=4;a<12;a+=2)add({{a,a+1}});
  for(int a=4;a<10;a+=2)add({{a,a+2},{a+1,a+3}});
  queue<U> q;q.push(mask(reps[i]));assert(win.insert(q.front()).second);
  while(!q.empty()){U m=q.front();q.pop();for(const auto& p:actions){U z=0;
   for(U k=m;k;k&=k-1){auto [a,b]=points[__builtin_ctzll(k)];z|=U(1)<<id[p[a]][p[b]];}
   if(win.insert(z).second)q.push(z);
  }}
 }
 int lifts=0,hit=0,fail=0;map<vector<int>,int> miss;
 for(const auto&r:reps){
  array<int,12> c;for(int p=0;p<12;p++)c[p]=1+(p>=4);
  for(auto [a,b]:r){--c[a];--c[b];}
  for(int a=0;a<12;a++)for(int b=a+1;b<12;b++){
   auto d=c;--d[a];--d[b];
   if(*min_element(d.begin(),d.end())<0||*max_element(d.begin(),d.end())>1)continue;
   int s=-1,t=-1;for(int j=0;j<12;j++)if(d[j]){if(s<0)s=j;else t=j;}
   assert(t>=0);
   if(make_pair(a,b)>make_pair(s,t))continue;
   vector<Edge>l=r;l.emplace_back(a,12);l.emplace_back(b,12);l.emplace_back(s,13);l.emplace_back(t,13);lifts++;
   localmodel(l);
   bool ok=false;
   for(int omitted=2;omitted<=6&&!ok;omitted++){
    int rename[14],next=0;
    for(int j=0;j<14;j++){if(j/2==omitted){rename[j]=-1;}else{rename[j]=next++;}}
    vector<Edge>proj;for(auto [u,v]:l)if(rename[u]>=0&&rename[v]>=0)proj.emplace_back(rename[u],rename[v]);
    assert(proj.size()==8);ok=win.count(mask(proj))!=0;
   }
   if(ok){++hit;continue;} ++fail;
   auto k=uncovered_tag(l);if(k.empty())k={0,0};
   int h=0,tw=0,neighbors[14]={};
   for(auto [u,v]:l){neighbors[u]|=1<<v;neighbors[v]|=1<<u;if((u==0&&v==3)||(u==1&&v==2))h++;}
   for(int p=0;p<14;p+=2)tw+=__builtin_popcount(unsigned(neighbors[p]&neighbors[p+1]));
   k.insert(k.begin(),h);auto it=miss.find(k);if(it==miss.end()||tw>it->second)miss[k]=tw;
  }
 }
 for(auto [key,t]:miss){auto k=key;swap(k[1],k[2]);auto it=miss.find(k);if(it!=miss.end())assert(t+it->second+k[0]<2);}
 cout<<"row classes "<<reps.size()<<", selected "<<ids.size()<<", selected labeled rows "<<win.size()<<"\n";
 cout<<"14-label lifts "<<lifts<<", admitted directly "<<hit<<", uncovered before using square average and orientation "<<fail<<", unmatched core signatures "<<miss.size()<<"\n";
 cout<<"All local completions passed pair caps. All reversed uncovered shapes have maximum combined weight strictly below two.\n";
}
