// Incidence of vertices seeing one point of each of three pairwise nonadjacent triangles.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Mask=uint32_t;
using Table=array<array<Mask,512>,3>;
int main(int argc,char** argv) {
  if(argc!=2) return 2;
  vector<array<int,3>> p;
  array<int,3> t{0,1,2};
  do { p.push_back(t); } while(next_permutation(t.begin(),t.end()));
  vector<Table> group;
  for(auto axes:p) for(auto a:p) for(auto b:p) for(auto c:p) {
    Table table{};
    for(int k=0;k<3;++k) for(int layer=1;layer<512;++layer) {
      int j=__builtin_ctz(static_cast<unsigned>(layer));
      array<int,3> to{a[j%3],b[j/3],c[k]};
      int dest=to[axes[0]]+3*to[axes[1]]+9*to[axes[2]];
      table[k][layer]=table[k][layer&(layer-1)]|(Mask{1}<<dest);
    }
    group.push_back(table);
  }
  vector<int> layers;
  for(int a=0;a<512;++a){
    bool ok=true;
    for(int j=0;j<3;++j)
      if(((a>>(3*j))&7)==7 || ((a>>j)&73)==73)ok=false;
    if(ok)layers.push_back(a);
  }
  vector<unsigned char> visited(1u<<24);
  array<int64_t,19> raw{},orbits{},expanded{};
  vector<Mask> reps;
  for(int a:layers) for(int b:layers) for(int c:layers) {
    if(a&b&c)continue;
    Mask m=a+(b<<9)+(c<<18); int n=__builtin_popcount(m);
    ++raw[n];
    if(visited[m>>3]&(1u<<(m&7)))continue;
    Mask best=m;int orbit=0;
    for(auto const& g:group) {
      Mask z=g[0][a]|g[1][b]|g[2][c];
      best=min(best,z);
      if(!(visited[z>>3]&(1u<<(z&7)))) {visited[z>>3]|=1u<<(z&7);++orbit;}
    }
    ++orbits[n];expanded[n]+=orbit; reps.push_back(best);
  }
  sort(reps.begin(),reps.end());ofstream out(argv[1]);
  for(Mask r:reps)out<<hex<<r<<'\n';
  int64_t nr=0,no=0;
  for(int n=0;n<=18;++n) {
    if(raw[n]!=expanded[n])return 1;
    cout<<n<<" "<<raw[n]<<" "<<orbits[n]<<"\n";nr+=raw[n];no+=orbits[n];
  }
  cout<<"total "<<nr<<" "<<no<<"\n";
}
