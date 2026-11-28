// Independent replay. Build every adjacency list explicitly from permutation
// actions, use bit intersections for codegrees, and use a different prime.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Mask = uint64_t;
constexpr int order = 60;
struct Group {
    array<array<int, order>,order> product{};
    int inverse[order]{};
};
Group make_group(int n) {
    using Element=pair<vector<int>,int>;
    vector<int> p(n);
    for (int i=0; i<n; i++) p[i]=i;
    vector<Element> elems;
    const int mod=n==4 ? 5 : 1;
    do {
        int parity=0;
        for(int i=0;i<n;i++) for(int j=0;j<i;j++) parity += (p[i]<p[j]);
        if (parity%2==0) for(int t=0;t<mod;t++) elems.emplace_back(p,t);
    } while(next_permutation(p.begin(),p.end()));
    map<Element,int> labels;
    for (int i=0;i<order;i++) labels[elems[i]]=i;
    Group g;
    for (int i=0;i<order;i++) for(int j=0;j<order;j++) {
        auto v=elems[i].first;
        for(int d=0;d<n;d++) v[d]=elems[j].first[elems[i].first[d]];
        int dest=labels.at({v,(elems[i].second+elems[j].second)%mod});
        g.product[i][j]=dest;
        if(dest==0) g.inverse[i]=j;
    }
    return g;
}
int rank103(const array<Mask,60>& nb) {
    int a[60][60];
    for(int i=0;i<60;i++) for(int j=0;j<60;j++)
        a[i][j]=(i==j ? 100 : int((nb[i]>>j)&1));
    int p=0;
    for (int i=0;i<60;i++) {
        int q=p;
        while(q<60 && !a[q][i]) q++;
        if (q==60) continue;
        for(int j=i;j<60;j++) swap(a[p][j],a[q][j]);
        for(int k=p+1;k<60;k++) {
            int factor=a[k][i];
            if(!factor)continue;
            for(int j=i;j<60;j++)
                a[k][j]=(a[p][i]*a[k][j]-factor*a[p][j]+103*103)%103;
        }
        p++;
    }
    return p;
}
struct Audit {
    Group g;
    int h,h2;
    vector<pair<int,int>> choices;
    array<long,5> counters{};
    explicit Audit(Group table):g(table) {
        for(h=1;g.product[g.product[h][h]][h]!=0;h++) {}
        h2=g.inverse[h];
        for(int i=1;i<60;i++) if(i!=h && i!=h2 && i<=g.inverse[i])
            choices.emplace_back(i,g.inverse[i]);
    }
    void run(int start,vector<int>& selected) {
        if(selected.size()==8) {check(selected);return;}
        if(start>=int(choices.size()))return;
        for(int i=start;i<int(choices.size());i++) {
            auto [a,b]=choices[i];
            if(a!=b && selected.size()==7)continue;
            selected.push_back(a);
            if(a!=b)selected.push_back(b);
            run(i+1,selected);
            if(a!=b)selected.pop_back();
            selected.pop_back();
        }
    }
    void check(const vector<int>& selected) {
        counters[0]++;
        array<Mask,60> nb{};
        for(int i=0;i<60;i++) for(int s:selected)nb[i] |= 1ULL<<g.product[i][s];
        for(int s:selected) if(__builtin_popcountll(nb[0]&nb[s])!=(s==h||s==h2))return;
        counters[1]++;
        for(int j=1;j<60;j++) if(__builtin_popcountll(nb[0]&nb[j])>2)return;
        counters[2]++;
        if(rank103(nb)>42)return;
        counters[3]++;
        // Build a separate clique graph. Eligible edges inside a ten-point
        // label must be five mutually disjoint edges of an induced matching.
        bool positive[60][60]{};
        for(int i=0;i<60;i++)for(int j=i+1;j<60;j++)
            positive[i][j]=positive[j][i]=__builtin_popcountll(nb[i]&nb[j])+int((nb[i]>>j)&1)<2;
        vector<pair<int,int>> edges;
        for(int i=0;i<60;i++)for(int j=0;j<i;j++)
            if(positive[i][j] && ((nb[i]>>j)&1)) edges.emplace_back(i,j);
        vector<vector<int>> adj(edges.size());
        for(int i=0;i<int(edges.size());i++)for(int j=i+1;j<int(edges.size());j++) {
            auto [a,b]=edges[i]; auto [c,d]=edges[j];
            bool ok=a!=c && a!=d && b!=c && b!=d;
            for(int x:{a,b})for(int y:{c,d})ok &= positive[x][y] && !((nb[x]>>y)&1);
            if(ok) adj[i].push_back(j);
        }
        vector<int> vertices(edges.size());
        for(int i=0;i<int(edges.size());i++)vertices[i]=i;
        array<long,6> levels{};
        auto cliques=[&](auto&& run,const vector<int>& avail,int k)->void {
            levels[k]++;
            if(k==5)return;
            for(int q:avail) {
                vector<int> left;
                set_intersection(avail.begin(),avail.end(),adj[q].begin(),adj[q].end(),back_inserter(left));
                run(run,left,k+1);
            }
        };
        cliques(cliques,vertices,0);
        for(auto x:levels)cout<<x<<" ";cout<<"\n";
        if(levels[5])counters[4]++;
    }
};
int main() {
    for(int n:{4,5}) {
        Audit audit(make_group(n));
        vector<int> selected{audit.h,audit.h2};
        audit.run(0,selected);
        cout<<"group "<<n<<" ";
        for(auto x:audit.counters)cout<<x<<" ";cout<<"\n";
    }
}
