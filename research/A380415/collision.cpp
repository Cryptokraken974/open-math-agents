#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using U=uint64_t;
U phi(U x){
  U t=x, result=x;
  for(U p=2;p<=t/p;p+=(p==2?1:2)){
    if(t%p)continue;
    result-=result/p;
    do{t/=p;}while(t%p==0);
  }
  if(t>1)result-=result/t;
  return result;
}
int main(int argc,char**argv){
 const unsigned top=argc>1?std::stoul(argv[1]):100000;
 if(top<320 || top>1000000)return 2;
 std::map<U,unsigned> cur,nxt;
 std::vector<unsigned> depth(top+1),parent(top+1);
 cur[0]=top;
 size_t peak=1;
 for(unsigned k=top;k>0;--k){
    nxt.clear();
    for(auto [v,n]:cur){
      U w=phi(2ULL*k-1+v);
      auto [it,inserted]=nxt.emplace(w,n);
      if(!inserted){
        auto winner=std::min(it->second,n),loser=std::max(it->second,n);
        depth[loser]=k-1;parent[loser]=winner;it->second=winner;
      }
    }
    if(k>320)nxt.emplace(0,k-1);
    cur.swap(nxt);peak=std::max(peak,cur.size());
 }
 unsigned worst=0,arg=0,far=0,minfrac=320;U maxgap=0;
 std::map<unsigned,unsigned> hist;
 for(unsigned n=321;n<=top;++n){
   if(!parent[n]){std::cerr<<"unmerged "<<n<<"\n";continue;}
   unsigned d=n-depth[n];
   if(d>worst){worst=d;arg=n;}
   if(2*depth[n]<n)++far;
   if(n==321||U(depth[n])*minfrac<U(depth[minfrac])*n)minfrac=n;
   maxgap=std::max(maxgap,U(n-parent[n]));
   ++hist[(d-1)/25];
   std::cout<<n<<","<<parent[n]<<","<<depth[n]<<"\n";
 }
 std::cerr<<"final states "<<cur.size()<<" base "<<cur.begin()->second<<" output "<<cur.begin()->first<<" peak "<<peak<<" max delay "<<worst<<" at "<<arg<<" parent "<<parent[arg]<<" cut "<<depth[arg]<<" min fraction "<<depth[minfrac]<<"/"<<minfrac<<" below half "<<far<<" max gap "<<maxgap<<"\n";
 for(auto [h,v]:hist)std::cerr<<25*h+1<<".."<<25*h+25<<" "<<v<<"\n";
}
