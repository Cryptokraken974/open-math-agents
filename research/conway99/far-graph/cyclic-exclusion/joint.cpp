#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using u64=uint64_t;
using u32=uint32_t;
using counts=array<int,24>;
int pop(u64 x){ return __builtin_popcountll(x); }
int bit(u64 x){ return __builtin_ctzll(x); }
int shift(int v,int t){return (v<<t|v>>(12-t))&4095;}
struct Option{int plus,minus; u64 far;};
struct Partial{
 array<int,60> label;
 array<int,12> plus,minus,centres;
 array<u64,12> known{};
 array<u32,60> tags{};
 array<u64,24> bytag{};
 int lut[4096]{};
 u64 inside=0;
 Partial(int aa,int bb,const vector<pair<int,int>>& seed){
  int n=0;
  for(int a=0;a<12;++a)for(int b=a+1;b<12;++b)if(b-a!=6){
   int v=(1<<a)|(1<<b); lut[v]=n;label[n++]=v;
  }
  assert(n==60);
  for(int t=0;t<12;t++){
   int cm=shift(3,t);
   centres[t]=lut[cm];inside|=u64(1)<<centres[t];plus[t]=shift(aa,t);minus[t]=shift(bb,t);
   for(auto [a,b]:seed)known[t]|=u64(1)<<lut[shift((1<<a)|(1<<b),t)];
   assert(pop(known[t])==8);
  }
  for(int e=0;e<60;e++){
   tags[e]=label[e];
   for(int j=0;j<12;j++)if(known[j]>>e&1)tags[e]|=1u<<(12+j);
   for(u32 m=tags[e];m;m&=m-1)bytag[bit(m)]|=u64(1)<<e;
  }
 }
 // Multi-cover DFS: branch on the most constrained unmet coordinate, independently
 // of the enumeration order of the labels. A tag demand is at most two.
 void cover(u32 need,u32 doubled,u64 available,int left,Option o,vector<Option>& out) const {
  if(left==0 || need==0){if(left==0&&need==0)out.push_back(o);return;}
  int chosen=-1,slack=100;
  for(u32 m=need;m;m&=m-1){
   int k=bit(m), n=pop(available&bytag[k])-1-int(doubled>>k&1);
   if(n<0)return;
   if(n<slack){slack=n;chosen=k;}
  }
  u64 next=available & bytag[chosen];
  while(next){
   int e=bit(next);next &= next-1;available &= ~(u64(1)<<e);
   auto v=tags[e];if((v&~need)!=0)continue;
   u32 small=need & ~(v&~doubled),two=doubled&~v;
   u64 ok=available;
   for(u32 m=need&~small;m;m&=m-1)ok &= ~bytag[bit(m)];
   Option candidate=o;candidate.far|=u64(1)<<e;cover(small,two,ok,left-1,candidate,out);
  }
  return;
 }
 int forced_count(int d)const {
  int k=lut[1|(1<<d)];int f=0;for(u64 v:known)f+=int(v>>k&1);return f;
 }
 vector<Option> domains(int d,int at=0) const {
  vector<Option> out;
  int xm=shift(1|(1<<d),at),x=lut[xm];
  counts bulk{};
  for(int z=0;z<12;z++){
   bulk[z]=2-((xm|shift(xm,6))>>z&1);
   bulk[12+z]=2-pop(xm&label[centres[z]])-int(known[z]>>x&1);
  }
  u64 forced=0;
  for(int z=0;z<12;z++)if(known[z]>>x&1)forced|=u64(1)<<centres[z];
  for(u64 list=forced;list;list&=list-1){
   for(u32 m=tags[bit(list)];m;m&=m-1)--bulk[bit(m)];
  }
  auto available=((u64(1)<<60)-1) & ~inside & ~(u64(1)<<x);
  for(int p=0;p<12;p++)for(int q=p+1;q<12;q++){
   int a=(1<<p)|(1<<q);if(find(plus.begin(),plus.end(),a)!=plus.end())continue;
   for(int i=0;i<12;i++)for(int j=i+1;j<12;j++){
    int b=(1<<i)|(1<<j);if(find(minus.begin(),minus.end(),b)!=minus.end())continue;
    u32 needed=0,doubled=0;bool valid=true;
    for(int z=0;z<12;z++){
     int nd=bulk[z]-((a>>z)&1)-((b>>z)&1);
     int meet=bulk[12+z]-pop(a&plus[z])-pop(b&minus[z]);
     if(nd<0||meet<0){valid=false;break;}
     assert(nd<=2&&meet<=2);
     if(nd)needed|=1u<<z;
     if(nd==2)doubled|=1u<<z;
     if(meet)needed|=1u<<(12+z);
     if(meet==2)doubled|=1u<<(12+z);
    }
    if(!valid)continue;
    u64 feasible=available;
    for(u32 k=(~needed)&0xffffff;k;k&=k-1)feasible&=~bytag[bit(k)];
    cover(needed,doubled,feasible,8-pop(forced),Option{a,b,forced},out);
   }
  }
  return out;
 }
};

bool compatible(int x,int y,int overlap,const Option& a,const Option& b){
 bool edge=(a.far>>y)&1;
 if(edge!=bool((b.far>>x)&1)||a.plus==b.plus||a.minus==b.minus)return false;
 return overlap+int(edge)+pop(a.far&b.far)+pop(a.plus&b.plus)+pop(a.minus&b.minus)==2;
}
int main(){
 string s;unsigned long long n=0,surv=0,dead=0,arc=0;
 while(getline(cin,s)){
  istringstream in(s);string word;int id;
  in>>word;if(word!="candidate")continue;
  in>>id>>word;assert(word=="D");vector<pair<int,int>> seed;
  for(int k=0;k<8;k++){int a,b;char ch;in>>a>>ch>>b;seed.emplace_back(a,b);}
  Partial h(0,0,seed);in>>word;assert(word=="AB");
  for(int t=0;t<12;t++){char sep;in>>h.plus[t]>>sep>>h.minus[t];}
  array<int,4> diffs{2,3,4,5};
  stable_sort(diffs.begin(),diffs.end(),[&](int i,int j){return h.forced_count(i)>h.forced_count(j);});
  vector<int> ids;vector<vector<Option>> ds;bool reject=false;
  for(int d:diffs)for(int at=0;at<12&&!reject;at++){
   int x=h.lut[shift(1|1<<d,at)];auto fresh=h.domains(d,at);
   assert(!fresh.empty());
   for(int i=0;i<(int)ids.size();i++){
    int y=ids[i],ov=pop(h.label[x]&h.label[y]);bool yes=false;
    for(auto& a:fresh){for(auto& b:ds[i])if(compatible(x,y,ov,a,b)){yes=true;break;}if(yes)break;}
    if(!yes){cout<<"pair "<<id<<' '<<h.label[x]<<' '<<h.label[y]<<' '<<fresh.size()<<' '<<ds[i].size()<<"\n";reject=true;dead++;break;}
   }
   ids.push_back(x);ds.push_back(std::move(fresh));
  }
  if(!reject){
   bool changed=true;
   while(changed&&!reject){
    changed=false;
    for(int i=0;i<(int)ids.size()&&!reject;i++)for(int j=0;j<(int)ids.size()&&!reject;j++)if(i!=j){
     int x=ids[i],y=ids[j],ov=pop(h.label[x]&h.label[y]);
     auto& dst=ds[i];size_t old=dst.size();
     dst.erase(remove_if(dst.begin(),dst.end(),[&](const Option&a){
       return none_of(ds[j].begin(),ds[j].end(),[&](const Option&b){return compatible(x,y,ov,a,b);});
     }),dst.end());
     if(dst.size()<old)changed=true;
     if(dst.empty()){cout<<"arc "<<id<<" "<<h.label[x]<<" "<<h.label[y]<<"\n";arc++;reject=true;}
    }
   }
  }
  if(!reject){++surv;cout<<"survivor "<<s<<"\n";}
  ++n;
 }
 cerr<<"profiles "<<n<<" pair obstruction "<<dead<<" further arc obstruction "<<arc<<" surviving "<<surv<<"\n";
}
