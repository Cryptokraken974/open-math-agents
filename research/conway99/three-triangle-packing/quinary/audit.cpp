#include <array>
#include <vector>
#include <unordered_set>
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <cstdint>
using namespace std;
using V=array<int,3>;
using Mask=uint32_t;
const Mask ALL=(Mask(1)<<31)-1;
int pc(Mask x){return __builtin_popcount(x);}
int first(Mask x){return __builtin_ctz(x);}
vector<V>P;vector<Mask> lineMask;int lookup[125],crossT[31][31],dotT[31][31],ch[31][31],lin[31][6];
int mod(int a){return (a%5+5)%5;}
int inv(int a){int f[]={0,1,3,2,4};return f[mod(a)];}
int dot(V a,V b){return mod(a[0]*b[0]+a[1]*b[1]+a[2]*b[2]);}
V cross(V a,V b){return {mod(a[1]*b[2]-a[2]*b[1]),mod(a[2]*b[0]-a[0]*b[2]),mod(a[0]*b[1]-a[1]*b[0])};}
int idx(V a){
 int pivot=0;while(pivot<3&&a[pivot]==0)pivot++;
 if(pivot==3)return -1;
 int t=inv(a[pivot]);for(int &v:a)v=mod(v*t);
 return lookup[25*a[0]+5*a[1]+a[2]];}
void init(){
 for(int i=0;i<125;i++){V v={i/25,(i/5)%5,i%5}; if((v[0]?v[0]:v[1]?v[1]:v[2])!=1)continue;lookup[i]=P.size();P.push_back(v);}
 for(int j=0;j<31;j++){
  Mask line=0;for(int i=0;i<31;i++){int d=dot(P[j],P[i]);dotT[j][i]=d;ch[j][i]=d==0?0:d==1||d==4?1:-1;if(!d)line|=Mask(1)<<i;crossT[j][i]=idx(cross(P[j],P[i]));}
  lineMask.push_back(line);int k=0;for(int i=0;i<31;i++)if(line>>i&1)lin[j][k++]=i;
 }}
using Perm=array<int,31>;
vector<Perm> group;int frame[4];
void groupgen(){
 frame[0]=idx({1,0,0});frame[1]=idx({0,1,0});frame[2]=idx({0,0,1});frame[3]=idx({1,1,1});
 for(int a=0;a<31;a++)for(int b=0;b<31;b++)if(a!=b)for(int c=0;c<31;c++){
  V v0=cross(P[b],P[c]),v1=cross(P[c],P[a]),v2=cross(P[a],P[b]);
  if(dot(v0,P[a])==0)continue;
  for(int d=0;d<31;d++){int u=dot(v0,P[d]),v=dot(v1,P[d]),w=dot(v2,P[d]);if(!u||!v||!w)continue;
   Perm pi;for(int p=0;p<31;p++)pi[p]=idx({mod(dot(v0,P[p])*inv(u)),mod(dot(v1,P[p])*inv(v)),mod(dot(v2,P[p])*inv(w))});group.push_back(pi);
  }
 }
}
Mask fm;vector<Mask> validH;unordered_set<Mask> seen;
int heavy;
bool mayH(Mask h){
 for(auto l:lineMask)if(pc(l&h)>3)return false;
 for(Mask t=h;t;t&=t-1){int p=first(t),slack=0;
  for(int j:lin[p])if(pc(lineMask[j]&h)%2)slack++;
  if(slack>3)return false;
 }
 return true;
}
Mask permute_mask(Mask h,const Perm&pi){Mask out=0;while(h){out|=Mask(1)<<pi[first(h)];h&=h-1;}return out;}
void genH(Mask h,Mask choices,int k){
 if(k){for(;pc(choices)>=k;choices&=choices-1)genH(h|(choices&-choices),choices&(choices-1),k-1);return;}
 if(!mayH(h))return;
 validH.push_back(h);

}
const int MAXN=22;
struct Half{int hash,signs;};
vector<int> pts,weights;
void halfs(int lo,int hi,vector<Half>&out,int direction){
 int total=1<<(hi-lo);
 for(int mask=0;mask<total;mask++){int vals[6]={};
  for(int i=lo;i<hi;i++){auto v=P[pts[i]];int w=weights[i]*direction*((mask>>(i-lo))%2?-1:1),k=0;for(int a=0;a<3;a++)for(int b=0;b<=a;b++)vals[k++]+=v[a]*v[b]*w;}
  int key=0;for(int x:vals)key=key*5+mod(x);out.push_back({key,mask});
 }sort(out.begin(),out.end(),[](Half a,Half b){return a.hash<b.hash;});
}
long long layouts,signings,passing;int best;
map<pair<int,int>,int> limits;
vector<array<int,3>> accepted;
void eval(Mask H,Mask L){
 layouts++;
 pts.clear();weights.clear();for(Mask x=H|L;x;x&=x-1){int j=first(x);pts.push_back(j);weights.push_back(H>>j&1?3:2);}
 int n=pts.size();
 vector<array<int,7>> word;for(int i=0;i<n;i++){array<int,7> col{};int k=0;for(int a=0;a<3;a++)for(int b=0;b<=a;b++)col[k++]=weights[i]*P[pts[i]][a]*P[pts[i]][b];word.push_back(col);}
 array<int,6> sum{}; for(auto &col:word)for(int k=0;k<6;k++)sum[k]+=col[k];
 // Gray traversal: full unquotiented projective coordinate sign enumeration, fixing the first sign.
 int mask=0;
 for(int trial=0;trial<(1<<(n-1));trial++){
  if(trial){int j=1+__builtin_ctz((unsigned)trial);mask^=1<<j;int dir=(mask>>j&1)?-2:2;for(int k=0;k<6;k++)sum[k]+=dir*word[j][k];}
  if(any_of(sum.begin(),sum.end(),[](int x){return x%5!=0;}))continue;
  signings++; int bad=0;
  for(int r=0;r<31;r++){
   int sq=0,ns=0;
   for(int j=0;j<n;j++){
    int value=dotT[r][pts[j]]*((mask>>j&1)?2:1)%5;
    if(value==1||value==4)sq+=2*weights[j];
    else if(value==2||value==3)ns+=2*weights[j];
   }
   if(!limits.count({sq+ns,abs(sq-ns)}))bad++;
  }
  best=min(best,bad); if(!bad)passing++;
 }
}
void solveL(Mask H,Mask L,Mask choices,int k){
 for(int j=0;j<31;j++){int h=pc(H&lineMask[j]),u=pc(L&lineMask[j]);
  if(3*h+2*u>10)return;
  if(h && 3*h+2*(u+min(k,pc(choices&lineMask[j])))<7)return;
 }
 if(!k){eval(H,L);return;}
 for(;pc(choices)>=k;choices&=choices-1)solveL(H,L|(choices&-choices),choices&(choices-1),k-1);
}
int main(int argc,char**argv){
 init();frame[0]=idx({1,0,0});frame[1]=idx({0,1,0});frame[2]=idx({0,0,1});frame[3]=idx({1,1,1});fm=0;for(int j:frame)fm|=Mask(1)<<j;
 int s,d;while(cin>>s>>d)limits[{s,d}]=1;
 for(heavy=6;heavy<=10;heavy+=2){
  validH.clear();seen.clear();layouts=signings=passing=0;best=32;accepted.clear();genH(fm,ALL^fm,heavy-4);
  cout<<heavy<<" heavy points, "<<validH.size()<<" framed heavy subsets, "<<seen.size()<<" orbit reductions used"<<endl;
  for(auto h:validH)solveL(h,0,ALL^h,(42-3*heavy)/2);
  cout<<"  layouts "<<layouts<<" orthogonal signings up to sign "<<signings<<" signatures accepted "<<passing<<" min failed words "<<best<<endl;
  for(auto a:accepted)cout<<" sample "<<a[0]<<" "<<a[1]<<" "<<a[2]<<'\n';cout.flush();
 }
}
