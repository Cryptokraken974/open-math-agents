#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
array<int,15> capacity;
vector<array<int,3>> lines;
array<array<int,3>,15> vals;
long long result=0,nodes=0; ofstream resultfile;
void dfs(vector<int> cols){
 nodes++;
 if(cols.empty()){result++;for(int a=0;a<15;a++)for(int b=0;b<3;b++)resultfile<<char(48+vals[a][b]);resultfile<<"\n";return;}
 int best=8,bi=-1;
 for(int c:cols){
  auto e=lines[c];int options=0;
  for(int i=0;i<=min(2,capacity[e[0]]);i++)for(int j=0;j<=min(2-i,capacity[e[1]]);j++)if(2-i-j<=capacity[e[2]])options++;
  if(options<best){best=options;bi=c;}
 }
 if(best==0)return;cols.erase(find(cols.begin(),cols.end(),bi));
 auto e=lines[bi];
 for(int i=0;i<=min(2,capacity[e[0]]);i++)for(int j=0;j<=min(2-i,capacity[e[1]]);j++){
  int k=2-i-j;if(k>capacity[e[2]])continue;
  vals[bi]={i,j,k};capacity[e[0]]-=i;capacity[e[1]]-=j;capacity[e[2]]-=k;
  dfs(cols);
  capacity[e[0]]+=i;capacity[e[1]]+=j;capacity[e[2]]+=k;
 }
}
int main(int argc,char**argv){
 ifstream f(argv[1]);for(int i=0;i<15;i++){array<int,3>x;for(auto&j:x)f>>j;lines.push_back(x);}
 int type=0;while(f>>capacity[0]){for(int i=1;i<15;i++)f>>capacity[i];
 vector<int> cols;for(int i=0;i<15;i++)cols.push_back(i);
 nodes=0;result=0;resultfile.open("traw"+to_string(type++)+".txt");dfs(cols);resultfile.close();cout<<result<<" nodes "<<nodes<<endl;}
}
