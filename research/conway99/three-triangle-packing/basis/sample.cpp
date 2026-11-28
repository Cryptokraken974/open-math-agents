#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
bool A[243][243];int sel[41],adj[41],mask[41][41];
bool positive(){
 double L[41][41]={};
 for(int i=0;i<41;i++)for(int j=0;j<=i;j++){
   double x=1+36*(i==j)-12*A[sel[i]][sel[j]];
   for(int t=0;t<j;t++)x-=L[i][t]*L[j][t];
   if(i==j){if(x<0.000001)return false;L[i][j]=sqrt(x);}else L[i][j]=x/L[j][j];
 }
 return true;
}
int main(int argc,char**argv){
 int z;for(int i=0;i<243;i++)for(int j=0;j<22;j++){cin>>z;A[i][z]=1;}
 vector<pair<int,int>> pairs;vector<int> ext;
 for(int i=1;i<243;i++)if(A[0][i]){
  for(int j=i+1;j<243;j++)if(A[0][j]&&A[i][j])pairs.push_back({i,j});
 }else ext.push_back(i);
 mt19937 rng(9231);long long tested=0;
 for(int it=0;it<atoi(argv[1]);it++){
  shuffle(pairs.begin(),pairs.end(),rng);shuffle(ext.begin(),ext.end(),rng);
  sel[0]=0;sel[1]=pairs[0].first;sel[2]=pairs[0].second;
  for(int i=1;i<=6;++i)sel[2+i]=rng()%2?pairs[i].first:pairs[i].second;
  copy_n(ext.begin(),32,sel+9);
  fill_n(adj,41,0);int e=0;for(int i=0;i<41;i++)for(int j=0;j<i;j++)if(A[sel[i]][sel[j]]){e++;adj[i]++;adj[j]++;}
  if(e<88||*max_element(adj,adj+41)>8)continue;
  tested++;
  if(positive()){
    cerr<<"trial "<<it+1<<" viable by density "<<tested<<" edges "<<e<<"\n";
    cout<<"41\n";for(int i=0;i<41;i++)for(int j=0;j<i;j++)if(A[sel[i]][sel[j]])cout<<j<<" "<<i<<"\n";
    return 0;
  }
 }
 cerr<<"none; tested "<<tested<<"\n";return 1;
}
