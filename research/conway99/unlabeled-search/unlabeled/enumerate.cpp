#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;
using Word=uint64_t;
struct Set {
  array<Word,3> b{};
  bool empty() const{return !(b[0]|b[1]|b[2]);}
  void add(int i){b[i/64]|=Word(1)<<(i%64);}
  void erase(int i){b[i/64]&=~(Word(1)<<(i%64));}
  int pop(){for(int j=0;j<3;j++) if(b[j]){int k=__builtin_ctzll(b[j]);b[j]&=b[j]-1;return 64*j+k;}return -1;}
  int size() const{return __builtin_popcountll(b[0])+__builtin_popcountll(b[1])+__builtin_popcountll(b[2]);}
  bool has(int i) const{return (b[i/64]>>(i%64))&1;}
  Set both(const Set&a) const{return Set{{b[0]&a.b[0],b[1]&a.b[1],b[2]&a.b[2]}};}
  void remove(const Set&a){for(int q=0;q<3;q++) b[q]&=~a.b[q];}
};
int n,k,target;array<Set,180> adj,links;long long nodes=0,solutions=0,raw=0;
int stackv[30];
bool valid(Set s){
 for(int i=0;i<n;i++)if(adj[i].both(s).size()+s.has(i)>2)return false;
 return true;
}
void rec(Set cand,int d,Set s){
 nodes++; if(d==target){
  raw++; if(!valid(s))return;solutions++;while (!s.empty()) {
      cout << s.pop();
      if (!s.empty()) cout << ' ';
    }
    cout << '\n';
    return;
 }
 vector<int> ord,col;Set rem=cand;int colors=0;
 while(!rem.empty()){
  colors++;Set one=rem;while(!one.empty()){
   int x=one.pop();rem.erase(x);one.remove(links[x]);ord.push_back(x);col.push_back(colors);
  }
 }
 for(int i=int(ord.size())-1;i>=0;i--){
  if(d+col[i]<target)return;
  int x=ord[i];Set sub=cand.both(links[x]),s2=s;s2.add(x);
  if(d+1+sub.size()>=target)rec(sub,d+1,s2);
  cand.erase(x);
 }
}
int main(int argc,char**argv){
 if(argc!=2)return 2;ifstream f(argv[1]); f>>n>>k>>target;
 if(n<=0||n>180||target>30)return 2;
 int x,y;while(f>>x>>y){adj[x].add(y);adj[y].add(x);}
 Set all;for(int i=0;i<n;i++){
  all.add(i);if(adj[i].size()!=k||adj[i].has(i))return 3;
  for(int j=0;j<i;j++)if(adj[i].both(adj[j]).size()+adj[i].has(j)<=1){links[i].add(j);links[j].add(i);}
 }
 rec(all,0,Set{});cerr<<"n "<<n<<" nodes "<<nodes<<" bare cliques "<<raw<<" support candidates "<<solutions<<'\n';
}
