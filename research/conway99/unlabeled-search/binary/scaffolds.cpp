#include <cstdio>
#include <array>
#include <vector>
#include <map>
#include <algorithm>
#include <cstdint>
using namespace std;
using M=array<int,12>;
int v[12], tot=0, type[12],degB[12];
M U,V,F,I;vector<int>b4;
map<array<int,6>,vector<M>> g;long long np=0,nf=0,ns=0;
void genM(int mask){
 if(!mask){
  array<int,6> a;int k=0;for(int i=0;i<12;i++)if(i<U[i])a[k++]=v[i]^v[U[i]];
  sort(a.begin(),a.end());g[a].push_back(U); return;
 }
 int i=__builtin_ctz(mask);mask^=1<<i;
 for(int w=mask;w;w&=w-1){
  int j=__builtin_ctz(w);if(type[i]&type[j])continue;
  U[i]=j;U[j]=i;genM(mask^(1<<j));
 }
}
struct PairOpt{int p,h,q,k;};
vector<vector<PairOpt>> opts;
bool ok(int p,int q){
 for(int B:b4)if(((B>>p)&1)+((B>>U[p])&1)+((B>>q)&1)!=1||((B>>q)&1)+((B>>V[q])&1)+((B>>p)&1)!=1)return false;
 return true;
}
void checkF(int depth,int used){
 if(depth==6){nf++;
  for(int q=0;q<12;q++)if((v[I[q]]^v[I[V[q]]]^v[U[I[q]]]^v[V[q]])!=tot)return;
  ns++;if(true){
  printf("candidate");for(auto M:{U,V,F}){printf(" /");for(int p:M)printf(" %d",p);}puts("");}return;
 }
 for(auto o:opts[depth]){
  int bits=(1<<o.q)|(1<<o.k);if(used&bits)continue;F[o.p]=o.q;F[o.h]=o.k;I[o.q]=o.p;I[o.k]=o.h;
  checkF(depth+1,used|bits);
 }
}
void enumF(){
 opts.clear();for(int p=0;p<12;p++)if(p<U[p]){
  int h=U[p];vector<PairOpt> options;
  for(int q=0;q<12;q++)if(ok(p,q))for(int k=0;k<12;k++)if(k!=q&&ok(h,k)&&
   (v[q]^v[k]^v[V[q]]^v[h])==tot&&(v[q]^v[k]^v[V[k]]^v[p])==tot)
    options.push_back({p,h,q,k});
  if(options.empty())return;opts.push_back(options);
 }
 sort(opts.begin(),opts.end(),[](auto&a,auto&b){return a.size()<b.size();});
 checkF(0,0);
}
int main(int argc,char**argv){
 if(argc!=13)return 2;
 for(int i=0;i<12;i++){v[i]=atoi(argv[i+1]);tot^=v[i];}
 int bound=*max_element(v,v+12)<16?16:32;
 for(int b=1;b<bound;b++){int m=0;for(int i=0;i<12;i++)if(__builtin_parity(v[i]&b))m|=1<<i;if(__builtin_popcount(m)==4)b4.push_back(m);}
 for(int i=0;i<12;i++){for(int j=0;j<(int)b4.size();j++)if(b4[j]>>i&1)type[i]|=1<<j;}
 genM(4095);
 for(auto &p:g)for(auto &a:p.second)for(auto &b:p.second){U=a;V=b;np++;enumF();}
 printf("matching pairs %lld; forward %lld both %lld\n",np,nf,ns);
}
