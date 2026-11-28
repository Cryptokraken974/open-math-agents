// List all normalized five-dimensional candidates as systematic generator columns.
#include <array>
#include <cstdio>
#include <vector>
int bitweight(int x){return __builtin_popcount(static_cast<unsigned>(x));}
std::array<int,12> col;
std::array<int,16> odd;
long long examined=0,kept=0;
void test(){
 ++examined;
 int previous[32],nb=0;
 for(int i=1;i<32;++i){
  int word=0;
  for(int j=0;j<12;++j)if(bitweight(i&col[j])%2)word|=1<<j;
  if(bitweight(word)<4)return;
  if(bitweight(word)==4){
   for(int k=0;k<nb;++k)if(word&previous[k])return;
   previous[nb++]=word;
  }
 }
 ++kept;
 for(int i=0;i<12;++i)std::printf("%d%c",col[i],i==11?'\n':' ');
}
void search(int i,int first){
 if(i==12){test();return;}
 for(int t=first;t<16;++t){col[i]=odd[t];search(i+1,t);}
}
int main(){
 int n=0;
 for(int i=0;i<32;++i)if(bitweight(i)%2)odd[n++]=i;
 for(int i=0;i<5;++i)col[i]=1<<i;
 search(5,0);
 std::fprintf(stderr,"systematic multisets %lld, passing min-distance and disjoint-support tests %lld\n",examined,kept);
}
