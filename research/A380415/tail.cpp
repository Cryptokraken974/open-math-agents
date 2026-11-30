#include <algorithm>
#include <iostream>
#include <vector>
#include <stdexcept>
int main(){
 const int last=100000, cap=10000000;
 std::vector<int> phi(cap+1); for(int i=0;i<=cap;i++)phi[i]=i;
 for(int p=2;p<=cap;p++)if(phi[p]==p)for(int j=p;j<=cap;j+=p)phi[j]-=phi[j]/p;
 std::vector<int> states={0};
 for(int i=last;i>400;i--){
   for(int &v:states){int t=2*i-1+v;if(t>cap)throw std::out_of_range("totient table"); v=phi[t];}
   states.push_back(0);std::sort(states.begin(),states.end());
   states.erase(std::unique(states.begin(),states.end()),states.end());
 }
 std::cout<<"Tail seeds at depth 400 from horizons 400.."<<last<<": "<<states.size()<<", maximum "<<states.back()<<"\n";
 for(int s:states)std::cout<<s<<" ";std::cout<<"\n";
}
