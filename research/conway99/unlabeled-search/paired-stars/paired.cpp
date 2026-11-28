// Exhaust the two local stars with matched crossing and given matching shifts.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <map>
#include <vector>
#include <cstdlib>
#include <string>
using namespace std;
using U=uint64_t;
int V[12][12],fo[40],fl[40],fr[40],cr[5][40],cnt,matchedShift=0;
int rot(int a,int k){return a>=10?a:5*(a/5)+(a%5+k)%5;}
int mate(int a){return a>=10?(21-a):(a+5)%10;}
int pop(U a){return __builtin_popcountll(a);}
int shift(int m,int k){int y=0;for(int p=0;p<10;p++)if((m>>p)&1)y|=1<<rot(p,k);return y;}
U shift40(U m,int k){U z=0;while(m){int i=__builtin_ctzll(m);m&=m-1;z|=1ULL<<cr[k][i];}return z;}
struct R{U d,cat[5];int a,b,support,dbl;};
vector<R> rows[2];
int degs[10],cls;
long long tested[2]={},works=0,seeds=0,pairs=0;
void leaf(U d){
 tested[cls]++;
 U dx[5]={d};for(int k=1;k<5;k++)dx[k]=shift40(d,k);
 int one=0,two=0;for(int p=0;p<10;p++){int c=2-(p==cls*5||p==mate(cls*5))-degs[p];
  if(c<0||c>2)return;
  if(c==1)one|=1<<p;else if(c==2)two|=1<<p;
 }
 for(int a=one;;a=(a-1)&one){
  if(pop(a|two)==2&&pop((one^a)|two)==2){
   R r;r.a=a|two;r.b=(one^a)|two;r.d=d;bool ok=true;
   for(int k=0;k<5;k++){r.cat[k]=dx[k]|(U(shift(r.a,k))<<40)|(U(shift(r.b,k))<<50);if(k&&pop(r.cat[0]&r.cat[k])!=1)ok=false;}
   if(ok){
    int cnt[12]={};
    for(int p=0;p<40;p++)if((d>>p)&1)cnt[fo[p]]++;
    for(int p=0;p<10;p++){cnt[8+p/5]+=(r.a>>p)&1;cnt[10+p/5]+=(r.b>>p)&1;}
    r.support=0;r.dbl=0;
    for(int i=0;i<12;i++){if(cnt[i])r.support|=1<<i;if(cnt[i]==2)r.dbl|=1<<i;}
    if(pop(r.support)!=8||pop(r.dbl)!=2)abort();rows[cls].push_back(r);
   }
  }
  if(a==0)break;
 }
}
void dfs(int start,int k,U d){
 if(k==6){leaf(d);return;}
 for(int p=start;p+6-k<=40;p++){int i=fl[p],j=fr[p];
  if(degs[i]>=2-(i==cls*5||i==mate(cls*5))||degs[j]>=2-(j==cls*5||j==mate(cls*5)))continue;
  degs[i]++;degs[j]++;dfs(p+1,k+1,d|1ULL<<p);degs[i]--;degs[j]--;
 }
}
bool nearcaps(const R&u,const R&v){
 int f[36][36]={};
 for(int s=0;s<2;s++)for(int k=0;k<5;k++){
  const R&z=s?v:u;int a[6],n=0;a[n++]=10;a[n++]=rot(s*5,k);
  for(int c=0;c<2;c++)for(int q=0;q<10;q++)if(((c?z.b:z.a)>>q)&1)a[n++]=12*(c+1)+rot(q,k);
  for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){int h=a[i],g=a[j];if(h>g)swap(h,g);
   int b=2-(h/12==g/12||h%12==g%12||(h<12&&mate(h)==g%12));
   if(++f[h][g]>b)return false;
  }
 }
 return true;
}
struct PairRows{const R *a,*b;int doubleMask;};vector<PairRows> templates_;
void save(const R&a,const R&b){templates_.push_back({&a,&b,((a.dbl|b.dbl|(a.support&b.support))&255)});}
void build(int mshift){
 matchedShift=mshift;
 for(int p=0;p<10;p++)for(int q=p+1;q<10;q++)if(q!=mate(p)){
  int i=cnt++;V[p][q]=V[q][p]=i;fl[i]=p;fr[i]=q;
 }
 int next=0;bool seen[40]={};for(int i=0;i<40;i++)if(!seen[i]){
  for(int k=0;k<5;k++){int j=V[rot(fl[i],k)][rot(fr[i],k)];seen[j]=true;fo[j]=next;}next++;
 }
 for(int k=0;k<5;k++)for(int i=0;i<40;i++)cr[k][i]=V[rot(fl[i],k)][rot(fr[i],k)];
 for(cls=0;cls<2;cls++){
  int m=cls==0?5+matchedShift:(5-matchedShift)%5;
  int r=cls*5;
  degs[m]++;degs[r]++;
  if(degs[m]<=2-(m==cls*5||m==mate(cls*5))&&degs[r]<=2-(r==cls*5||r==mate(cls*5)))dfs(0,0,0);
  degs[m]--;degs[r]--;
 }
 map<int,vector<int>> by;for(int i=0;i<rows[1].size();i++)by[rows[1][i].support].push_back(i);
 for(auto &a:rows[0])for(auto &[sup,inds]:by){
  if((a.support|sup)!=4095||(a.dbl&sup))continue;
  for(int i:inds){auto &b=rows[1][i];if(b.dbl&a.support)continue;
   // Every near label has two incidences in its sign fiber (2 per coordinate).
   if(((a.dbl|b.dbl|(a.support&sup))&0xf00)!=0xf00)continue;
   pairs++;bool ok=true;for(int t=0;t<5;t++)if(pop(a.cat[0]&b.cat[t])!=(t!=matchedShift))ok=false;
   if(!ok)continue;seeds++;if(!nearcaps(a,b))continue;works++;save(a,b);
  }
 }
 fprintf(stderr,"rows %zu %zu pairs %lld eq %lld cap %lld\n",rows[0].size(),rows[1].size(),pairs,seeds,works);
}

bool jointCaps(const R *X[],const R*Y[]){
 int f[36][36]={};
 for(int wing=0;wing<2;wing++)for(int ss=0;ss<2;ss++)for(int k=0;k<5;k++){
  auto &r=*(wing?Y[ss]:X[ss]);int pts[6]={10+wing,rot(5*ss,k)},n=2;
  for(int v=0;v<2;v++)for(int q=0;q<10;q++)if(((v?r.b:r.a)>>q)&1)pts[n++]=12*(v+1)+rot(q,k);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int a=min(pts[i],pts[j]),b=max(pts[i],pts[j]);
   int limit=2-(a/12==b/12 ||a%12==b%12||(a<12&&mate(a)==b%12));
   if(++f[a][b]>limit)return false;
  }
 }
 return true;
}

struct Gen {
 vector<vector<R>> row;
 vector<PairRows> patterns;
 Gen(int m){
  for(auto &v:rows)v.clear();templates_.clear();works=seeds=pairs=0;cnt=0;
  build(m);
  row.resize(2);
  for(int i=0;i<2;i++)row[i].swap(rows[i]);
  patterns.swap(templates_);
 }
};
int main(int argc,char**argv){
 int lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):0;
 Gen g(lo),h(hi);
 map<int,vector<int>> candidates;auto &t=g.patterns,&u=h.patterns;
 for(int x=0;x<u.size();x++)candidates[u[x].doubleMask].push_back(x);
 long long tried=0,valid=0,cap=0;
 for(int xi=0;xi<t.size();xi++){auto &x=t[xi];
 for(int yi:candidates[x.doubleMask^255]){
  auto &y=u[yi];tried++;const R *X[2]={x.a,x.b},*Y[2]={y.a,y.b};bool ok=true;
  for(int i=0;i<2&&ok;i++)for(int j=0;j<2&&ok;j++)for(int k=0;k<5;k++){
   int expected=2;
   if(i==j){expected-=2*(k==0);}
   else{int a=i?(5-lo)%5:lo,b=i?(5-hi)%5:hi;expected-=(k==a)+(k==b);}
   if(pop(X[i]->cat[0]&Y[j]->cat[k])!=expected){ok=false;break;}
  }
  if(ok){valid++;if(jointCaps(X,Y)){cap++;printf("profile");for(auto z:{X[0],X[1],Y[0],Y[1]})printf(" %llu %d %d",(unsigned long long)z->d,z->a,z->b);puts("");}}
 }}
 printf("combined templates %zu %zu pairs with complementary core counts %lld matches %lld near-caps %lld\n",t.size(),u.size(),tried,valid,cap);
}
