#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using u64=uint64_t;
using i64=long long;
unsigned char mult[40][40];
int invs[40],invm[101];
u64 rows[40];
i64 total=0,cap=0,multok=0,momok=0;
int tableid;
int rankat(int t){
 int A[40][40]={};
 for(int x=0;x<40;x++)for(int y=0;y<40;y++)A[x][y]=int((rows[x]>>y)&1)+int(x==y)*t;
 int r=0;
 for(int j=0;j<40;j++){
   int z=r;while(z<40&&!A[z][j])z++;
   if(z==40)continue;
   if(z!=r)for(int v=j;v<40;v++)swap(A[r][v],A[z][v]);
   for(int i=r+1;i<40;i++)if(A[i][j]){
      int h=A[i][j]*invm[A[r][j]]%101;
      for(int v=j;v<40;v++)A[i][v]=(A[i][v]+10100-h*A[r][v])%101;
   }
   r++;
 }
 return r;
}
void inspect(const vector<int>& S){
 total++;
 for(int x=0;x<40;x++){rows[x]=0;for(int s:S)rows[x]|=u64(1)<<mult[x][s];}
 for(int y=1;y<40;y++)if(__builtin_popcountll(rows[0]&rows[y])+((rows[0]>>y)&1)>2)return;
 cap++;
 if(rankat(100)>39||rankat(1)>38)return;
 multok++;
 cout<<tableid;for(int s:S)cout<<" "<<s;cout<<"\n";
}
void explore(const vector<vector<int>>& orbs,int i,vector<int>& S){
 if(S.size()==5){inspect(S);return;}
 for(int j=i;j<int(orbs.size());j++){
   if(S.size()+orbs[j].size()>5)continue;
   for(int v:orbs[j])S.push_back(v);
   explore(orbs,j+1,S);
   for(int v:orbs[j])S.pop_back();
 }
}
int main(){
 for(int x=1;x<=100;x++)for(int y=1;y<=100;y++)if(x*y%101==1)invm[x]=y;
 for(tableid=1;tableid<=14;tableid++){
  ifstream f("tables/"+to_string(tableid)+".bin",ios::binary);
  if(!f.read(reinterpret_cast<char*>(mult),1600))return 2;
  vector<vector<int>> orbs;
  for(int x=1;x<40;x++)for(int y=x;y<40;y++)if(mult[x][y]==0)orbs.push_back(x==y?vector<int>{x}:vector<int>{x,y});
  vector<int>S;total=cap=multok=0;explore(orbs,0,S);
  cerr<<tableid<<" "<<total<<" "<<cap<<" "<<multok<<"\n";
 }
}
