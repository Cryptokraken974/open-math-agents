#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

// Independent check: factor each encountered integer using its least prime.
// Each starting value follows its own trajectory; paths are never merged.
int main() {
  for (int b = 400, block = 0; block < 10; ++block) {
    const int c = b + b / 6, cap = 4*c*c, maxarg = cap+c*c-b*b;
    std::vector<int> factor(maxarg+1);
    for (int p=2; p<=maxarg/p; ++p) if (!factor[p])
      for (int n=p*p; n<=maxarg; n+=p) if (!factor[n]) factor[n]=p;
    int worst=0, witness=0;
    for (int seed=0; seed<=cap; ++seed) {
      int s=seed, i=c;
      for (; i>b; --i) {
        int x=s+2*i-1;
        if (x%3==0) break;
        if (x>maxarg) return 2;
        s=x;
        while (x>1) {
          int p=factor[x] ? factor[x] : x;
          s-=s/p;
          do {x/=p;} while (x%p==0);
        }
      }
      if (i==b) return 1;
      if (c-i+1>worst) {worst=c-i+1; witness=seed;}
    }
    std::cout<<b<<" "<<c<<" "<<cap+1<<" "<<worst<<" "<<witness<<std::endl;
    b=c;
  }
}
