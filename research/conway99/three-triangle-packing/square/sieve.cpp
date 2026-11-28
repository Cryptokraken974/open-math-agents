#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 if(argc!=3)return 2;
 ifstream f(argv[1]);ofstream o(argv[2]);array<uint64_t,48> g;vector<int>b;
 for(int i=0;i<48;i++)if(i!=0&&i!=1&&i!=2&&i!=4)b.push_back(i);
 int t,n=0,fail=0;
 while(f>>t){
  for(auto &x:g)f>>x;
  int K[44][44];for(int i=0;i<44;i++)for(int j=0;j<44;j++)K[i][j]=27*(i==j)-9*int((g[b[i]]>>b[j])&1)+1;
  bool neg=false;
  // Each coordinate transformation records a normalized pivot direction. Compute
  // an integer negative vector from any clearly negative diagonal of a Schur complement.
  double L[44][44]={},p[44]={};vector<int>cert;
  for(int i=0;i<44&&!neg;i++){
   for(int j=0;j<=i;j++){
    double s=K[i][j];for(int k=0;k<j;k++)s-=L[i][k]*p[k]*L[j][k];
    if(i==j){p[i]=s;L[i][i]=1;}else{if(abs(p[j])<1e-10)break;L[i][j]=s/p[j];}
   }
   if(p[i]<-1e-7){
    vector<double>x(i+1,0);x[i]=1;
    for(int k=i-1;k>=0;k--)for(int j=k+1;j<=i;j++)x[k]-=x[j]*L[j][k];
    double mx=0;for(auto z:x)mx=max(mx,abs(z));
    for(int scale=2;scale<=524288&&!neg;scale*=2){
     vector<int>v(44,0);for(int j=0;j<=i;j++)v[j]=llround(x[j]*scale/mx);
     int64_t form=0;for(int j=0;j<=i;j++)for(int k=0;k<=i;k++)form+=(int64_t)K[j][k]*v[j]*v[k];
     if(form<0){neg=true;cert=v;}
    }
   }
   if(abs(p[i])<1e-10)break;
  }
  if(neg){o<<t;for(auto v:cert)o<<' '<<v;o<<'\n';fail++;}
  else cerr<<"no negative certificate "<<t<<"\n";n++;
 }
 cerr<<"square cores "<<n<<", negative witnesses "<<fail<<"\n";
}
