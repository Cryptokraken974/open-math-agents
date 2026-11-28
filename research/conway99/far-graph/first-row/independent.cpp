#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <vector>
using namespace std;
struct Edge { int a,b; };
struct Census {
    ofstream representatives;
    vector<Edge> edges;
    array<array<int,12>,12> index{};
    vector<array<uint64_t,59>> images;
    uint64_t binom[60][9]{};
    vector<uint64_t> seen;
    array<int,12> d{};
    array<int,8> choice{};
    array<uint64_t,3> raw{},orbits{};
    Census(){
        for(int i=0;i<12;i++) for(int j=i+1;j<12;j++)
            if((i^1)!=j && !(i==0&&j==2)){
                index[i][j]=index[j][i]=edges.size(); edges.push_back({i,j});
            }
        for(int n=0;n<=59;n++) {
            binom[n][0]=1;
            if(n>0) for(int k=1;k<=8;k++)
                binom[n][k]=binom[n-1][k]+binom[n-1][k-1];
        }
        seen.resize((binom[59][8]+63)/64,0);
        array<int,4> p{0,1,2,3};
        do {
            for(int f=0;f<16;f++) for(int s:{0,2}) {
                int perm[12];
                for(int i=0;i<4;i++) perm[i]=i^s;
                for(int i=4;i<12;i++)
                    perm[i]=4+2*p[(i-4)/2]+((i%2)^((f>>((i-4)/2))&1));
                array<uint64_t,59> img;
                for(int e=0;e<59;e++) img[e]=uint64_t(1)<<index[perm[edges[e].a]][perm[edges[e].b]];
                images.push_back(img);
            }
        } while(next_permutation(p.begin(),p.end()));
    }
    void dfs(int next,int depth,uint64_t rank){
        if(depth==8) {
            int t=0; for(int i=4;i<12;i++) t+=d[i]==0;
            assert(t<=2); raw[t]++;
            if((seen[rank/64]>>(rank%64))&1) return;
            orbits[t]++;
            if(representatives.is_open()) {
                representatives<<t;
                for(int e:choice) representatives<<' '<<e;
                representatives<<'\n';
            }
            for(const auto &img:images) {
                uint64_t bits=0;
                for(int e:choice) bits|=img[e];
                uint64_t target=0; int k=1;
                while(bits) {
                    int e=__builtin_ctzll(bits); bits&=bits-1;
                    target+=binom[e][k++];
                }
                seen[target/64]|=uint64_t(1)<<(target%64);
            }
            return;
        }
        for(int e=next;e<=59-(8-depth);e++) {
            auto [a,b]=edges[e];
            if(d[a]==(a<4?1:2)||d[b]==(b<4?1:2)) continue;
            d[a]++;d[b]++;choice[depth]=e;
            dfs(e+1,depth+1,rank+binom[e][depth+1]);
            d[a]--;d[b]--;
        }
    }
};
int main(int argc,char** argv){
    Census c;
    if(argc==2) { c.representatives.open(argv[1]); if(!c.representatives) return 1; }
    c.dfs(0,0,0);
    cout<<"Directly enumerated rows:"; for(auto v:c.raw) cout<<' '<<v;
    cout<<"\nDirectly partitioned orbits:"; for(auto v:c.orbits) cout<<' '<<v;
    cout<<'\n';
}
