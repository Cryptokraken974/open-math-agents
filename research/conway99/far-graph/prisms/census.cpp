#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <iostream>
#include <fstream>
#include <map>
#include <numeric>
#include <queue>
#include <string>
#include <vector>
using namespace std;

using Perm=array<int,6>;
int main(int argc,char** argv) {
 if(argc<3) return 2;
 int k=stoi(argv[1]);assert(k==4||k==6);
 ofstream file(argv[2]);
 vector<Perm> ps,ms;map<Perm,int> pi,mi;
 Perm v{};iota(v.begin(),v.begin()+k,0);
 do {
    pi[v]=ps.size();ps.push_back(v);bool match=true;
    for(int i=0;i<k;i++) if(v[i]==i||v[v[i]]!=i)match=false;
    if(match){mi[v]=ms.size();ms.push_back(v);}
 }while(next_permutation(v.begin(),v.begin()+k));
 auto inv=[&](Perm a){Perm b{};for(int i=0;i<k;i++)b[a[i]]=i;return b;};
 auto conj=[&](Perm p,Perm a){Perm b{};for(int i=0;i<k;i++)b[p[i]]=p[a[i]];return b;};
 int M=ms.size(),P=ps.size();
 vector<vector<int>> cm(P,vector<int>(M));vector<int> ip(P);
 for(int j=0;j<P;j++){ ip[j]=pi.at(inv(ps[j]));for(int i=0;i<M;i++)cm[j][i]=mi.at(conj(ps[j],ms[i]));}
 auto code=[&](int a,int b,int c,int q){return ((a*M+b)*M+c)*P+q;};
 vector<unsigned char> done(M*M*M*P);map<string,int>counts;
 vector<int> gen;Perm s=ps[0];swap(s[0],s[1]);gen.push_back(pi.at(s));
 s=ps[0];rotate(s.begin(),s.begin()+1,s.begin()+k);gen.push_back(pi.at(s));
 vector<vector<int>> cp(2,vector<int>(P));
 for(int t=0;t<2;t++)for(int q=0;q<P;q++)cp[t][q]=pi.at(conj(ps[gen[t]],ps[q]));
 for(int start=0;start<(int)done.size();start++) {
   if(done[start])continue;
   vector<int> orbit{start};done[start]=1;
   auto add=[&](int i){if(!done[i]){done[i]=1;orbit.push_back(i);}};
   for(size_t j=0;j<orbit.size();j++){
    int n=orbit[j],q=n%P;n/=P;int c=n%M;n/=M;int b=n%M,a=n/M;
    for(int t=0;t<2;t++)add(code(cm[gen[t]][a],cm[gen[t]][b],cm[gen[t]][c],cp[t][q]));
    add(code(b,a,c,ip[q]));add(code(cm[q][a],c,b,ip[q]));
   }
   int n=start,q=n%P;n/=P;int c=n%M;n/=M;int b=n%M,a=n/M;
   int z=3*k;
   vector<unsigned> adj(z);
   for(int i=0;i<k;i++){
     adj[i]=(1u<<ms[a][i])|(1u<<(k+ps[q][i]))|(1u<<(2*k+i));
     adj[k+i]=(1u<<(k+ms[b][i]))|(1u<<ps[ip[q]][i])|(1u<<(2*k+i));
     adj[2*k+i]=(1u<<(2*k+ms[c][i]))|(1u<<i)|(1u<<(k+i));
   }
   unsigned comp=1;
   for(int round=0;round<z;round++)for(int i=0;i<z;i++)if(comp>>i&1)comp|=adj[i];
   if(__builtin_popcount(comp)!=z) {counts["disconnected"]++;continue;}
   bool cap=true;vector<vector<int>> f(z,vector<int>(z));
   for(int i=0;i<z;i++)for(int j=0;j<i;j++){
    int x=2-(i/k==j/k)-((adj[i]>>j)&1)-__builtin_popcount(adj[i]&adj[j]);
    cap&=x>=0;f[i][j]=f[j][i]=x;
   }
   if(!cap){counts["cap"]++;continue;}
   // For k=6 the simple support graph on the component must admit a triangle
   // decomposition with prescribed pair multiplicities. Exclude pairs lacking
   // enough admissible distinct third points, including the mixed constraint.
   if(k==6){
    vector<vector<int>> avail(z,vector<int>(z));
    for(int i=0;i<z;i++)for(int j=0;j<i;j++)for(int l=0;l<j;l++){
     if(i/k==l/k||!f[i][j]||!f[i][l]||!f[j][l])continue;
     unsigned T=(1u<<i)|(1u<<j)|(1u<<l);bool ok=true;
     for(int x=0;x<z;x++) if(__builtin_popcount(adj[x]&T)+int(T>>x&1)>2)ok=false;
     if(ok){avail[i][j]++;avail[i][l]++;avail[j][l]++;}
    }
    bool enough=true;for(int i=0;i<z;i++)for(int j=0;j<i;j++)if(avail[i][j]<f[i][j])enough=false;
    if(!enough){counts["triple"]++;continue;}
   }
   counts["survive"]++;
   for(const auto &p:{ms[a],ms[b],ms[c],ps[q]}){for(int i=0;i<k;i++)file<<p[i];file<<' ';}file<<'\n';
 }
 for(auto const& [s,n]:counts)cout<<s<<' '<<n<<'\n';
}
