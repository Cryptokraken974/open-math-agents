#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
using namespace std;
bool gridless=false;
int A[12],score[12][12],order_[12],assigned[12],label[12],axes[12],count_[12][6];
int pc(int a){return __builtin_popcount((unsigned)a);}
bool rec(int depth,int free){
 if(depth==12){
  for(int ax : {3,5,6}){
   int n=0;
   for(int i=0;i<12;i++)if(axes[assigned[i]]==ax)
    for(int j=0;j<i;j++)if((A[i]>>j&1)&&axes[assigned[j]]==ax)++n;
   if(n==3||n>4||(gridless&&n==4))return false;
  }
  return true;
 }
 int x=order_[depth];
 for(int a=free;a;a&=a-1){
  int v=__builtin_ctz((unsigned)a);if(depth==0&&v!=0)continue;
  bool ok=true;int q=0;
  for(int t=0;t<depth;t++){
   int y=order_[t],w=assigned[y];if(score[x][y]+pc(label[v]&label[w])>2){ok=false;break;}
   if(((A[x]>>y)&1)==0)continue;
   for(int k=0;k<6;k++)if((label[v]>>k&1)&&count_[y][k]+1>2-((axes[w]>>(k/2))&1)){ok=false;break;}
   if(!ok)break;
   q|=1<<y;
  }
  if(!ok)continue;
  int h[6]={};for(int b=q;b;b&=b-1){int y=__builtin_ctz((unsigned)b);for(int k=0;k<6;k++)h[k]+=(label[assigned[y]]>>k)&1;}
  for(int k=0;k<6;k++)if(h[k]>2-((axes[v]>>(k/2))&1))ok=false;
  if(!ok)continue;
  for(int k=0;k<6;k++)count_[x][k]=h[k];
  for(int b=q;b;b&=b-1){int y=__builtin_ctz((unsigned)b);for(int k=0;k<6;k++)count_[y][k]+=(label[v]>>k)&1;}
  assigned[x]=v;
  if(rec(depth+1,free^(1<<v)))return true;
  for(int b=q;b;b&=b-1){int y=__builtin_ctz((unsigned)b);for(int k=0;k<6;k++)count_[y][k]-=(label[v]>>k)&1;}
 }
 return false;
}
int main(int argc,char**argv){
 if(argc!=3&&argc!=4)return 2;gridless=argc==4;
 ifstream f(argv[1]);ofstream out(argv[2]);string l;int cnt[11][4]={},v=0;
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)if(i/2!=j/2){label[v]=(1<<i)|(1<<j);axes[v++]=(1<<(i/2))|(1<<(j/2));}
 while(getline(f,l)){
  if(l.empty()||l[0]!=75)continue;
  fill(A,A+12,0);int bits=0,m=0;bool ok=true;
  for(int j=1;j<12;j++)for(int i=0;i<j;i++,bits++)if((l[1+bits/6]-63)>>(5-bits%6)&1){A[i]|=1<<j;A[j]|=1<<i;m++;}
  if(gridless&&m>8)continue;
  cnt[m][0]++;
  for(int i=0;i<12;i++)if(pc(A[i])>4)ok=false;
  if(!ok)continue;
  cnt[m][1]++;
  for(int i=0;i<12;i++)for(int j=0;j<i;j++){score[i][j]=score[j][i]=pc(A[i]&A[j])+((A[i]>>j)&1);if(score[i][j]>2)ok=false;}
  if(!ok)continue;
  cnt[m][2]++;
  iota(order_,order_+12,0);
  sort(order_,order_+12,[](int i,int j){return pc(A[i])>pc(A[j]);});
  for(auto &row:count_)fill(row,row+6,0);
  if(rec(0,(1<<12)-1)){cnt[m][3]++;out<<l;for(int a:assigned)out<<' '<<a;out<<'\n';}
 }
 for(int i=0;i<=10;i++){cout<<i;for(auto a:cnt[i])cout<<' '<<a;cout<<'\n';}
}
