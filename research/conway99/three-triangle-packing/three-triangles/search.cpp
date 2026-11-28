// Reproducible randomized packing search. The independent verifier checks the output.
#include <algorithm>
#include <array>
#include <bitset>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <vector>
using namespace std;
constexpr int N=90;
using Edge=pair<int,int>;
int tag[N], cost[N][N], cap[N][N];
struct Packing{
 array<bitset<N>,N> adj{};
 array<array<int,N>,N> used{};
 int weight=0;
 bool can(int i,int j) const{
    if(adj[i][j]||used[i][j]>=cap[i][j])return false;
    for(int k=0;k<N;k++){
       if(adj[i][k]&&used[j][k]>=cap[j][k])return false;
       if(adj[j][k]&&used[i][k]>=cap[i][k])return false;
    }return true;
 }
 void toggle(int i,int j,bool add) {
    int v=add?1:-1;adj[i][j]=adj[j][i]=false;
    for(int k=0;k<N;k++){
       if(adj[i][k]){used[j][k]+=v;used[k][j]+=v;}
       if(adj[j][k]){used[i][k]+=v;used[k][i]+=v;}
    }
    used[i][j]+=v;used[j][i]+=v;adj[i][j]=adj[j][i]=add;weight+=v*cost[i][j];
 }
};
int main(int argc,char**argv) {
 if(argc!=5)return 2;
 ifstream in(argv[1]);for(auto &t:tag)in>>t;
 vector<Edge> pairs;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
   cap[i][j]=cap[j][i]=2-__builtin_popcount(unsigned(tag[i]&tag[j]));
   cost[i][j]=cost[j][i]=28-__builtin_popcount(unsigned(tag[i]))-__builtin_popcount(unsigned(tag[j]));
   pairs.emplace_back(i,j);
 }
 Packing seed,best;int u,v;
 while(in>>u>>v){if(!seed.can(u,v))return 3;seed.toggle(u,v,true);}best=seed;
 mt19937 g(stoul(argv[4])); Packing cur=best;
 for(int it=0;it<stoi(argv[3]);++it){
   if(it%127==0)cur=best;
   Packing p=cur;
   shuffle(pairs.begin(),pairs.end(),g);
   unsigned k=(it%100==0?60:3+g()%22);
   if(it)for(auto [i,j]:pairs)if(p.adj[i][j]){p.toggle(i,j,false);if(--k==0)break;}
   shuffle(pairs.begin(),pairs.end(),g);
   for(auto [i,j]:pairs)if(p.can(i,j))p.toggle(i,j,true);
   if(p.weight>=cur.weight||((g()%100<8)&&p.weight+65>=cur.weight))cur=p;
   if(p.weight>best.weight){
     best=p;ofstream out(argv[2]);
     for(int i=0;i<N;i++)out<<tag[i]<<(i+1==N?'\n':' ');
     for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)if(best.adj[i][j])out<<i<<" "<<j<<"\n";
   }
 }
 cout<<"seed "<<seed.weight<<", best "<<best.weight<<"\n";
}
