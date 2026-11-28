// Test all orientations of all four-point subsets of a graph edge list.
// Build: c++ -O3 -std=c++17 check_four.cpp -o check_four
// Run: ./check_four 84 12 candidate.txt
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int main(int argc, char** argv) {
    if (argc!=4) return 2;
    const int n=stoi(argv[1]), k=stoi(argv[2]);
    if(n<4 || k<0 || k>=n) return 2;
    ifstream in(argv[3]);
    if(!in) return 2;
    vector<vector<int>> A(n, vector<int>(n)), score=A;
    int i,j;
    while(in>>i>>j) {
        if(i<0 || j<0 || i>=n || j>=n || i==j || A[i][j]) return 2;
        A[i][j]=A[j][i]=1;
    }
    if (!in.eof()) return 2;
    for(i=0;i<n;i++) {
        if(count(A[i].begin(),A[i].end(),1)!=k) return 2;
        for(j=0;j<n;j++) {
            score[i][j]=A[i][j];
            for(int z=0;z<n;z++) score[i][j]+=A[i][z]*A[z][j];
        }
    }
    long long tested=0, failures=0, pairFailures=0;
    for(i=0;i<n;i++) for(j=i+1;j<n;j++) pairFailures+=score[i][j]<1 || score[i][j]>2;
    array<int,4> witness{}; int worst=-1000000;
    for(int d=0;d<n;d++)
        for(int a=0;a<n;a++) if(a!=d)
            for(int b=a+1;b<n;b++) if(b!=d)
                for(int c=b+1;c<n;c++) if(c!=d) {
                    int value=score[a][b]+score[a][c]+score[b][c]
                               -score[d][a]-score[d][b]-score[d][c];
                    ++tested;
                    if(value>2) ++failures;
                    if(value>worst) { worst=value; witness={d,a,b,c}; }
                }
    cout<<"vertices "<<n<<" degree "<<k<<" oriented checks "<<tested<<" violations "<<failures
        <<" maximum "<<worst<<" center and leaves";
    for(int i:witness) cout<<" "<<i;
    cout<<" bad pairs "<<pairFailures<<"\n";
    return 0;
}
