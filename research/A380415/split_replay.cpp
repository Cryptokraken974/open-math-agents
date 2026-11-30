// Independent direct sweep. Euler's criterion decides whether 4*C+1 is a square modulo p.
#include <cstdio>
#include <vector>
static int power(int a, int n, int p) {
    int v = 1;
    while (n) {
        if (n % 2) v = v * a % p;
        a = a * a % p;
        n /= 2;
    }
    return v;
}
int main() {
    const int cap = 20 * 3200 * 3200;
    std::vector<int> primes;
    std::vector<std::vector<char>> allowed;
    for (int p = 3; p <= 251; p += 2) {
        bool prime = true;
        for (int q = 3; q*q <= p; q += 2) if (p % q == 0) prime = false;
        if (!prime) continue;
        primes.push_back(p);
        std::vector<char> table(p);
        for (int j = 0; j < p; ++j) {
            int d = (4*j+1) % p;
            table[j] = (d == 0 || power(d,(p-1)/2,p) == 1);
        }
        allowed.push_back(table);
    }
    int maximum = 0;
    std::vector<int> extrema;
    for (int c = 1; c <= cap; c += 2) {
        unsigned i = 0;
        while (i < primes.size() && !allowed[i][c % primes[i]]) ++i;
        if (i == primes.size()) return 1;
        int p = primes[i];
        if (p > maximum) { maximum = p; extrema.clear(); }
        if (p == maximum) extrema.push_back(c);
    }
    std::printf("limit %d maximum least root prime %d attainers",cap,maximum);
    for (int c : extrema) std::printf(" %d",c);
    std::puts("");
}
