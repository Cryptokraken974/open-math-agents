#include <array>
#include <cassert>
#include <bitset>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <iostream>
#include <string>
#include <cstdint>
using namespace std;
using E=array<int,2>;using T=array<int,3>;using Bits=array<uint64_t,6>;
int trit[14][14][14], xy[14][14],id[91][91][91];
vector<E> ed;vector<T> ts;vector<Bits> bs;
int shared(T a,T b){int c=0;for(int e:a)for(int f:b)c+=e==f;return c;}
int get(int a,int b,int c){if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);return id[a][b][c];}
string signature(T a,T b){
 // A union of two colored matchings is a disjoint union of color-alternating paths, cycles and doubled edges.
 int n[14][2];for(int v=0;v<14;v++)n[v][0]=n[v][1]=-1;
 for(int i=0;i<2;i++)for(int e:(i?b:a)){auto [x,y]=ed[e];n[x][i]=y;n[y][i]=x;}
 set<int> seen;vector<string> comps;
 for(int v=0;v<14;v++)if(!seen.count(v)){
 vector<int> c,stack={v};
 while(!stack.empty()){int w=stack.back();stack.pop_back();if(seen.count(w))continue;seen.insert(w);c.push_back(w);for(int x:n[w])if(x>=0)stack.push_back(x);}
 if(c.size()==1)continue;
 vector<int> ends;for(int w:c)if(n[w][0]<0||n[w][1]<0)ends.push_back(w);
 string sig=to_string(c.size())+"-";
 if(ends.empty())sig+="C";else {sig+=(char)('0'+(int)(n[ends[0]][0]>=0)+(int)(n[ends[1]][0]>=0));}
 comps.push_back(sig);
 }
 sort(comps.begin(),comps.end());string result;for(auto&v:comps)result+=v+":";return result;
}
int main(){
 for (auto& slab : id) for (auto& row : slab) fill(begin(row), end(row), -1);
 for(int i=0,z=0;i<14;i++)for(int j=i+1;j<14;j++){
 xy[i][j]=ed.size();ed.push_back({i,j});for(int k=j+1;k<14;k++)trit[i][j][k]=z++;}
 for(int i=0;i<91;i++)for(int j=i+1;j<91;j++)for(int k=j+1;k<91;k++){
 T t={i,j,k};int mask=0;for(int e:t){mask|=1<<ed[e][0];mask|=1<<ed[e][1];}if(bitset<14>(mask).count()!=6)continue;
 id[i][j][k]=ts.size();ts.push_back(t);Bits s{};
 for(int e=0;e<3;e++)for(int f=e+1;f<3;f++){vector<int>d={ed[t[e]][0],ed[t[e]][1],ed[t[f]][0],ed[t[f]][1]};sort(d.begin(),d.end());
 for(int u=0;u<4;u++){T x;int z=0;for(int r=0;r<4;r++)if(r!=u)x[z++]=d[r];int h=trit[x[0]][x[1]][x[2]];s[h/64]^=1ull<<(h%64);}}
 bs.push_back(s);}
 int ai=get(xy[0][1],xy[2][3],xy[4][5]);auto A=ts[ai];map<string,int> reps;
 for(int i=0;i<(int)ts.size();i++)if(shared(A,ts[i])<=1)reps.emplace(signature(A,ts[i]),i);
 long long total=0,alt=0,eq=0;
 set<array<T,2>> tiedPatterns;
 auto typed=[&](int i,int j,int k){ return get(xy[i/10][i%10],xy[j/10][j%10],xy[k/10][k%10]); };
 auto pattern=[](T a,T b){sort(a.begin(),a.end());sort(b.begin(),b.end());return array<T,2>{a,b};};
 set<array<T,2>> expected={
   pattern({typed(1,23,45),typed(1,24,36),typed(1,35,46)}, {typed(1,23,46),typed(1,36,45),typed(1,24,35)}),
   pattern({typed(1,23,45),typed(2,14,35),typed(5,13,24)}, {typed(1,24,35),typed(5,14,23),typed(2,13,45)})};
 for(auto const&[s,bi]:reps){auto B=ts[bi];for(int ci=0;ci<(int)ts.size();ci++){
 auto C=ts[ci];if(shared(A,C)>1||shared(B,C)>1)continue;total++;array<int,9> row;
 for(int i=0;i<3;i++){row[i]=A[i];row[i+3]=B[i];row[i+6]=C[i];}T orig={ai,bi,ci};sort(orig.begin(),orig.end());Bits target;
 for(int h=0;h<6;h++)target[h]=bs[ai][h]^bs[bi][h]^bs[ci][h];
 for(int i=1;i<9;i++)for(int j=i+1;j<9;j++){
 int p=get(row[0],row[i],row[j]);if(p<0||p==ai||p==bi||p==ci)continue;
 int rest[6],s=0;for(int k=1;k<9;k++)if(k!=i&&k!=j)rest[s++]=row[k];
 for(int b=1;b<6;b++)for(int c=b+1;c<6;c++){
 int q=get(rest[0],rest[b],rest[c]);if(q<0||q==p||q==ai||q==bi||q==ci)continue;
 int left[3],k=0;for(int v=1;v<6;v++)if(v!=b&&v!=c)left[k++]=rest[v];int r=get(left[0],left[1],left[2]);
 if(r<0||r==p||r==q||r==ai||r==bi||r==ci)continue;
 if(shared(ts[p],ts[q])>1||shared(ts[q],ts[r])>1||shared(ts[p],ts[r])>1)continue;
 alt++;bool same=true;for(int h=0;h<6&&same;h++)same=(bs[p][h]^bs[q][h]^bs[r][h])==target[h];if(!same)continue;eq++;
 tiedPatterns.insert(pattern({ai,bi,ci},{p,q,r}));
 }}}}
 assert(reps.size()==24 && total==1074710 && alt==17810382 && eq==7 && tiedPatterns==expected);
 cout<<"pair orbits="<<reps.size()<<" configs="<<total<<" candidate reassignments="<<alt<<" equal syndromes="<<eq<<"\n";
}
