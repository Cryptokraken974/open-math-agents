#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
// Exact set propagation: keep a seed only while every input stays above 3*b*b.
int main(int argc,char**argv){
    if(argc!=3)return 1;
    bool dyadic=std::string(argv[2])=="dyadic";
    if(!dyadic && std::string(argv[2])!="fifth")return 1;
    int b=std::atoi(argv[1]);
    if(b<400 || b>1600)return 2;
    int c=dyadic?2*b:b+b/5; int  ceiling=5*c*c-b*b, threshold=(dyadic?1:3)*b*b;
    std::vector<int> phi(ceiling+1);
    std::iota(phi.begin(),phi.end(),0);
    for(int p=2;p<=ceiling;p++)if(phi[p]==p)
        for(int j=p;j<=ceiling;j+=p)phi[j]-=phi[j]/p;
    std::vector<int> curr,next;
    for(int s=0;s<=4*c*c;s+=2)curr.push_back(s);
    int longest=0;
    for(int k=c;k>b;--k){
        next.clear();
        for(int s:curr){
            int x=2*k-1+s;
            if(x>threshold)next.push_back(phi.at(x));
        }
        if(next.empty())break;
        ++longest;
        std::sort(next.begin(),next.end());
        next.erase(std::unique(next.begin(),next.end()),next.end());
        curr.swap(next);
    }
    std::cout<<b<<" "<<c<<" "<<2*c*c+1<<" "<<longest<<" "<<c-b<<"\n";
}
