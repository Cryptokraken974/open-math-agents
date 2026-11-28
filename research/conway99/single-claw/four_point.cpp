// Check the single four-point inequality for every distinguished center.
#include <algorithm>
#include <array>
#include <bitset>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
using namespace std;
int main(int argc, char**argv) {
    if(argc!=2)return 2;
    constexpr int n=84;
    array<bitset<n>,n> neighbors{};
    ifstream input(argv[1]); int a,b;
    while(input>>a>>b) {
        if(a<0 || a>=n || b<0 || b>=n || a==b || neighbors[a][b]) return 3;
        neighbors[a].set(b);neighbors[b].set(a);
    }
    if(!input.eof())return 3;
    for(const auto &row:neighbors)if(row.count()!=12)return 4;
    int s[n][n]={};
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)
        s[j][i]=s[i][j]=int((neighbors[i]&neighbors[j]).count())+neighbors[i][j];
    long long total=0,failed=0;
    int worst=-100;array<int,4> witness{};
    map<int,long long> counts;
    for(int d=0;d<n;d++)
        for(int i=0;i<n;i++)if(i!=d)
            for(int j=i+1;j<n;j++)if(j!=d)
                for(int k=j+1;k<n;k++)if(k!=d){
                    int value=s[i][j]+s[j][k]+s[i][k]-s[i][d]-s[j][d]-s[k][d];
                    total++;counts[value]++;failed+=value>2;
                    if(value>worst){worst=value;witness={i,j,k,d};}
                }
    cout<<"Tested "<<total<<" quadruples with specified center. Violations "<<failed
        <<". Maximum "<<worst<<". Witness (leaves then center):";
    for(int v:witness)cout<<" "<<v;
    cout<<"\n";
    for(auto [value,count]:counts)cout<<value<<" "<<count<<"\n";
}
