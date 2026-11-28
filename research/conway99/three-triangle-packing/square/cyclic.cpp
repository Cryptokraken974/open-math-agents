#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using C=complex<double>;using U=uint64_t;
using Gr=array<U,48>;
using Es=vector<array<int,3>>;
int id(int i,int bit,int j){return 8+10*i+5*bit+(j+5)%5;}
void add(Gr&H,int a,int b){H[a]|=1ULL<<b;H[b]|=1ULL<<a;}
mt19937 rng(5614);
int mod(int n){return rng()%n;}
int main(int argc,char**argv){
 int loops=argc>=2?stoi(argv[1]):100000;
 Es fixed;for(int i=0;i<4;i++)fixed.push_back({2*i,2*i+1,0});
 Gr base{};for(int i=0;i<4;i++){
  add(base,i,(i+1)%4);add(base,i,4+i);add(base,(i+1)%4,4+i);if(i<2)add(base,4+i,6+i);
  for(int j=0;j<10;j++)add(base,i,8+10*i+j);
 }
 C roots[5];for(int k=0;k<5;k++)roots[k]=polar(1.0,2*acos(-1.0)*k/5);
 int local=0,pass=0,first=0;
 for(int itr=0;itr<loops;itr++){
  Es ed=fixed;
  for(int i=0;i<4;i++){
   int parity=mod(2);for(int bit=0;bit<2;bit++)ed.push_back({2*i+bit,2*((i+1)%4)+(bit^parity),mod(5)});
  }
  for(int i=0;i<2;i++){
   int profile=1; // one shift in every sign block
   for(int bit=0;bit<2;bit++)for(int b=0;b<2;b++)ed.push_back({2*i+bit,2*(i+2)+b,mod(5)});
  }
  Gr H=base;
  for(auto [u,v,s]:ed)for(int j=0;j<5;j++)add(H,id(u/2,u%2,j),id(v/2,v%2,j+s));
  bool ok=true;for(int i=8;i<48&&ok;i++)for(int j=8;j<i;j++)if(__builtin_popcountll(H[i]&H[j])+((H[i]>>j)&1)>2){ok=false;break;}
  if(!ok)continue;local++;
  bool keep=true;
  // Cheap Hermitian positive-definiteness test on the nontrivial Fourier characters.
  for(int k=1;k<=2&&keep;k++)for(int sign: {1,-1}){
   C M[8][8]={};for(int i=0;i<8;i++)M[i][i]=(sign==1?3:4)+1e-7;
   for(auto [u,v,s]:ed){auto t=double(-sign)*roots[k*s%5];M[u][v]+=t;M[v][u]+=conj(t);}
   for(int i=0;i<8&&keep;i++){
    if(M[i][i].real()<1e-9){keep=false;break;}double inv=1/M[i][i].real();
    for(int u=i+1;u<8;u++)for(int v=i+1;v<8;v++)M[u][v]-=M[u][i]*M[i][v]*inv;
   }
  }
  if(keep){pass++;if(!first){first=itr+1;for(int i=0;i<48;i++)cout<<H[i]<<(i==47?'\n':' ');}}
 }
 cerr<<"restricted cyclic square seeds "<<loops<<"; local pair caps "<<local<<"; both nontrivial Fourier bands "<<pass<<"; first at "<<first<<"\n";
}
