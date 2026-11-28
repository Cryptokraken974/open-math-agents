#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <tuple>
#include <vector>
using namespace std;

using Perm = array<int,12>;
using Coord = array<int,12>;
using Pair = pair<int,int>;
using Counts = array<uint64_t,3>;

struct Class { int mult=0; Perm perm{}; };

int main() {
    vector<Pair> edges;
    map<Pair,int> ix;
    for(int i=0;i<12;i++) for(int j=i+1;j<12;j++)
        if((i^1)!=j && !(i==0&&j==2)) {
            ix[{i,j}]=edges.size(); edges.emplace_back(i,j);
        }
    map<vector<int>,Class> classes;
    array<int,4> p{{0,1,2,3}};
    do {
        for(int mask=0;mask<16;mask++) for(int sw=0;sw<2;sw++) {
            Perm g{};
            for(int i=0;i<4;i++) g[i]=i^(sw?2:0);
            for(int i=0;i<4;i++) for(int bit=0;bit<2;bit++)
                g[4+2*i+bit]=4+2*p[i]+(bit^((mask>>i)&1));
            vector<int> key;
            bool seen[4]{};
            for(int i=0;i<4;i++) if(!seen[i]) {
                int parity=0,n=0;
                for(int a=i;!seen[a];a=p[a]) {
                    seen[a]=true; parity^=(mask>>a)&1; n++;
                }
                key.push_back(parity?-n:n);
            }
            sort(key.begin(),key.end()); key.push_back(10+sw);
            auto &c=classes[key]; c.mult++; c.perm=g;
        }
    } while(next_permutation(p.begin(),p.end()));
    Coord strides{}, caps{};
    int N=1;
    for(int j=0;j<12;j++) { strides[j]=N; caps[j]=j<4?1:2; N*=1+caps[j]; }
    vector<Coord> coords(N);
    vector<vector<int>> sums(21);
    for(int s=0;s<N;s++) {
        int sum=0;
        for(int j=0;j<12;j++) sum+=(coords[s][j]=(s/strides[j])%(caps[j]+1));
        sums[sum].push_back(s);
    }
    Counts result{}; int group=0;
    cout<<"# signed cycles (negative = odd flip parity), 10/11 = preserve/exchange active pairs; multiplicity; fixed by # residual twos\n";
    for(auto &[key,cls]:classes) {
        const auto &g=cls.perm;
        vector<uint64_t> dp(N,0); dp[0]=1;
        vector<bool> seen(edges.size(),false);
        for(unsigned i=0;i<edges.size();i++) if(!seen[i]) {
            Coord inc{}; int edges_used=0;
            for(int a=i;!seen[a];) {
                seen[a]=true;
                auto [x,y]=edges[a]; inc[x]++; inc[y]++; edges_used++;
                a=ix.at(minmax(g[x],g[y]));
            }
            if(edges_used>8) continue;
            int offset=0; bool possible=true; vector<int> active;
            for(int j=0;j<12;j++) if(inc[j]) {
                if(inc[j]>caps[j]) possible=false;
                offset+=strides[j]*inc[j]; active.push_back(j);
            }
            if(!possible) continue;
            for(int z=16-2*edges_used;z>=0;z-=2) for(int s:sums[z]) if(dp[s]) {
                bool ok=true;
                for(int j:active) if(coords[s][j]+inc[j]>caps[j]) {ok=false;break;}
                if(ok) dp[s+offset]+=dp[s];
            }
        }
        Counts fixed{};
        for(int s:sums[16]) {
            int twos=0; for(int j=4;j<12;j++) twos+=coords[s][j]==0;
            if(twos<=2) fixed[twos]+=dp[s];
        }
        for(int c:key) cout<<c<<' ';
        cout<<"; "<<cls.mult<<"; "<<fixed[0]<<' '<<fixed[1]<<' '<<fixed[2]<<'\n';
        for(int t=0;t<3;t++) result[t]+=cls.mult*fixed[t];
        group+=cls.mult;
    }
    if(group!=768) return 1;
    cout<<"orbits ";
    for(auto x:result) { if(x%group) return 2; cout<<x/group<<' '; }
    cout<<"total "<<accumulate(result.begin(),result.end(),uint64_t(0))/group<<'\n';
}
