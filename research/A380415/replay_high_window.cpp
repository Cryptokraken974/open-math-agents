#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
// Independent per-seed trajectories with a least-prime-factor totient algorithm.
int main(int argc,char**argv){
    if(argc!=3)return 1;
    bool dyadic=std::string(argv[2])=="dyadic";
    if(!dyadic && std::string(argv[2])!="fifth")return 1;
    int b=std::atoi(argv[1]);
    if(b<400 || b>1600)return 2;
    int c=dyadic?2*b:b+b/5; int B=5*c*c-b*b;
    std::vector<int> lpf(B+1),primes;
    for(int i=2;i<=B;i++){
        if(lpf[i]==0){lpf[i]=i;primes.push_back(i);}
        for(int p:primes){if(p>lpf[i] || 1LL*p*i>B)break;lpf[i*p]=p;}
    }
    auto phi=[&](int x){
        int ans=x;
        while(x>1){int p=lpf.at(x);ans-=ans/p;do{x/=p;}while(x%p==0);}
        return ans;
    };
    int best=-1,first=-1;
    for(int seed=0;seed<=4*c*c;seed+=2){
        int s=seed,depth=0;
        for(int k=c;k>b;k--){
            int x=2*k-1+s;
            if(x<=(dyadic?1:3)*b*b)break;
            s=phi(x);depth++;
        }
        if(depth>best){best=depth;first=seed;}
    }
    std::cout<<b<<" "<<c<<" "<<2*c*c+1<<" "<<best<<" "<<c-b<<" "<<first<<"\n";
}
