#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;using U=uint64_t;
using G=array<U,48>;using Item=vector<array<int,3>>;using Mat=array<array<int,44>,44>;
using M=vector<int>;
vector<Item> links;
int pop(U m){return __builtin_popcountll(m);}
vector<int>bits(U m){vector<int>v;for(;m;m&=m-1)v.push_back(__builtin_ctzll(m));return v;}
void add(G&g,int a,int b){g[a]|=1ULL<<b;g[b]|=1ULL<<a;}
void gen(){for(int a=0;a<5;a++)for(int b=0;b<5;b++)for(int c=0;c<5;c++)for(int d=0;d<5;d++)links.push_back({{0,0,a},{0,1,b},{1,0,c},{1,1,d}});
 for(int s=0;s<2;s++)for(int a=0;a<5;a++)for(int b=a+1;b<5;b++)for(int c=0;c<5;c++)for(int d=c+1;d<5;d++)links.push_back({{0,s,a},{0,s,b},{1,1-s,c},{1,1-s,d}});
}
int id(int g,int a,int j){return 8+10*g+5*a+(j+5)%5;}
void fill(G&g,int l,int r,Item const&it){for(auto [a,b,s]:it)for(int j=0;j<5;j++)add(g,id(l,a,j),id(r,b,j+s));}
bool caps(G&g){for(int i=8;i<48;i+=5)for(int j=8;j<48;j++)if(i!=j&&pop(g[i]&g[j])+((g[i]>>j)&1)>2)return false;return true;}
const int P=1000003;
int mod(int64_t a){return (a%=P)<0?a+P:a;}
int pwr(int x,int n){int y=1;for(;n;n>>=1){if(n&1)y=mod(int64_t(y)*x);x=mod(int64_t(x)*x);}return y;}
bool inverse(G&g,Mat&R){
 int K[44][88]={};for(int i=0;i<44;i++){for(int j=0;j<44;j++)K[i][j]=mod(27*(i==j)-9*int((g[i+4]>>(j+4))&1)+1);K[i][44+i]=1;}
 for(int c=0;c<44;c++){
  int k=c;while(k<44&&!K[k][c])k++;if(k==44)return false;for(int j=c;j<88;j++)swap(K[k][j],K[c][j]);
  int scale=pwr(K[c][c],P-2);for(int j=c;j<88;j++)K[c][j]=mod(int64_t(scale)*K[c][j]);
  for(int i=0;i<44;i++)if(i!=c&&K[i][c]){int v=K[i][c];for(int j=c;j<88;j++)K[i][j]=mod(K[i][j]-int64_t(v)*K[c][j]);}
 }
 for(int i=0;i<44;i++)for(int j=0;j<44;j++)R[i][j]=K[i][44+j];return true;
}
struct Norm{
 G &g;Mat inv;vector<U>C[4];U bad[48]={};int d[48],a[48][48]={},constant;
 Norm(G&gg,Mat const&m):g(gg),inv(m){
  int64_t all=0;
  for(int i=4;i<48;i++){int64_t row=0;for(int j=4;j<48;j++){row+=inv[i-4][j-4];a[i][j]=mod(162LL*inv[i-4][j-4]);}
   all+=row;d[i]=mod(-18*row+81LL*inv[i-4][i-4]);}
  constant=mod(all-28);
  for(int i=4;i<48;i++)for(int j=4;j<48;j++)if(i!=j&&pop(g[i]&g[j])+((g[i]>>j)&1)==2)bad[i]|=1ULL<<j;
  for(int c=0;c<4;c++){auto v=bits(g[c]&~15ULL);for(int i:v)for(int j:v)if(i<j&&!(g[i]>>j&1)&&(g[i]&g[j])==(1ULL<<c))C[c].push_back((1ULL<<i)|(1ULL<<j));assert(C[c].size()==51);}
 }
 bool find(int c,U S,U marked,U ban,int value){
  if(c==4){
   if(mod(value))return false;
   for(int j=4;j<48;j++)if(pop(S&g[j])+((S>>j)&1)>2)return false;
   return true;
  }
  for(auto q:C[c]){
   U news=q&~S;
   if((q&marked)!=(g[c]&S)||(news&ban))continue;
   int v=value;U b=ban,active=S;
   for(U z=news;z;z&=z-1){
    int k=__builtin_ctzll(z);v+=d[k];for(U zz=active;zz;zz&=zz-1)v+=a[k][__builtin_ctzll(zz)];active|=1ULL<<k;b|=bad[k];
   }
   if(find(c+1,active,marked|g[c],b,v))return true;
  }return false;
 }
 bool impossible(){// A single failed required pair rules out the square.
  for(int i=1;i<51;i++){
   auto q=C[0][i];auto v=bits(q);if(!find(1,q,g[0],bad[v[0]]|bad[v[1]],constant+d[v[0]]+d[v[1]]+a[v[0]][v[1]]))return true;
  }return false;
 }
};
int main(int argc,char**argv){
 if(argc<3)return 2;ifstream in(argv[1]);ofstream out(argv[2]);
 G base;for(auto&x:base)in>>x;
 for(int i=0;i<2;i++)for(int j=0;j<10;j++)for(int k=0;k<10;k++){
  base[8+i*10+j]&=~(1ULL<<(28+i*10+k));base[28+i*10+k]&=~(1ULL<<(8+i*10+j));}
 gen();int first=argc>=4?stoi(argv[3]):0,last=argc>=5?stoi(argv[4]):825;
 int total=0,local=0,singular=0,reject=0,unknown=0;
 for(int i=first;i<last;i++)for(int j=0;j<825;j++){
  G g=base;fill(g,0,2,links[i]);fill(g,1,3,links[j]);total++;
  if(!caps(g))continue;local++;
  Mat r;
  if(!inverse(g,r)){singular++;out<<i<<' '<<j<<" singular\n";continue;}
  if(Norm(g,r).impossible())reject++;
  else {out<<i<<' '<<j<<" survives\n";unknown++;}
 }
 cerr<<"pairs "<<total<<" cap-valid "<<local<<" singular-mod-prime "<<singular<<" modular-norm exclusions "<<reject<<" other "<<unknown<<"\n";
}
