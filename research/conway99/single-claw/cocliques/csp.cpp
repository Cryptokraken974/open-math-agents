#include "rowcensus.cpp"
using Domains=array<vector<int>,77>;
long long branches,passes;
bool comp(int i,W x,int j,W y){
 int a=(x>>j)&1,b=(y>>i)&1;
 return a==b && card(x&y)+ct(block[i]&block[j])+a==2;
}
bool dfs(Domains &domains){
 branches++;
 for(;;){
   passes++;
   int changed=0;
   for(int i=0;i<77;i++){
    vector<int> kept;
    for(int h:domains[i]){
     bool all=true;
     for(int j=0;j<77&&all;j++)if(j!=i){
      bool ok=false;
      for(int k:domains[j])if(comp(i,existrow[i][h],j,existrow[j][k])){ok=true;break;}
      if(!ok)all=false;
     }
     if(all)kept.push_back(h);
    }
    if(kept.empty())return false;
    changed+=domains[i].size()-kept.size();domains[i]=kept;
   }
   if(!changed)break;
 }
 int ptr=-1;
 for(int i=0;i<77;i++)if(domains[i].size()>1&&(ptr<0||domains[ptr].size()>domains[i].size()))ptr=i;
 if(ptr<0)return true;
 for(int x:domains[ptr]){Domains next=domains;next[ptr]={x};if(dfs(next))return true;}
 return false;
}
bool solve(){
 Domains d;
 for(int i=0;i<77;i++)for(int j=0;j<(int)existrow[i].size();j++)d[i].push_back(j);
 branches=0;passes=0;bool yes=dfs(d);printf(" branches=%lld passes=%lld exists=",branches,passes);return yes;
}
