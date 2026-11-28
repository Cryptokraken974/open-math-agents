#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <array>
#include <map>
#include <tuple>
using B=__uint128_t;
using Mat=std::array<B,84>;
int fst(B x){return (uint64_t)x?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}
int pop(B x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}
B image(const Mat&A,B v){B r=0;while(v){int i=fst(v);v&=v-1;r^=A[i];}return r;}
int rank(Mat m){Mat piv={};int r=0;for(B x:m){while(x){int i=fst(x);if(piv[i])x^=piv[i];else{piv[i]=x;r++;break;}}}return r;}
int main(int ac,char**av){
 int n;FILE* f=fopen(av[1],"r");fscanf(f,"%d",&n);std::vector<Mat> o(n);for(auto&a:o)for(B &v:a){unsigned long long lo,hi;fscanf(f,"%llu %llu",&lo,&hi);v=(B(hi)<<64)+lo;}fclose(f);
 std::array<int,84> lab,mate;int k=0;for(int a=0;a<14;a++)for(int b=a+1;b<14;b++)if(a/2!=b/2){lab[k]=(1<<a)|(1<<b);mate[k]=(1<<(a^1))|(1<<(b^1));k++;}
 Mat D={},T={};for(int i=0;i<84;i++)for(int j=0;j<84;j++)if(i!=j){if(__builtin_popcount(lab[i]&lab[j])%2)D[i]|=B(1)<<j;if(__builtin_popcount(mate[i]&lab[j])%2)T[i]|=B(1)<<j;}
 int split=n/2;std::vector<B> lin(n);std::vector<std::vector<B>> tabL(n,std::vector<B>(1<<split)),tabR(n,std::vector<B>(1<<(n-split)));
 for(int i=0;i<n;i++){lin[i]=o[i][0]^image(o[i],o[i][0]);std::vector<B> q(n);for(int j=0;j<n;j++)q[j]=image(o[i],o[j][0])^image(o[j],o[i][0]);
 for(int m=1;m<1<<split;m++)tabL[i][m]=tabL[i][m&(m-1)]^q[__builtin_ctz(m)];
 for(int m=1;m<1<<(n-split);m++)tabR[i][m]=tabR[i][m&(m-1)]^q[split+__builtin_ctz(m)];}
 B val=0,row=0;int g=0;std::map<int,int> par;std::map<std::tuple<int,int,int>,int> full;int best=1000;
 for(int m=1;m<1<<n;m++){int i=__builtin_ctz(m);val^=lin[i]^tabL[i][g% (1<<split)]^tabR[i][g>>split];g^=1<<i;row^=o[i][0];if(val!=D[0])continue;
   int d=pop(row);par[d]++;
   int syndrome=0;B z=row^T[0];while(z){int j=fst(z);z&=z-1;syndrome^=lab[j];}if(syndrome)continue;
   Mat H={},E={};for(int j=0;j<n;j++)if(g&(1<<j))for(int l=0;l<84;l++)H[l]^=o[j][l];
   int missed=0;for(int l=0;l<84;l++){E[l]=H[l]^T[l];if(l&& !(row&(B(1)<<l))&&!(row&H[l]))missed++;}
   int r=rank(E);full[{d,r,missed}]++;
   if(r==40&&d<best){best=d;FILE* fo=fopen(av[2],"w");fprintf(fo,"40\n");for(int i=0;i<84;i++)for(int j=0;j<i;j++)if(H[i]&(B(1)<<j))fprintf(fo,"%d %d\n",j,i);fclose(fo);}
 }
 for(auto a:par)printf("par degree %d count %d\n",a.first,a.second);
 for(auto a:full){auto [d,r,h]=a.first;printf("full degree %d rank %d missed %d count %d\n",d,r,h,a.second);}
}
