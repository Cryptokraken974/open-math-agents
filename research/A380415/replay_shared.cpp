#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using Nat=std::uint32_t;
struct State {Nat cut,value;};
std::vector<Nat> table;
Nat tot(Nat x) {
    if(x>=table.size()) {
        Nat lim=std::max<Nat>(65536,2*x);
        table.resize(lim+1);
        for(Nat j=0;j<=lim;++j) table[j]=j;
        for(Nat p=2;p<=lim;++p) if(table[p]==p)
            for(Nat i=p;i<=lim;i+=p) table[i]-=table[i]/p;
    }
    return table[x];
}
void advance(State &s) {
    s.value=tot(2*s.cut-1+s.value);
    --s.cut;
}
State merge(State a,State b) {
    while(a.cut>b.cut) advance(a);
    while(b.cut>a.cut) advance(b);
    while(a.value!=b.value && a.cut) {advance(a);advance(b);}
    if(a.value!=b.value) throw std::runtime_error("different outputs");
    return a;
}
State block(Nat lo,Nat hi) {
    if(lo==hi) return {lo,0};
    Nat mid=lo+(hi-lo)/2;
    return merge(block(lo,mid),block(mid+1,hi));
}
int main(){
    std::cout<<"N cut value endpoints_cut endpoints_value\n";
    for(Nat n=400;n<=204800;n*=2){
        auto s=block(n,2*n);
        auto e=merge({n,0},{2*n,0});
        std::cout<<n<<' '<<s.cut<<' '<<s.value<<' '<<e.cut<<' '<<e.value<<std::endl;
    }
}
