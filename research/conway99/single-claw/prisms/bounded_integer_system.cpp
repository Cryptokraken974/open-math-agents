#include <algorithm>
#include <array>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 ifstream in(argv[1]);int np,nf;in>>np>>nf;vector<int> den(np),val(np);vector<vector<int>> c(np,vector<int>(nf));
 for(int i=0;i<np;i++){in>>den[i]>>val[i];for(int j=0;j<nf;j++)in>>c[i][j];}
 vector<int> size(nf+np);
 for(int i=0;i<(int)size.size();i++){in>>size[i];for(int j=0;j<6*size[i];j++){int temp;in>>temp;}}
 vector<int>p(np),f(nf);for(int&i:p)in>>i;for(int&i:f)in>>i;
 vector<int>xs(nf+np);
 vector<int> ord(nf);for(int i=0;i<nf;i++)ord[i]=i;
 sort(ord.begin(),ord.end(),[&](int a,int b){int x=0,y=0;for(int i=0;i<np;i++){x+=abs(c[i][a]);y+=abs(c[i][b]);}return x>y;});
 vector<vector<int>>lo(nf+1,vector<int>(np)),hi=lo;
 for(int j=nf-1;j>=0;j--)for(int i=0;i<np;i++){lo[j][i]=lo[j+1][i]+min(0,4*c[i][ord[j]]);hi[j][i]=hi[j+1][i]+max(0,4*c[i][ord[j]]);}
 auto dfs=[&](auto self,int j,int total)->void{
  if(total<0)return;
  for(int i=0;i<np;i++)if(val[i]<lo[j][i] || val[i]>4*den[i]+hi[j][i])return;
  if(j==nf){
   for(int i=0;i<np;i++){if(val[i]%den[i])return;xs[p[i]]=val[i]/den[i];}
   for(int a:xs)cout<<a;cout<<'\n';return;
  }
  int var=ord[j];for(int x=0;x<=4;x++){
   xs[f[var]]=x;self(self,j+1,total-x*size[f[var]]);
   for(int i=0;i<np;i++)val[i]-=c[i][var];
  }
  for(int i=0;i<np;i++)val[i]+=5*c[i][var];
 };
 dfs(dfs,0,60);
}
