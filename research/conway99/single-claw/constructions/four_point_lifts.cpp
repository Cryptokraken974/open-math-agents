// Evaluate the four-point maximum on the exhaustive two-orbit census.
// Input directory must contain the *.audit and group *.bin made by replay.py.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
using namespace std;
int main(int argc,char**argv){
 if(argc!=3)return 2;
 const string dir=argv[1];int best=50;long long seen=0;
 for(string name:{"D14xC3","S3xC7","F21xC2","F42","D42","cyclic"}){
  unsigned char table[42][42];ifstream f(dir+"/"+name+".bin",ios::binary);
  if(!f.read(reinterpret_cast<char*>(table),sizeof(table)))return 3;
  for(int c=4;c<=9;c++){
   ifstream data(dir+"/"+name+"-"+to_string(c)+".audit");
   if(!data)return 4;
   uint64_t A,B,C;
   while(data>>A>>B>>C){
    seen++; array<array<uint64_t,2>,84> r{};int s[84][84]={};
    uint64_t rev=0;for(int i=0;i<42;i++)for(int j=0;j<42;j++)if(!table[i][j]&&(C>>i&1))rev|=1ULL<<j;
    for(int i=0;i<42;i++)for(int j=0;j<42;j++){
     uint64_t bit=1ULL<<table[i][j];
     if(A>>j&1)r[i][0]|=bit;
     if(C>>j&1)r[i][1]|=bit;
     if(rev>>j&1)r[i+42][0]|=bit;
     if(B>>j&1)r[i+42][1]|=bit;
    }
    for(int i=0;i<84;i++){
     if(__builtin_popcountll(r[i][0])+__builtin_popcountll(r[i][1])!=12)return 5;
     for(int j=0;j<i;j++)s[i][j]=s[j][i]=__builtin_popcountll(r[i][0]&r[j][0])+__builtin_popcountll(r[i][1]&r[j][1])+((r[i][j/42]>>(j%42))&1);
    }
    int maxScore=-100;
    for(int d:{0,42}){
     for(int i=0;i<84&&maxScore<best;i++)if(i!=d)
      for(int j=i+1;j<84&&maxScore<best;j++)if(j!=d)
       for(int k=j+1;k<84;k++)if(k!=d){
        int value=s[i][j]+s[i][k]+s[j][k]-s[i][d]-s[j][d]-s[k][d];
        maxScore=max(maxScore,value);
        if(maxScore>=best)break;
       }
    }
    if(maxScore<best){
     best=maxScore;cout<<name<<" "<<c<<" "<<seen<<" maximum "<<best<<endl;
     ofstream out(argv[2]);
     for(int i=0;i<84;i++)for(int j=i+1;j<84;j++)if(r[i][j/42]>>(j%42)&1)out<<i<<" "<<j<<"\n";
    }
   }
  }
 }
 cout<<"Census "<<seen<<", minimum four-point maximum "<<best<<endl;
 return seen==29340?0:6;
}
