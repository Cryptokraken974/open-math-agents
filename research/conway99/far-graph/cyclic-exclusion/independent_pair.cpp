#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std; using U=uint64_t;
int pc(U v){return __builtin_popcountll(v);}
struct Choice{U neighbors;int a,b;};
struct Model{
 array<int,60> em{},lo{},hi{};int id[12][12]{},ax[12]{},bx[12]{},known[12]{},tag[60]{};
 U N[12]{},fr=0,forced=0;
 int upper[12]{},demand[12]{},y=0;vector<int> vars;
 vector<Choice> solutions;
 Model(istream&in){
  int n=0;for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)if(j-i!=6){
   id[i][j]=id[j][i]=n;lo[n]=i;hi[n]=j;em[n++]=(1<<i)|(1<<j);}
  string word;in>>word;assert(word=="D");
  for(int z=0;z<8;z++){int p,q;char c;in>>p>>c>>q;assert(c=='-');for(int t=0;t<12;t++)N[t]|=1ULL<<id[(p+t)%12][(q+t)%12];}
  in>>word;assert(word=="AB");
  for(int t=0;t<12;t++){char c;in>>ax[t]>>c>>bx[t];assert(c==',');
   known[t]=id[t][(t+1)%12];fr|=1ULL<<known[t];
   for(int z=0;z<60;z++)if(N[t]>>z&1)tag[z]|=1<<t;}
 }
 void split(U chosen){
  int single=0,doub=0;
  for(int i=0;i<12;i++){if(upper[i]==1)single|=1<<i;else if(upper[i]==2)doub|=1<<i;}
  for(int s=single;;s=(s-1)&single){
   int a=doub|s,b=doub|(s^single);
   if(pc(a)==2&&pc(b)==2&&find(ax,ax+12,a)==ax+12&&find(bx,bx+12,b)==bx+12){
    bool ok=true;
    for(int t=0;t<12;t++)if(pc(a&ax[t])+pc(b&bx[t])!=demand[t]){ok=false;break;}
    if(ok)solutions.push_back({chosen,a,b});
   }
   if(s==0)break;
  }
 }
 void explore(int start,int todo,U chosen){
  if(!todo){split(chosen);return;}
  for(int j=start;j+todo<=int(vars.size());j++){
   int z=vars[j];if(!upper[lo[z]]||!upper[hi[z]])continue;
   bool ok=true;for(int r=tag[z];r;r&=r-1)if(!demand[__builtin_ctz(r)]){ok=false;break;}
   if(!ok)continue;
   --upper[lo[z]];--upper[hi[z]];
   for(int r=tag[z];r;r&=r-1)--demand[__builtin_ctz(r)];
   explore(j+1,todo-1,chosen|(1ULL<<z));
   for(int r=tag[z];r;r&=r-1)++demand[__builtin_ctz(r)];
   ++upper[lo[z]];++upper[hi[z]];
  }
 }
 vector<Choice> rows(int mask){
  auto it=find(em.begin(),em.end(),mask);assert(it!=em.end());y=it-em.begin();
  forced=0;vars.clear();solutions.clear();
  for(int t=0;t<12;t++)if(N[t]>>y&1)forced|=1ULL<<known[t];
  for(int p=0;p<12;p++)upper[p]=2-((mask>>p&1)||(mask>>((p+6)%12)&1));
  for(int t=0;t<12;t++)demand[t]=2-pc(mask&em[known[t]])-pc(forced&N[t])-int(N[t]>>y&1);
  for(int z=0;z<60;z++)if(forced>>z&1){upper[lo[z]]--;upper[hi[z]]--;}
  for(int z=0;z<60;z++)if(z!=y&&!(fr>>z&1))vars.push_back(z);
  if(*min_element(upper,upper+12)>=0&&*min_element(demand,demand+12)>=0)explore(0,8-pc(forced),forced);
  return solutions;
 }
 bool match(int x,int y,const Choice&a,const Choice&b){
  int e=(a.neighbors>>y)&1;
  return e==int((b.neighbors>>x)&1)&&a.a!=b.a&&a.b!=b.b&&e+pc(em[x]&em[y])+pc(a.neighbors&b.neighbors)+pc(a.a&b.a)+pc(a.b&b.b)==2;
 }
};
int replay_single(const char* verdict){
 ifstream w(verdict);string a,b;int n=0,s=0;long long checked=0;
 while(getline(cin,a)){
  istringstream l(a);string mark;int i;l>>mark;if(mark!="candidate")continue;l>>i;
  assert(getline(w,b));istringstream r(b);if(b.rfind("survivor ",0)==0){assert(b=="survivor "+a);s++;continue;}
  int j,t,d;r>>j>>t>>d;assert(i==j);Model m(l);
  int mask=(1<<t)|(1<<((t+d)%12));assert(m.rows(mask).empty());n++;
  if(n%2000==0)cout<<"verified "<<n<<endl;
 }
 assert(!getline(w,b));cout<<"verified "<<n<<" single certificates and "<<s<<" marked survivors"<<endl;return 0;
}
int main(int argc,char**argv){
 if(argc==3&&string(argv[1])=="single")return replay_single(argv[2]);
 if(argc!=3)return 2;ifstream prof(argv[1]),w(argv[2]);string a,b;int n=0;long long counts=0;
 while(getline(prof,a)){
  assert(getline(w,b));istringstream l(a),r(b);string mark;int i,j,x,y,na,nb;
  l>>mark>>i;assert(mark=="candidate");r>>mark>>j>>x>>y>>na>>nb;assert(mark=="pair"&&i==j);
  Model m(l);auto s=m.rows(x);int xi=m.y;auto t=m.rows(y);int yi=m.y;
  assert((int)s.size()==na&&na>0&&(int)t.size()==nb&&nb>0);
  for(auto& X:s)for(auto& Y:t){assert(!m.match(xi,yi,X,Y));counts++;}
  n++;if(n%64==0)cout<<"checked "<<n<<endl;
 }
 assert(!getline(w,b));cout<<"verified "<<n<<" pair certificates; compared "<<counts<<" pairs of neighborhood choices"<<endl;
}
