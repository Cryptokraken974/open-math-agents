#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
// For every starting seed, track the smallest number of 3-divisible inputs
// on paths arriving at the same state. Discard paths once they reach five.
int main(int argc,char**argv){
 const int b=argc>1?std::atoi(argv[1]):400;
 const int c=b+b/6, cap=4*c*c, max=cap+c*c-b*b;
 std::vector<int> phi(max+1);std::iota(phi.begin(),phi.end(),0);
 for(int p=2;p<=max;p++)if(phi[p]==p)for(int j=p;j<=max;j+=p)phi[j]-=phi[j]/p;
 std::vector<uint8_t> old(max+1,255),next(max+1,255);
 std::vector<int> active(cap+1),after;std::iota(active.begin(),active.end(),0);
 std::fill(old.begin(),old.begin()+cap+1,0);
 for(int i=c;i>b;i--){
   for(int s:active){
     auto x=s+2*i-1;
     if(x>max)std::abort();
     int h=old[s]+(x%3==0); old[s]=255;
     if(h>=1)continue;
     int v=phi[x];
     if(next[v]==255)after.push_back(v);
     if(h<next[v])next[v]=h;
   }
   active.swap(after);after.clear();old.swap(next);
   if(active.empty()){
     std::printf("b=%d: all %d seeds hit a multiple of 3 within %d levels\n",b,cap+1,c-i+1);
     return 0;
   }
 }
 std::printf("insufficient hits: %zu states survive\n",active.size());return 1;
}
