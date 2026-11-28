#include <iostream>
#include <map>
#include <vector>
#include <array>
#include <algorithm>
#include <cassert>
using namespace std;
using P=vector<int>;
P mul(const P&a,const P&b){P c(a.size()+b.size()-1);for(int i=0;i<a.size();i++)for(int j=0;j<b.size();j++)c[i+j]=(c[i+j]+a[i]*b[j])%120;return c;}
using M=array<array<long long,12>,12>;
using C=array<int,13>;
C characteristic(const int *a,const int*b,const int*c){
    M h{};for(int i=0;i<12;i++)h[i][i]=1; C f{};f[12]=1;
    for(int j=1;j<=12;j++){M n{};long long tr=0;
      for(int x=0;x<12;x++){for(int y=0;y<12;y++)n[x][y]=h[a[x]][y]+h[b[x]][y]+h[c[x]][y];tr+=n[x][x];}
      assert(tr%j==0);f[12-j]=-tr/j;for(int x=0;x<12;x++)n[x][x]+=f[12-j];h=n;}
    return f;
}
P fixedpart(){
 P p{1};for(auto [root,e]:vector<pair<int,int>>{{8,1},{3,18},{-4,7},{-1,4},{1,6}})
 for(int i=0;i<e;i++)p=mul(p,P{-root,1});return p;
}
pair<int,int> passes(const C& cc){
    P comp{1};for(int i=11;i>=0;i--){comp=mul(comp,P{-1,3,1});comp[0]=(comp[0]+cc[i])%120;}
    P p=mul(fixedpart(),comp);assert(p.size()==61);int ok=1,parity=1;
    for(int j=1;j<=60;j++){
       if((j*p[j])%60!=0)ok=0;
       if(j%2 && (j*p[j])%120!=0)parity=0;
    }
    return {ok,ok&&parity};
}
map<C,int> all;
int ord[12],cyc[12],m3[12];int countmatch;
void third(int mask){if(!mask){all[characteristic(ord,cyc,m3)]++;countmatch++;return;}
    int i=__builtin_ctz(mask);mask^=1<<i;
    for(int j=i+1;j<12;j++)if((mask>>j)&1){
        m3[i]=j;m3[j]=i;third(mask^(1<<j));
    }}
void group_parts(int rem,int maxpart,vector<int>& parts){
 if(!rem){int off=0;for(int len:parts){for(int i=0;i<len;i++){
    int u=off+2*i+1,v=off+2*((i+1)%len);cyc[u]=v;cyc[v]=u;}off+=2*len;}
    third(4095);return;}
 for(int i=1;i<=min(rem,maxpart);i++){parts.push_back(i);group_parts(rem-i,i,parts);parts.pop_back();}
}
int main(){for(int j=0;j<12;j++)ord[j]=j^1;vector<int> parts;group_parts(6,6,parts);
 cerr<<"tuples "<<countmatch<<" different spectra "<<all.size()<<"\n";
 int n1=0,n2=0;for(auto& it:all){auto [x,y]=passes(it.first);n1+=x;n2+=y;
 if(y){cout<<it.second;for(int c:it.first)cout<<" "<<c;cout<<"\n";}}
 cerr<<"derivative "<<n1<<" plus parity "<<n2<<"\n";
}
