#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Word=uint64_t;
int n=41,prime=1009,e=0,bestsize=8;
int invg[41][82],cost[41][41],lin[41],constant_term;
Word edges[41],legal[41];long long examined[9]={},survived[9]={};int minsize=0;
int mod(long long x){return (x%prime+prime)%prime;}
int inv(int x){int y=1,z=prime-2;while(z){if(z&1)y=mod(y*x);x=mod(x*x);z/=2;}return y;}
int popcount(Word m){return __builtin_popcountll(m);}
int first(Word m){return __builtin_ctzll(m);}
void rec(Word chosen,Word avail,int k,int q){
 if(k>=minsize){
  examined[k]++;
  if(!mod(q)){
    survived[k]++;
    for(Word s=chosen;s;s&=s-1)cout<<first(s)<<' ';
    cout<<'\n';
  }
 }
 if(k==8||k+popcount(avail)<minsize)return;
 while(avail){
  int x=first(avail);Word bit=Word(1)<<x;
  avail^=bit;Word newset=chosen|bit; bool ok=true;
  for(int i=0;i<n;i++)if(popcount(edges[i]&newset)+bool(newset&(Word(1)<<i))>2){ok=false;break;}
  if(!ok)continue;
  int add=lin[x];for(Word v=chosen;v;v&=v-1)add+=cost[x][first(v)];
  rec(newset,avail&legal[x],k+1,mod(q+add));
 }
}
int main(int argc,char**argv){
 if(argc>1)prime=atoi(argv[1]);int v;if(!(cin>>v)||v!=41)return 2;
 int i,j;while(cin>>i>>j){if(i<0||i>=n||j<0||j>=n||i==j||(edges[i]>>j&1U))return 2;edges[i]|=Word(1)<<j;edges[j]|=Word(1)<<i;e++;}
 if(e<88||e>131){cerr<<"seed edge count out of range\n";return 0;}
 minsize=max(0,8-(e-88));
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  invg[i][j]=mod(36*(i==j)+1-12*((edges[i]>>j)&1U));
  if((int)((edges[i]>>j)&1U)+popcount(edges[i]&edges[j])<=1 && i!=j)legal[i]|=Word(1)<<j;
 }
 for(int i=0;i<n;i++)invg[i][n+i]=1;
 for(int i=0;i<n;i++){
  int j=i;while(j<n&&invg[j][i]==0)j++;
  if(j==n){cerr<<"singular modulo "<<prime<<"; choose another prime\n";return 3;}
  if(i!=j)swap(invg[i],invg[j]);int p=inv(invg[i][i]);
  for(int t=0;t<2*n;t++)invg[i][t]=mod(p*invg[i][t]);
  for(int r=0;r<n;r++)if(r!=i){int a=invg[r][i];for(int t=0;t<2*n;t++)invg[r][t]=mod(invg[r][t]-a*invg[i][t]);}
 }
 constant_term=-37;
 for(int i=0;i<n;i++){
  int sum=0;for(int j=0;j<n;j++){int q=invg[i][n+j];sum+=q;cost[i][j]=mod(288*q);}
  constant_term=mod(constant_term+sum);lin[i]=mod(-24*sum+144*invg[i][n+i]);
 }
 Word available=0;for(int i=0;i<n;i++){
  if(popcount(edges[i])>8){cerr<<"degree cap\n";return 0;}
  if(popcount(edges[i])<8)available|=Word(1)<<i;
 }
 rec(0,available,0,mod(constant_term));
 for(int j=minsize;j<=8;j++)cerr<<"size "<<j<<" before norm "<<examined[j]<<" after mod "<<prime<<": "<<survived[j]<<"\n";
}
