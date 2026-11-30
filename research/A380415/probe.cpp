#include <cstdio>
#include <vector>
#include <algorithm>
int main(){
 int B=2000000,N=1250,M=B+N*N+5;
 std::vector<int> phi(M+1),v(M+1),w(M+1);
 for(int i=0;i<=M;i++)phi[i]=v[i]=i;
 for(int i=2;i<=M;i++)if(phi[i]==i)for(int j=i;j<=M;j+=i)phi[j]-=phi[j]/i;
 for(int k=1;k<=N;k++){
   for(int s=0;s<=M-k*k;s++)w[s]=v[phi[s+2*k-1]];
   v.swap(w);
   if(k==320||k==400||k==500||k==1000||k==1250){
      int z=0,fs=-1,ff=-1;for(int s=0;s<=B;s+=2)if(v[s]!=20){if(!z){fs=s;ff=v[s];}z++;}
      printf("%d: even seed exceptions %d, first %d --> %d\n",k,z,fs,ff);fflush(stdout);
   }
 }
}
