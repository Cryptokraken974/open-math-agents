#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using Bits=uint64_t;
using Adj=array<Bits,60>;
using Perm=array<int,60>;
Bits bit(int i) { return Bits(1)<<i; }
int count(Bits x){return __builtin_popcountll(x);}
struct Counts{long long actions=0,candidates=0,passing2=0,passing3=0,passing4=0;};
Counts total;
vector<Adj> orbital_graphs(const vector<Perm>& gens){
    bool used[60][60]={}; vector<Adj> res;
    for(int i=0;i<60;i++)for(int j=i+1;j<60;j++)if(!used[i][j]){
        Adj rows{};vector<pair<int,int>> q{{i,j}};used[i][j]=1;
        for(size_t k=0;k<q.size();k++){
            auto [a,b]=q[k];rows[a]|=bit(b);rows[b]|=bit(a);
            for(auto &p:gens){
                int u=p[a],v=p[b];if(u>v)swap(u,v);
                if(!used[u][v]){used[u][v]=1;q.push_back({u,v});}
            }
        }
        for(auto r:rows)assert(count(r)==count(rows[0]));
        if(i/3!=j/3 && count(rows[0])<=6)res.push_back(rows);
    }
    return res;
}
bool local_ok(const Adj& a){
    for(int j=1;j<60;j++){
        int s=count(a[0]&a[j]);
        if(s>2||((a[0]&bit(j))&&s>(j/3==0?1:0)))return false;
    }
    return true;
}
int rank2(Adj a,int eig){
    if(eig&1)for(int i=0;i<60;i++)a[i]^=bit(i);
    int r=0;
    for(int j=0;j<60;j++){
        int k=r;while(k<60 && !(a[k]&bit(j)))k++;
        if(k==60)continue;swap(a[k],a[r]);
        for(int i=r+1;i<60;i++)if(a[i]&bit(j))a[i]^=a[r];r++;
    }
    return r;
}
int rankmod(const Adj& a,int eig){
    constexpr int p=101;
    static int inv[p];if(!inv[1]){inv[1]=1;for(int j=2;j<p;j++)inv[j]=(p-(p/j)*inv[p%j]%p)%p;}
    int m[60][60];for(int i=0;i<60;i++)for(int j=0;j<60;j++)m[i][j]=i==j?(p-eig)%p:!!(a[i]&bit(j));
    int r=0;
    for(int j=0;j<60;j++){
        int k=r;while(k<60 && !m[k][j])k++;
        if(k==60)continue; for(int t=j;t<60;t++)swap(m[r][t],m[k][t]);
        for(int i=r+1;i<60;i++)if(m[i][j]){
            int c=m[i][j]*inv[m[r][j]]%p;
            for(int t=j;t<60;t++)m[i][t]=(m[i][t]-c*m[r][t]+p*p)%p;
        }
        r++;
    }
    return r;
}
void search(int group,int action,const vector<Adj>& orbs,int start,const Adj& a,int degree){
    if(degree==8){
        total.candidates++;
        if(rank2(a,3)>42)return;
        total.passing2++;
        if(rankmod(a,3)>42)return;
        total.passing3++;
        if(rankmod(a,-4)>52)return;
        total.passing4++;
        cout<<"survivor "<<group<<" "<<action;
        for(auto row:a)cout<<" "<<row;cout<<"\n";return;
    }
    for(unsigned i=start;i<orbs.size();i++){
        int d=count(orbs[i][0]);if(d+degree>8)continue;
        Adj next;for(int j=0;j<60;j++)next[j]=a[j]|orbs[i][j];
        if(local_ok(next))search(group,action,orbs,i+1,next,degree+d);
    }
}
int main(int argc,char**argv){
    ifstream f(argv[1]);int group,action,ng;int maxgroup=0;bool newgroup[1118]={};
    Adj tri{};for(int i=0;i<60;i++)tri[i]=(Bits(7)<<(i/3*3))^bit(i);
    while(f>>group>>action>>ng){
        vector<Perm> gens(ng);for(auto &p:gens)for(int &x:p){if(!(f>>x))return 2;}
        total.actions++;newgroup[group]=1;maxgroup=max(maxgroup,group);
        search(group,action,orbital_graphs(gens),0,tri,2);
    }
    cerr<<count_if(begin(newgroup),end(newgroup),[](bool x){return x;})<<" groups, max id "<<maxgroup<<"; "
        <<total.actions<<" actions; "<<total.candidates<<" locally feasible; "<<total.passing2
        <<" mod2@3; "<<total.passing3<<" mod101@3; "<<total.passing4<<" mod101@-4\n";
}
