#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <vector>
using U=uint64_t;
struct Entry{unsigned n,m,b;};
int main(int argc,char**argv){
 if(argc!=3)return 2;
 const unsigned top=std::stoul(argv[2]);
 std::ifstream input(argv[1]);
 std::vector<Entry> rows;
 std::string line;
 U maxArgument=0;unsigned worst=0,wn=0,minB=1,minN=1;
 while(std::getline(input,line)){
   Entry e;char c,d;std::istringstream ss(line);
   if(!(ss>>e.n>>c>>e.m>>d>>e.b)||c!=','||d!=','|| e.n!=321+rows.size() || e.n>top ||e.m<320||e.m>=e.n||e.b>e.m)return 3;
   rows.push_back(e);
   if(e.n<400)continue;
   if(2*e.b<e.n)return 4;
   maxArgument=std::max(maxArgument,U(2)*e.n*(e.n-e.b));
   if(e.n-e.b>worst){worst=e.n-e.b;wn=e.n;}
   if(U(e.b)*minN<U(minB)*e.n){minB=e.b;minN=e.n;}
 }
 if(rows.size()!=top-320)return 5;
 // Tabulate totients by the prime product, growing the table to observed needs.
 std::vector<unsigned> phi;
 auto extend=[&](size_t x){
    size_t lim=std::min<U>(maxArgument,std::max<U>(2*x,1u<<16));
    phi.resize(lim+1);for(size_t i=0;i<=lim;i++)phi[i]=i;
    for(size_t p=2;p<=lim;p++)if(phi[p]==p)for(size_t i=p;i<=lim;i+=p)phi[i]-=phi[i]/p;
 };
 auto tail=[&](unsigned n,unsigned b){unsigned s=0;
   for(unsigned k=n;k>b;--k){size_t x=2ULL*k-1+s;if(x>=phi.size())extend(x);s=phi.at(x);}
   return s;};
 for(auto e:rows)if(e.n>=400 && tail(e.n,e.b)!=tail(e.m,e.b))return 6;
 std::cout<<"verified "<<top-399<<" inner-half collisions, maximum delay "<<worst<<" at "<<wn<<", smallest cut ratio "<<minB<<"/"<<minN<<", sieve entries "<<phi.size()<<"\n";
}
