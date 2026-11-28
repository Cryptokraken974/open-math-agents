#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>

constexpr int n=84;
int table[n][n], inverses[n], state[n], values[12], group_id;
std::vector<int> pairs, singles;
uint64_t admissible[13], complete, hits;
int best=1000, allowance, over;
bool try_step(int x, int size, bool both, int *changes, int &count) {
    int y=inverses[x];
    auto bump=[&](int z) {
        if(z){ changes[count++]=z; if(++state[z]==3)++over; }
    };
    bump(x); if(both)bump(y);
    int added[2]={x,y}; int length=both?2:1;
    for(int j=0;j<length;j++) {
        int a=added[j];
        for(int i=0;i<size;i++){ bump(table[a][values[i]]); bump(table[values[i]][a]); }
        for(int i=0;i<length;i++) bump(table[a][added[i]]);
    }
    if(over>allowance) return false;
    values[size]=x;if(both)values[size+1]=y;return true;
}
void visit(int size, int pstart, int sstart, int np, int ns){
    ++admissible[size];
    if(np==0 && ns==0){
        ++complete; int holes=over;
        for(int z=1;z<n;z++)holes+=state[z]==0;
        if(holes<best){best=holes; printf("group %d minholes %d steps",group_id,holes);
           for(int i=0;i<12;i++)printf(" %d",values[i]); puts("");fflush(stdout);}
        if(!holes)++hits;
        return;
    }
    bool both=np>0; const auto &pool=both?pairs:singles;
    int end=pool.size()-(both?np:ns);
    for(int j=(both?pstart:sstart); j<=end; j++){
        int count=0,changes[96];int x=pool[j];
        if(try_step(x,size,both,changes,count))
            visit(size+(both?2:1),both?j+1:pstart,both?sstart:j+1,np-both,ns-!both);
        for(int i=0;i<count;i++)if(state[changes[i]]--==3)--over;
    }
}
int main(int argc,char **argv) {
    allowance=std::atoi(argv[3]);group_id=std::atoi(argv[1]);std::ifstream in(argv[2],std::ios::binary);
    if(!in)return 1;
    for(auto &row:table)for(int &x:row){x=in.get();if(x<0||x>=n)return 2;}
    for(int i=1;i<n;i++) {
        if(table[0][i]!=i||table[i][0]!=i)return 3;
        int j=0;while(j<n&&table[i][j])j++;
        if(j==n||table[j][i]) return 4;
        inverses[i]=j;
        if(i<j)pairs.push_back(i);else if(i==j)singles.push_back(i);
    }
    for(int ns=0;ns<=std::min<int>(12,singles.size());ns+=2) {
        int np=(12-ns)/2;if(np<=int(pairs.size()))visit(0,0,0,np,ns);
    }
    printf("SUMMARY %d %llu %llu %d\n",group_id,(unsigned long long)complete,(unsigned long long)hits,best);
}
