#include <cstdio>
#include <vector>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <array>
using namespace std;
using U=uint64_t;
constexpr int n=42;constexpr U full=(1ull<<n)-1, nz=full-1;
int t[n][n],iv[n],as,cs,xt[12];
vector<vector<int>> orbs;
vector<array<U,3>> sides;
uint64_t leaves=0,canonical=0,admissible=0,observed=0, sol=0,crossmax=0, semi=0; int minbad=43;
FILE *f,*audit;
inline U bit(int i){return 1ull<<i;}
inline int lsb(U x){return __builtin_ctzll(x);}
U perm(U x,int z,bool left){U r=0;while(x){int y=lsb(x);x&=x-1;r|=bit(left?t[z][y]:t[y][z]);}return r;}
bool merge_counts(U &on,U &two,U add,U twice){
 if((two&add)||(twice&on))return false;
 two|=twice|(on&add);on|=add;return true;
}
void side(int i,int left,U S){
 if(left==0){
  U on=S,two=0;
  for(U u=S;u;u&=u-1)if(!merge_counts(on,two,perm(S,lsb(u),true)&nz,0))return;
  sides.push_back({S,on,two});return;
 }
 if(i==int(orbs.size())||2*(int(orbs.size())-i)<left)return;
 side(i+1,left,S);int cnt=orbs[i].size();if(left>=cnt)side(i+1,left-cnt,S|bit(orbs[i][0])|bit(orbs[i].back()));
}
struct Opt{U s,o,p,v;};
void check(U C,U lo,U lt,U ro,U rt) {
 ++leaves;for(U u=C;u;u&=u-1){int x=iv[lsb(u)];if(perm(C,x,true)<C)return;}
 ++canonical;
 vector<Opt> left,right;
 auto options=[&](vector<Opt>&v,U on,U tw,bool isLeft){
  for(auto [s,one,two]:sides){
   if((one|on)!=nz || (two&on)||(one&tw))continue;
   U w=0,h=0,vv=0;for(U z=s;z;z&=z-1){U q=perm(C,lsb(z),isLeft);vv|=h&q;h|=w&q;w|=q;}
   v.push_back({s,w,h,vv});
  }
 };
 options(left,lo,lt,true);if(left.empty())return;
 options(right,ro,rt,false);if(right.empty())return;
 ++semi;
 for(auto a:left)for(auto b:right){
  ++admissible;
  if(audit) fprintf(audit,"%llu %llu %llu\n",a.s,b.s,C);
  U high=a.v|b.v|(C&(a.p|b.p))|(a.o&b.p)|(a.p&b.o)|(C&a.o&b.o);
  U low=full&~(C|a.o|b.o);int bad=__builtin_popcountll(high|low);
  if(bad<minbad){minbad=bad;fprintf(f,"near %d %llu %llu %llu\n",bad,a.s,b.s,C);fflush(f);}
  if(!bad){++sol;fprintf(f,"hit %llu %llu %llu\n",a.s,b.s,C);fflush(f);}
 }
}
void visit(int start,int level,U C,U lo,U lt,U ro,U rt){
 if(level==cs){check(C,lo,lt,ro,rt);return;}
 int r=cs-level;
 for(int x=start;x<=n-r;x++){
  U a=0,b=0,c=0,d=0;bool ok=true;
  auto add=[&](U&on,U&tw,int p){U z=bit(p);if(tw&z){ok=false;return;}tw|=on&z;on|=z;};
  for(int i=0;i<level;i++){int y=xt[i];int h=t[x][iv[y]],k=t[iv[x]][y];add(a,b,h);add(a,b,iv[h]);add(c,d,k);add(c,d,iv[k]);if(!ok)break;}
  U xl=lo,yl=lt,xr=ro,yr=rt;
  if(ok&&merge_counts(xl,yl,a,b)&&merge_counts(xr,yr,c,d)){xt[level]=x;visit(x+1,level+1,C|bit(x),xl,yl,xr,yr);}
 }
}
int main(int argc,char**argv){
 FILE*in=fopen(argv[1],"rb");for(auto &row:t)for(int&v:row)v=fgetc(in);fclose(in);audit=argc>4?fopen(argv[4],"w"):nullptr;cs=atoi(argv[2]);as=12-cs;f=fopen(argv[3],"w");
 for(int x=1;x<n;x++){int y=0;while(t[x][y])++y;iv[x]=y;if(x==y)orbs.push_back({x});else if(x<y)orbs.push_back({x,y});}
 side(0,as,0);visit(1,1,1,0,0,0,0);
 printf("%s c %d S %zu C %llu normalized %llu pairedCandidates %llu finalTries %llu bestCrossFailures %d solutions %llu\n",argv[1],cs,sides.size(),leaves,canonical,semi,admissible,minbad,sol);
}
