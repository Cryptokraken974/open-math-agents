#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using Graph=array<unsigned,18>;
int pc(unsigned a){return __builtin_popcount(a);}
bool partial(const Graph&A,const Graph&R) {
 for(int i=0;i<18;i++)for(int j=0;j<i;j++){
  unsigned common=A[i]&A[j];int c=pc(common),e=A[i]>>j&1;
  if(c+e>2)return false;
  if(c==2){int u=__builtin_ctz(common),v=__builtin_ctz(common&(common-1));
   if(((R[i]>>u)^(R[j]>>v))&1)return false;
   if(((R[i]>>v)^(R[j]>>u))&1)return false;}
 }
 return true;
}
Graph add(Graph A,unsigned tri){for(unsigned s=tri;s;s&=s-1){int i=__builtin_ctz(s);A[i]|=tri^(1u<<i);}return A;}
long long totals[5]={};
int main(int argc,char**argv){
 if(argc!=3)return 2;ifstream in(argv[1]);ofstream out(argv[2]);string line;
 while(getline(in,line)){
  if(line.empty())continue; Graph A={},R={};
  for(int j=1,z=0;j<18;j++)for(int i=0;i<j;i++,z++)if((line[1+z/6]-63)>>(5-z%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;}
  for(int i=0;i<18;i++)for(int j=0;j<i;j++)if((A[i]>>j&1)&&(A[i]&A[j])){R[i]|=1u<<j;R[j]|=1u<<i;}
  vector<unsigned> possible;
  for(int i=0;i<18;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){
   unsigned tri=(1<<i)|(1<<j)|(1<<k);
   if((A[i]|A[j]|A[k])&tri)continue;
   if((A[i]&A[j])||(A[i]&A[k])||(A[j]&A[k]))continue;
   if(partial(add(A,tri),R))possible.push_back(tri);
  }
  for(int i=0;i<int(possible.size());i++)for(int j=0;j<i;j++){
   unsigned t=possible[i],u=possible[j];
   if(pc(t&u)>1)continue;
   totals[0]++;
   Graph H=add(add(A,t),u);
   if(!partial(H,R))continue; totals[1]++;
   int three=0;
   for(int k=0;k<18;k++)for(int l=0;l<k;l++)if(H[k]>>l&1)three+=pc(H[k]&H[l]);
   if(three!=18)continue;totals[2]++;
   // Every red exterior-to-low edge belongs to an HLL triangle. Inspect every possible
   // exterior footprint (0,2,4 points of this low class). For an internal witness
   // of the same nonadjacent pair, square opposition specifies both edge colors.
   int pair[18][18]={},blocks[18]={};bool good=true;vector<unsigned> fs;
   for(unsigned q=1;q<(1u<<18);){int l=pc(q);
    if(l==2||l==4){
     bool ok=true;
     for(unsigned a=q;a&&ok;a&=a-1){int x=__builtin_ctz(a);unsigned inner=H[x]&q;
      if(pc(inner)>1){ok=false;break;}
      if(inner){int y=__builtin_ctz(inner);if(H[x]&H[y]){ok=false;break;}}
      for(unsigned b=(a&(a-1));b;b&=b-1){int y=__builtin_ctz(b);unsigned mids=H[x]&H[y];
       if(pc(mids)+(H[x]>>y&1)>=2){ok=false;break;}
       if(mids&&!(H[x]>>y&1)){int z=__builtin_ctz(mids);
        if(bool(H[y]&q)!=bool(R[x]>>z&1)||bool(inner)!=bool(R[y]>>z&1)){ok=false;break;}}
      }
     }
     if(ok){fs.push_back(q);for(unsigned a=q;a;a&=a-1){int x=__builtin_ctz(a);blocks[x]++;for(unsigned b=a&(a-1);b;b&=b-1)pair[x][__builtin_ctz(b)]++;}}
    }
    // enumerate only size two/four; q=1 starts seed
    if(q==1){q=3;continue;}
    unsigned lo=q&(-q);unsigned tmp=q+lo;
    q=tmp|(((tmp^q)/lo)>>2);
    if(q>=(1u<<18)&&l==2)q=15;
   }
   for(int k=0;k<18;k++)for(int l=k+1;l<18;l++)
    if(!pair[k][l]&&(pc(H[k]&H[l])+(H[k]>>l&1)<2))good=false;
   if(!good)continue;totals[3]++;
   out<<line<<" "<<t<<" "<<u<<" "<<fs.size()<<"\n";
  }
 }
 for(auto n:totals)cout<<n<<" ";cout<<"\n";
}
