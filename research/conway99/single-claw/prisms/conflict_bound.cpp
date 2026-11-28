#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Bits=uint64_t;
constexpr int groups=18, words=60, blocks=28;
int pop(Bits b){return __builtin_popcountll(b);}
using Pairs=array<Bits,blocks>;
struct Option{Bits symbols; Pairs pairs{},bad{},broken{};};
Pairs twin{};
struct State{
 vector<Bits> options;
 int count=0;
};
array<Bits,groups> support{};
array<vector<Option>,groups> domain;
array<array<vector<vector<Bits>>,groups>,groups> compat;
array<int,groups> witness;
unsigned long long nodes=0;long long limit=0;
bool prepare(int group){
 vector<int> rows;
 for(int r=0;r<words;r++)if(support[group]>>r&1)rows.push_back(r);
 if(rows.size()!=20)return false;
 vector<pair<unsigned,int>> tests;
 for(int g=0;g<groups;g++)if(g/3!=group/3){
  unsigned mask=0;
  for(int i=0;i<20;i++)if(support[g]>>rows[i]&1)mask|=1U<<i;
  if(pop(mask)!=(g%3==group%3?4:8))return false;
  tests.push_back({mask,pop(mask)/2});
 }
 for(unsigned signs=0;signs<(1U<<20);signs+=2){
  if(pop(signs)!=10)continue;
  if(any_of(tests.begin(),tests.end(),[&](auto p){return pop(signs&p.first)!=p.second;}))continue;
  Option o{0,{}};
  for(int i=0;i<20;i++){
   if(signs>>i&1)o.symbols|=1ULL<<rows[i];
   for(int j=0;j<i;j++)if(((signs>>i)^(signs>>j))%2==0){
    int idx=rows[i]*(rows[i]-1)/2+rows[j];
    o.pairs[idx/64]|=1ULL<<(idx%64);
   }else{
    int idx=rows[i]*(rows[i]-1)/2+rows[j];
    o.broken[idx/64]|=1ULL<<(idx%64);
    if(signs>>j&1)o.bad[idx/64]|=1ULL<<(idx%64);
   }
  }
  domain[group].push_back(o);
 }
 return true;
}
bool consistent(const Pairs&a,const Pairs&b){for(int x=0;x<blocks;x++)if(a[x]&b[x])return false;return true;}
void setup(){
 for(int g=0;g<groups;g++)for(int h=0;h<groups;h++)if(g!=h){
  int n=(domain[h].size()+63)/64;
  for(auto &a:domain[g]){
   vector<Bits> bit(n);
   for(unsigned i=0;i<domain[h].size();i++)
    if(4*pop(a.symbols & domain[h][i].symbols)==pop(support[g]&support[h]))
     bit[i/64]|=1ULL<<(i%64);
   compat[g][h].push_back(move(bit));
  }
 }
}
using Domains=array<State,groups>;
int best=36;array<int,groups> sel;
string outputFile;int rows0[60][6];
bool dfs(const Domains&cur,const Pairs&once,const Pairs&twice,const Pairs&ties,int depth,int cost){
 nodes++;
 if(limit>0 && nodes>static_cast<unsigned long long>(limit)){cout<<"LIMIT "<<limit<<endl;exit(2);}
 if(depth==groups){best=cost;cout<<"improved conflicts "<<best<<" nodes "<<nodes<<endl;ofstream os(outputFile);for(int i=0;i<60;i++){for(int j=0;j<6;j++){int c=rows0[i][j];os<<2*c+int(domain[3*j+c][sel[3*j+c]].symbols>>i&1)<<" ";}os<<"\n";}return !cost;}
 int g=-1;
 for(int i=0;i<groups;i++)if(cur[i].count>=0 && (g<0 || cur[i].count<cur[g].count))g=i;
 for(unsigned c=0;c<cur[g].options.size();c++)for(Bits vs=cur[g].options[c];vs;vs&=vs-1){
  int idx=64*c+__builtin_ctzll(vs);
  const auto &pq=domain[g][idx].pairs;
  int add=0;for(int k=0;k<blocks;k++)add+=pop(pq[k]&twice[k]);if(cost+add>=best||!consistent(domain[g][idx].bad,ties))continue;
  Pairs o{},t{},tt{};
  for(int k=0;k<blocks;k++){o[k]=once[k]|pq[k];t[k]=twice[k]|(once[k]&pq[k]);tt[k]=ties[k]&~domain[g][idx].broken[k];}
  Domains next;bool good=true;
  for(int j=0;j<groups;j++){
   if(j==g || cur[j].count<0){next[j].count=-1;continue;}
   auto &dst=next[j]; const auto &bits=compat[g][j][idx];dst.options.resize(bits.size());
   for(unsigned k=0;k<bits.size();k++){
    Bits a=cur[j].options[k]&bits[k],b=a;
    if(depth && best-cost-add==1)for(;b;b&=b-1)if(!consistent(domain[j][64*k+__builtin_ctzll(b)].pairs,t))a^=b&-b;
    dst.options[k]=a;dst.count+=pop(a);
   }
   if(!dst.count){good=false;break;}
  }
  sel[g]=idx;if(good&&dfs(next,o,t,tt,depth+1,cost+add)){witness[g]=idx;return true;}
 }
 return false;
}
int main(int argc,char**argv){
 if(argc!=5)return 1; if(argc>2)limit=atoll(argv[2]);
 outputFile=argv[3];if(argc>4)best=atoi(argv[4]);ifstream f(argv[1]);int rows[60][6]{};
 for(int i=0;i<words;i++)for(int j=0;j<6;j++){
  int x;if(!(f>>x)||x<0||x>2)return 1;rows0[i][j]=rows[i][j]=x;support[3*j+x]|=1ULL<<i;
 }
 Domains cur;
 for(int g=0;g<groups;g++){
  if(!prepare(g))return 1;auto&opts=cur[g];opts.count=domain[g].size();
  opts.options.resize((opts.count+63)/64);
  for(int i=0;i<opts.count;i++)opts.options[i/64]|=1ULL<<(i%64);
 }
 cout<<"domain sizes";for(auto &d:domain)cout<<" "<<d.size();cout<<endl;
 for(int i=0;i<words;i++)for(int j=0;j<i;j++)if(equal(rows[i],rows[i]+6,rows[j])){int k=i*(i-1)/2+j;twin[k/64]|=1ULL<<(k%64);}
 setup();
 dfs(cur,{}, {},twin,0,0);
 cout<<"finished search, current threshold "<<best<<", nodes "<<nodes<<endl;
}
