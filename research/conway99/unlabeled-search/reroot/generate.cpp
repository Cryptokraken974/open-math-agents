#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using U=uint64_t;
using Pair=pair<int,int>;
int idx[14][14],pairIndex[12][12],nEdges=0;
vector<Pair> pts;
vector<array<int,12>> perm;
U lut[768][8][256];
map<U,int> where;
int swaps(int p,int g){return p/2==g ? 12+p%2 : (p/2==6 ? 2*g+p%2:p);}
U norm(U x){
 U best=~U(0);
 for(int i=0;i<768;i++){
  U k=lut[i][0][x&255]|lut[i][1][(x>>8)&255]|lut[i][2][(x>>16)&255]|lut[i][3][(x>>24)&255]|lut[i][4][(x>>32)&255]|lut[i][5][(x>>40)&255]|lut[i][6][(x>>48)&255]|lut[i][7][x>>56];
  if(k<best)best=k;
 }
 return best;
}
bool keep_orientation(const vector<Pair>& ext) {
 vector<vector<int>> g(26);
 int right1=-1,right2=-1;
 for(int h=0;h<12;h++){
  for(int p:{ext[h].first,ext[h].second}){
   if(p==0){right1=14+h;continue;}if(p==2){right2=14+h;continue;}
   g[p].push_back(14+h);g[14+h].push_back(p);
  }
 }
 auto path=[&](int v){
  int prev=-1,length=0;
  while(true){
   int next=-1;for(int p:g[v])if(p!=prev){next=p;break;}
   if(next==-1)break;
   prev=v;v=next;length++;
  }
  return make_pair(v,length);
 };
 auto [tip1,left]=path(1);if(tip1!=3)return true;
 auto [tip2,right]=path(right1);assert(tip2==right2);return left<=right;
}
int main(int argc,char**argv){
 if(argc<3)return 2;
 for(int i=0;i<12;i++) for(int j=i+1;j<12;j++) if(i/2!=j/2 && !(i==0&&j==2)){pairIndex[i][j]=pairIndex[j][i]=nEdges++;pts.emplace_back(i,j);}
 array<int,4>gs={2,3,4,5};do{
  for(int flip=0;flip<16;flip++)for(int ex=0;ex<2;ex++){
   array<int,12>p;
   for(int i=0;i<12;i++)p[i]=i<4 ? (ex?(i^2):i) : (2*gs[i/2-2]+((i%2)^((flip>>(i/2-2))&1)));
   perm.push_back(p);
  }
 }while(next_permutation(gs.begin(),gs.end()));
 for(int k=0;k<768;k++)for(int b=0;b<8;b++)for(int m=1;m<256;m++){
  int j=__builtin_ctz(unsigned(m)),v=b*8+j;
  if(v>=nEdges)continue;
  auto [a,c]=pts[v];lut[k][b][m]=lut[k][b][m^(1<<j)]|(U(1)<<pairIndex[perm[k][a]][perm[k][c]]);
 }
 vector<vector<Pair>> reps; ifstream f(argv[1]);int num;
 while(f>>num){vector<Pair>r;U mask=0;for(int i=0,v;i<8;i++){f>>v;r.push_back(pts[v]);mask|=U(1)<<v;}assert(where.emplace(norm(mask),reps.size()).second);reps.push_back(r);}
 int lifts=0;
 set<vector<int>> blocks;
 for(int i=0;i<int(reps.size());i++){
  auto L=reps[i];int cap[12],s=0,d=0;
  for(int p=0;p<12;p++)cap[p]=1+(p>=4);
  for(auto [a,b]:L){--cap[a];--cap[b];}
  for(int p=0;p<12;p++){if(cap[p]==1)s|=1<<p;if(cap[p]==2)d|=1<<p;}
  for(int sub=s;;sub=(sub-1)&s){
   int A=sub|d,B=(s^sub)|d;
   if(__builtin_popcount(unsigned(A))==2 && __builtin_popcount(unsigned(B))==2 && A<=B){
    lifts++;auto ext=L;
    for(int p=0;p<12;p++){if(A>>p&1)ext.emplace_back(p,12);if(B>>p&1)ext.emplace_back(p,13);}
    int t=0,h=0;
    int adj[14]={};
    for(auto [a,b]:ext){adj[a]|=1<<b;adj[b]|=1<<a;if((a==0&&b==3)||(a==1&&b==2))h++;}
    for(int j=0;j<14;j+=2)t+=__builtin_popcount(unsigned(adj[j]&adj[j+1]));
    bool eligible=t>=(3-h)/2;
    if(h!=1 && t==(2-h)/2)eligible=keep_orientation(ext);
    if(h==2 && t>0)eligible=true;
    if(argc>3 && !eligible){if(!sub)break;continue;}
    vector<int> choices;
    for(int g=2;g<=6;g++){
     U mask=0;
     for(auto [a,b]:ext)if(a/2!=g&&b/2!=g)mask|=U(1)<<pairIndex[swaps(a,g)][swaps(b,g)];
     choices.push_back(where.at(norm(mask)));
    }
    sort(choices.begin(),choices.end());choices.erase(unique(choices.begin(),choices.end()),choices.end());blocks.insert(choices);
   }
   if(!sub)break;
  }
 }
 ofstream fo(argv[2]);map<int,int>hist;
 for(auto&v:blocks){hist[v.size()]++;for(auto z:v)fo<<z<<' ';fo<<'\n';}
 cout<<"raw row-orbit lifts "<<lifts<<" projection signatures "<<blocks.size()<<"\n";for(auto [k,n]:hist)cout<<k<<" chart options: "<<n<<" signatures\n";
}
