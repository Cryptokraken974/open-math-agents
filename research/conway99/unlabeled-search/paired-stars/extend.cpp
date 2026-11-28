#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;using U=uint64_t;int pop(U a){return __builtin_popcountll(a);}
struct V{int i,j,labels,d[5];};array<V,40>E;int ix[10][10];
int rot(int p,int k){return p>=10?p:5*(p/5)+(p%5+k)%5;}
int mate(int p){return p>=10?21-p:(p+5)%10;}
int rotate(int v,int k){return ix[rot(E[v].i,k)][rot(E[v].j,k)];}
int shift(int m,int k){int r=0;for(int p=0;p<12;p++)if((m>>p)&1)r|=1<<rot(p,k);return r;}
struct Prefix{U core[20]={};int a[20],b[20],lab[20],nstar[20];
 Prefix(istringstream&in,int first,int second){
 for(int j=0;j<4;j++){
  U mask;int am,bm;in>>mask>>am>>bm;assert(in);
  int w=j/2,s=j%2,ms=w?second:first;
  for(int t=0;t<5;t++){
   int q=s*5+t,v=w*10+q,m=s==0?(5+(t+ms)%5):((5+t-ms)%5);
   nstar[v]=(1<<(10*w+m))|(1<<(10*(1-w)+q));lab[v]=(1<<(10+w))|(1<<q);
   a[v]=shift(am,t);b[v]=shift(bm,t);
   for(int c=0;c<40;c++)if((mask>>c)&1)core[v]|=1ULL<<rotate(c,t);
  }
 }}
};
struct Ext{
 const Prefix &p;int y,cap[12],fixed=0,req[20];U cm[40],base=0,forbid=0;
 long long options=0;bool stop=true;
 Ext(const Prefix&P,int Y):p(P),y(Y){
  for(int j=0;j<12;j++)cap[j]=2-(((E[y].labels>>j)&1)||((E[y].labels>>mate(j))&1));
  for(int x=0;x<20;x++)if(p.core[x]>>y&1){fixed|=1<<x;for(int j=0;j<12;j++)cap[j]-=(p.lab[x]>>j)&1;}
 }
 bool check(){
  if(pop(fixed)!=3||*min_element(cap,cap+12)<0)return false;
  for(int x=0;x<20;x++){
   req[x]=2-pop(E[y].labels&p.lab[x])-((fixed>>x)&1)-pop(fixed&p.nstar[x]);
   if(req[x]<0)return false;
  }
  return dfs(0,5,0);
 }
 bool dfs(int start,int k,U use){
  if(k==0){
   int ones=0,twos=0;
   for(int j=0;j<12;j++)if(cap[j]==1)ones|=1<<j;else if(cap[j]==2)twos|=1<<j;
   for(int s=ones;;s=(s-1)&ones){
    int a=twos|s,b=twos|(ones^s);
    if(pop(a)==2&&pop(b)==2){
     bool ok=true;
     for(int x=0;x<20&&ok;x++)ok=a!=p.a[x]&&b!=p.b[x]&&pop(a&p.a[x])+pop(b&p.b[x])==req[x];
     if(ok){options++;if(stop)return true;}
    }
    if(!s)break;
   }
   return false;
  }
  for(int z=start;z+k<=40;z++){if(z==y)continue;int i=E[z].i,j=E[z].j;if(!cap[i]||!cap[j])continue;
   int bits=0;bool fail=false;
   for(int x=0;x<20;x++)if((p.core[x]>>z)&1){bits|=1<<x;if(req[x]==0){fail=true;break;}}
   if(fail)continue;
   cap[i]--;cap[j]--;for(int m=bits;m;m&=m-1)req[__builtin_ctz(m)]--;
   if(dfs(z+1,k-1,use|1ULL<<z)&&stop)return true;
   cap[i]++;cap[j]++;for(int m=bits;m;m&=m-1)req[__builtin_ctz(m)]++;
  }return false;
 }
};
int main(int argc,char**argv){
 int n=0;for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)if(j!=mate(i)){E[n]={i,j,(1<<i)|(1<<j)};ix[i][j]=ix[j][i]=n++;}
 int ms=argc>1?atoi(argv[1]):0;vector<int>orbs;U seen=0;for(int x=0;x<40;x++)if(!(seen>>x&1)){orbs.push_back(x);for(int t=0;t<5;t++)seen|=1ULL<<rotate(x,t);}
 string s,flag;int count=0,surv=0;vector<int>reject(8);
 while(getline(cin,s)){
  istringstream in(s);in>>flag;if(flag!="profile")continue;Prefix p(in,ms,argc>2?atoi(argv[2]):ms);++count;bool good=true;
  for(int i=0;i<8;i++){
   Ext e(p,orbs[i]);if(!e.check()){reject[i]++;cout<<count<<" "<<orbs[i]<<"\n";good=false;break;}
  }
  if(good){surv++;cout<<"survivor "<<s<<"\n";}
 }
 cerr<<"profiles "<<count<<" all eight individual rows possible "<<surv<<" first failure counts";for(auto q:reject)cerr<<" "<<q;cerr<<endl;
}
