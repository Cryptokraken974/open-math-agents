#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <fstream>
#include <numeric>
#include <iostream>
#include <queue>
#include <string>
#include <cstdint>
using namespace std;
constexpr int n=84;
using Perm=array<int,n>;using Row=array<unsigned char,n>;
struct Orbit{vector<vector<int>>b;int d;};
vector<Orbit>orb;vector<int>selects;
vector<Row>single;
vector<vector<Row>>inter;
Row score;
uint64_t leaves,hits, nodes;int minbad,lastgoal;string tag;
bool add(int i,int dir){
 for(int k=0;k<n;k++)score[k]+=dir*single[i][k];
 for(int j:selects)for(int k=1;k<n;k++)score[k]+=dir*inter[i][j][k];
 for(int k=1;k<n;k++)if(score[k]>2)return false;return true;
}
void visit(int start,int d){
 ++nodes;
 if(d==12){++leaves;int absent=count(score.begin()+1,score.end(),0);
 if(absent<minbad){minbad=absent; cout<<"NEAR "<<tag<<" "<<absent;for(auto i:selects)cout<<" "<<i;cout<<endl;}if(!absent)++hits;return;}
 for(int i=start;i<(int)orb.size();i++){
  int v=orb[i].d;if(d+v>12)continue;
  if(add(i,1)){selects.push_back(i);visit(i+1,d+v);selects.pop_back();}
  add(i,-1);
 }
}
void run(const vector<Perm>&gens){
 bool used[n][n]={};
 orb.clear();selects.clear();score.fill(0);leaves=hits=nodes=0;minbad=10000;
 for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)if(!used[x][y]){
  Orbit o;o.b.resize(n);queue<pair<int,int>>q;q.push({x,y});used[x][y]=true;
  while(!q.empty()){auto [a,b]=q.front();q.pop();o.b[a].push_back(b);o.b[b].push_back(a);
   for(auto&p:gens){int u=p[a],v=p[b];if(u>v)swap(u,v);if(!used[u][v]){used[u][v]=true;q.push({u,v});}}
  }
  o.d=o.b[0].size();for(auto &row:o.b)if((int)row.size()!=o.d)exit(5);
  if(o.d<=12)orb.push_back(o);
 }
 int m=orb.size();single.assign(m,Row{});inter.assign(m,vector<Row>(m,Row{}));
 for(int i=0;i<m;i++){
  for(int w:orb[i].b[0]){single[i][w]++;for(int k:orb[i].b[w])if(k)single[i][k]++;}
  for(int j=0;j<i;j++){
   for(int w:orb[i].b[0])for(int k:orb[j].b[w])if(k)inter[i][j][k]++;
   for(int w:orb[j].b[0])for(int k:orb[i].b[w])if(k)inter[i][j][k]++;
   inter[j][i]=inter[i][j];
  }
 }
 visit(0,0);
 cout<<"TALLY "<<tag<<" "<<m<<" "<<nodes<<" "<<leaves<<" "<<hits<<" "<<minbad<<endl;
}
int main(int ac,char**av){int ng;ifstream f(av[1]);while(f>>tag>>ng){vector<Perm>g(ng);for(auto&p:g)for(int&x:p){if(!(f>>x))return 7;}run(g);}}
