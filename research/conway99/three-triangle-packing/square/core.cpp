#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using Ed=pair<int,int>;
using U=uint64_t;
using Gr=array<U,48>;
mt19937 gen(993014);
const U one=1;
int pop(U a){return __builtin_popcountll(a);}
vector<int> elems(U z){vector<int>v;while(z){v.push_back(__builtin_ctzll(z));z&=z-1;}return v;}
void join(Gr&g,int x,int y){g[x]|=one<<y;g[y]|=one<<x;}
bool add(Gr&g,int x,int y){
 if(pop(g[x]&g[y])>=2 || (g[x]>>y&1))return false;
 for(U k=g[x];k;k&=k-1){int j=__builtin_ctzll(k);if(pop(g[j]&g[y])+((g[j]>>y)&1)>=2)return false;}
 for(U k=g[y];k;k&=k-1){int j=__builtin_ctzll(k);if(pop(g[j]&g[x])+((g[j]>>x)&1)>=2)return false;}
 join(g,x,y);return true;
}
bool test(Gr&g,int n,vector<int> centers){
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pop(g[i]&g[j])+((g[i]>>j)&1)>2)return false;
 for(int i:centers){
  if(pop(g[i])!=14)return false;
  for(int j=0;j<n;j++)if(i!=j&&pop(g[i]&g[j])+((g[i]>>j)&1)!=2)return false;
 }
 return true;
}
bool matching(Gr&g,vector<int>v){
 if(v.empty())return true;int x=v.back();v.pop_back();shuffle(v.begin(),v.end(),gen);
 for(size_t i=0;i<v.size();i++){
  int y=v[i];auto h=g; auto w=v;
  if(add(h,x,y)){w.erase(w.begin()+i);if(matching(h,w)){g=h;return true;}}
 }
 return false;
}
Gr initial(vector<Ed> const&l){
 Gr g{};join(g,1,2);join(g,1,4);
 for(int i=0;i<14;i++){join(g,0,i+2);if(!(i%2))join(g,i+2,i+3);}
 vector<int>match;
 for(int j=0;j<12;j++){auto [p,q]=l[j];join(g,1,16+j);join(g,2+p,16+j);join(g,2+q,16+j);if(p!=0&&p!=2&&q!=0&&q!=2)match.push_back(16+j);}
 assert(matching(g,match));assert(test(g,28,{0,1}));return g;
}
vector<int> tags(Gr const&g,int c,int v){vector<int>w;for(auto p:elems(g[c]))if(p!=v&&!(g[p]>>v&1)&&((g[v]&g[p])==(one<<c)))w.push_back(p);return w;}
bool star(Gr&g,int c,int start){
 auto p=tags(g,0,c),q=tags(g,1,c);if(p.size()!=10||q.size()!=10)return false;
 for(int i=0;i<10;i++)if(!add(g,start+i,c)||!add(g,start+i,p[i]))return false;
 vector<int> mapped(10);iota(mapped.begin(),mapped.end(),start);
 auto permute=[&](auto&&self,Gr&h,vector<int>w,int i)->bool{
  if(w.empty())return true;
  shuffle(w.begin(),w.end(),gen);
  for(int j=0;j<int(w.size());j++){auto k=h;if(!add(k,start+i,w[j]))continue;
   auto a=w;a.erase(a.begin()+j);if(self(self,k,a,i+1)){h=k;return true;}
  }return false;
 };
 if(!permute(permute,g,q,0))return false;
 return matching(g,mapped);
}
struct Factor {
 int left[10],right[10];int steps=0;
 bool solve(Gr&g, int target){
  if(++steps>500)return false;
  if(!target)return true;
  int ix=-1,best=99;vector<int>options;
  for(int i=0;i<10;i++)if(left[i]){
   vector<int>o;for(int j=0;j<10;j++)if(right[j]&&!(g[28+i]>>(38+j)&1)){
    auto h=g;if(add(h,28+i,38+j))o.push_back(j);
   }
   int slack=int(o.size())-left[i];if(slack<0)return false;
   if(slack<best){best=slack;ix=i;options=o;}
  }
  shuffle(options.begin(),options.end(),gen);
  for(int j:options){auto h=g;bool ok=add(h,28+ix,38+j);assert(ok);
   left[ix]--;right[j]--;if(solve(h,target-1)){g=h;return true;}left[ix]++;right[j]++;
  }return false;
 }
 bool run(Gr&g){
  int a=0,b=0;
  for(int i=0;i<10;i++){left[i]=2-pop(g[28+i]&g[4]);right[i]=2-pop(g[38+i]&g[2]);assert(left[i]>=0&&right[i]>=0);a+=left[i];b+=right[i];}
  return a==b&&solve(g,a);
 }
};
vector<vector<Ed>> lifts(vector<Ed> row){
 vector<vector<Ed>>ls;array<int,12>c;
 for(int p=0;p<12;p++)c[p]=1+(p>=4);for(auto [i,j]:row){c[i]--;c[j]--;}
 for(int a=0;a<12;a++)for(int b=a+1;b<12;b++){
  auto d=c;d[a]--;d[b]--;if(*min_element(d.begin(),d.end())<0||*max_element(d.begin(),d.end())>1)continue;
  int s=-1,t=-1;for(int j=0;j<12;j++)if(d[j]){if(s<0)s=j;else t=j;}assert(t>=0);if(Ed{a,b}>Ed{s,t})continue;
  auto l=row;for(auto e:vector<Ed>{{a,12},{b,12},{s,13},{t,13}})l.push_back(e);ls.push_back(l);
 }return ls;
}
int main(int argc,char**argv){
 if(argc<4)return 2;int limit=argc>=5?stoi(argv[4]):100;
 ifstream rows(argv[1]),selected(argv[2]);ofstream out(argv[3]);
 vector<Ed>pts;for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)if(i/2!=j/2 && Ed{i,j}!=Ed{0,2})pts.emplace_back(i,j);
 vector<vector<Ed>>rs;int tag;
 while(rows>>tag){vector<Ed>v;for(int j=0,i;j<8;j++){rows>>i;v.push_back(pts[i]);}rs.push_back(v);}
 int n=0,won=0,got38=0;while(selected>>tag){
  auto ls=lifts(rs.at(tag));gen.seed(8956+tag);bool found=false,third=false;
  for(int t=0;t<limit&&!found;t++){
   auto g=initial(ls[gen()%ls.size()]);if(!star(g,2,28))continue;assert(test(g,38,{0,1,2}));third=true;
   if(!star(g,4,38))continue;
   Factor f;if(!f.run(g))continue;
   assert(test(g,48,{0,1,2,4}));out<<tag;for(auto a:g)out<<' '<<a;out<<'\n';found=true;
  }
  if(!found)cerr<<"unresolved "<<tag<<" third "<<third<<"\n";
  got38+=third;won+=found;if(++n%200==0)cerr<<"progress "<<n<<" "<<won<<"\n";
 }
 cerr<<"rows "<<n<<" stars38 "<<got38<<" squares48 "<<won<<"\n";
}
