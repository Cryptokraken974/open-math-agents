#include <array>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
#include <cstdint>
#include <cmath>
using namespace std;
constexpr int n=84;
long long scale=100000000, cosine[n], scores[84], best=1000000000000;
vector<int> nontrivial, paired, single,chosen, bestSet;
array<array<long long,n>,n> contributions;
uint64_t candidate_count=0;
void visit(int depth,int i,int j,int p,int s){
 if(p==0&&s==0){candidate_count++;long long val=0;
 for(int ch:nontrivial){val=max(val,llabs(scores[ch]+scale/2)); if(val>=best)return;}
 best=val;bestSet=chosen;return;}
 bool pair=p>0;auto &v=pair?paired:single;
 for(int k=pair?i:j;k<=int(v.size())-(pair?p:s);k++){int gen=v[k];chosen.push_back(gen);
 for(int ch:nontrivial)scores[ch]+=contributions[gen][ch];
 visit(depth+1,pair?k+1:i,pair?j:k+1,p-pair,s-!pair);
 for(int ch:nontrivial)scores[ch]-=contributions[gen][ch]; chosen.pop_back();}
}
int main(int argc,char** argv){int m=atoi(argv[1]),h=84/m;ifstream f(argv[2]);
 for(auto &v:cosine)if(!(f>>v))return 2;
 for(int x=1;x<84;x++){int inv=((m-x/h)%m)*h+(h-x%h)%h;
 if(x<=inv)nontrivial.push_back(x);
 if(x<inv)paired.push_back(x);if(x==inv)single.push_back(x);
 for(int c=0;c<84;c++){int phase=((84/m)*(c/h)*(x/h)+(84/h)*(c%h)*(x%h))%84;
 contributions[x][c]=cosine[phase]/(x==inv?2:1);}
 }
 for(int s=0;s<=int(single.size());s+=2)visit(0,0,0,(12-s)/2,s);
 cout<<m<<"x"<<h<<" graphs "<<candidate_count<<" best rounded "<<best<<" inverse-orbit representatives";
 for(int x:bestSet)cout<<" "<<x;cout<<"\n";
}
