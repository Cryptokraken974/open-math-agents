#include <algorithm>
#include <array>
#include <cstdio>
#include <unordered_map>
#include <vector>
#include <set>
#include <cstdlib>
#include <cstdint>
using namespace std;
using Row=array<int,7>;
int movebit(int b,int k,int off,int exchange,int shift){int z=0;for(int p=0;p<22;p++)if(b&(1<<p)){
 int color=p/11, x=p%11;
 z|=1<<(11*(color^exchange)+(k*x+(color?off:0)+shift)%11);}return z;}
int main(int argc,char **argv){
 vector<int> reps;unordered_map<int,int> code;
 for(int x=0;x<(1<<22);x++)if(__builtin_popcount(x)==4&&!code.count(x)){
 int i=reps.size();reps.push_back(x);for(int t=0;t<11;t++)code[movebit(x,1,0,0,t)]=i;
 }
 vector<vector<int>> perm;
 for(int k=1;k<11;k++)for(int o=0;o<11;o++)for(int e=0;e<2;e++){
 vector<int> p;for(int x:reps)p.push_back(code.at(movebit(x,k,o,e,0)));perm.push_back(p);}
 unsigned long long rows=0;
 set<Row> seen;
 FILE *f=fopen("trans100.txt","r");int b;while(fscanf(f,"%d",&b)==1){Row r{};r[0]=code.at(b);
 bool complete=true;for(int i=1;i<77;i++){if(fscanf(f,"%d",&b)!=1){complete=false;break;}if(i%11==0)r[i/11]=code.at(b);}
 if(!complete)break;
 sort(r.begin(),r.end());rows++;
 if(seen.count(r))continue;
 Row best=r;for(auto &p:perm){Row s{};for(int j=0;j<7;j++)s[j]=p[r[j]];sort(s.begin(),s.end());best=min(best,s);}
 seen.insert(best);
 }
 FILE*out=fopen("order11-reps.txt","w");
 for(auto r:seen){for(int j=0;j<7;j++)fprintf(out,"%d%c",reps[r[j]],j==6?'\n':' ');}fclose(out);
 printf("%llu raw %zu canonical\n",rows,seen.size());
}
