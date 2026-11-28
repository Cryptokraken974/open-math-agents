#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <random>
#include <fstream>
#include <iostream>
using namespace std;
using Bits=__uint128_t;
int count(Bits a){return __builtin_popcountll((unsigned long long)a)+__builtin_popcountll((unsigned long long)(a>>64));}
int score(Bits x,Bits y,int a){int t=count(x&y)+a;return t==1||t==2?0:1;}
struct State{array<Bits,84> r{};vector<pair<int,int>> edges;int value=0;};
Bits bit(int i){return (Bits)1<<i;}
int full(const State &s){int v=0;for(int i=0;i<84;i++)for(int j=0;j<i;j++)v+=score(s.r[i],s.r[j],bool(s.r[i]&bit(j)));return v;}
void save(const State&s,const char*path){ofstream out(path);for(int i=0;i<84;i++)for(int j=i+1;j<84;j++)if(s.r[i]&bit(j))out<<i<<" "<<j<<"\n";}
struct Move{int a,b,c,d,i,j;};
int change(State&s,Move m){
    int u[4]={m.a,m.b,m.c,m.d}; Bits h[4]={bit(m.b)|bit(m.c),bit(m.a)|bit(m.d),bit(m.d)|bit(m.a),bit(m.c)|bit(m.b)};
    Bits special=bit(u[0])|bit(u[1])|bit(u[2])|bit(u[3]);int delta=0;
    for(int i=0;i<4;i++){
        Bits old=s.r[u[i]], nr=old^h[i];
        // A two-switch changes common counts only for rows with exactly one of the two toggled neighbors.
        int v1= i==0?m.b:i==1?m.a:i==2?m.d:m.c;
        int v2= i==0?m.c:i==1?m.d:i==2?m.a:m.b;
        Bits touched=(s.r[v1]^s.r[v2])&~special;
        for(int half=0;half<2;half++){
            auto mask=(unsigned long long)(touched>>(half*64));
            while(mask){int j=__builtin_ctzll(mask)+64*half;mask&=mask-1;
                int adj=bool(old&bit(j));
                delta+=score(nr,s.r[j],adj)-score(old,s.r[j],adj);
            }
        }
        for(int j=0;j<i;j++)delta+=score(nr,s.r[u[j]]^h[j],bool(nr&bit(u[j])))-score(old,s.r[u[j]],bool(old&bit(u[j])));
    }
    return delta;
}
void apply(State&s,Move m){
    s.r[m.a]^=bit(m.b)|bit(m.c);s.r[m.b]^=bit(m.a)|bit(m.d);
    s.r[m.c]^=bit(m.d)|bit(m.a);s.r[m.d]^=bit(m.c)|bit(m.b);
    s.edges[m.i]={m.a,m.c};s.edges[m.j]={m.b,m.d};
}
bool valid(State&s,Move m){return m.a!=m.c&&m.a!=m.d&&m.b!=m.c&&m.b!=m.d&&!(s.r[m.a]&bit(m.c))&&!(s.r[m.b]&bit(m.d));}
int main(int ac,char**av){
    if(ac<4)return 1;State s;ifstream f(av[1]);int i,j;
    while(f>>i>>j){s.r[i]|=bit(j);s.r[j]|=bit(i);s.edges.emplace_back(i,j);}
    for(auto r:s.r)if(count(r)!=12)return 2;s.value=full(s);State best=s;save(s,av[2]);
    vector<long long> hist(201);
    int bestStep=999,tries=0;Move bestMove{};
    for(int i=0;i<504;i++)for(int j=0;j<i;j++)for(int ori=0;ori<2;ori++){
        auto [a,b]=s.edges[i];auto [c,d]=s.edges[j];if(ori)swap(c,d);Move m{a,b,c,d,i,j};
        if(!valid(s,m))continue;int e=change(s,m);hist[100+e]++;tries++;
        if(e<bestStep){bestStep=e;bestMove=m;}
    }
    printf("initial=%d distinct_valid_two_switches=%d least_delta=%d\n",s.value,tries,bestStep);
    for(int i=0;i<201;i++)if(hist[i])printf("%d:%lld ",i-100,hist[i]);puts("");fflush(stdout);
    mt19937 r(5347);
    for(int iter=0;iter<atoi(av[3]);iter++){
        if(iter%600==0)s=best;
        int tries=(iter%600)<8?1:160;int low=999;Move candidate{};
        for(int q=0;q<tries;q++){
            int i=r()%504,j=r()%504;
            auto [a,b]=s.edges[i];auto [c,d]=s.edges[j];if(r()&1)swap(c,d);
            Move m{a,b,c,d,i,j};if(!valid(s,m))continue;int g=change(s,m);if(g<low){low=g;candidate=m;}
        }
        if(low==999)continue;
        if(low<=0||(iter%600)<8||(low<=3&&(r()%100)<10)){
            apply(s,candidate);s.value+=low;
            if(s.value<best.value){if(full(s)!=s.value)return 4;best=s;save(s,av[2]);printf("improved %d %d\n",iter,s.value);fflush(stdout);}
        }
    }
}
