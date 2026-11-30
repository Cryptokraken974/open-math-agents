#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

// Only 5 and 7 serve as witnesses. Stop after two fives,
// three sevens, or one five and two sevens (24/35 from one of each is too high).
// Factor counts are accumulated across inputs; repeated layers count separately.
int main(){
 for(int b=400, block=0; block<10; ++block){
  const int c=b+b/6,cap=4*c*c,limit=cap+c*c-b*b;
  std::vector<int> phi(limit+1);
  for(int j=0;j<=limit;++j)phi[j]=j;
  for(int p=2;p<=limit;++p)if(phi[p]==p)
   for(int j=p;j<=limit;j+=p)phi[j]-=phi[j]/p;
  const int low=5*b*b-c*c+1;
  int worst=0,miss=0; int witness=-1;
  for(int s=low;s<=cap;++s){
   int x=s, i=c; int f=0,g=0;
   for(;i>b;--i){
    int v=x+2*i-1;
    f+=(v%5==0); g+=(v%7==0);
    if(f>=2||g>=3||(f>=1&&g>=2))break;
    x=phi.at(v);
   }
   if(i==b)++miss;
   else if(c-i+1>worst){worst=c-i+1;witness=s;}
  }
  std::cout<<b<<" "<<c<<" "<<cap-low+1<<" "<<miss<<" "<<worst<<" "<<witness<<std::endl;
  b=c;
 }
}
