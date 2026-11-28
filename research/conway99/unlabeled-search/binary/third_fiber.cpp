#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

// Reconstruct the possible incidence columns of the third near fiber for
// one fixed pair of far-incidence arrays. Input comes from replay.py.
using Mask = std::uint64_t;
using Columns = std::array<Mask, 12>;
using Options = std::array<std::array<std::vector<Mask>, 12>, 12>;
int size(Mask mask) { return __builtin_popcountll(mask); }
Mask first(Mask mask) { return mask & -mask; }

struct ColumnSearch {
    std::array<Mask, 24> contact{};
    std::array<int, 24> quota{};
    void enumerate(Mask open, Mask used, std::vector<Mask>& out) const {
        Mask previous;
        do {
            previous = open;
            for (int i = 0; i < 24; ++i) {
                Mask choices = open & contact[i];
                int need = quota[i] - size(used & contact[i]);
                if (need < 0 || need > size(choices)) return;
                if (need == 0) open &= ~choices;
                else if (need == size(choices)) {
                    open &= ~choices;
                    used |= choices;
                }
            }
        } while (previous != open);
        if (!open) {
            assert(size(used) == 10);
            out.push_back(used);
            return;
        }
        int best = -1, smallest = 100000, need = 0;
        for (int i = 0; i < 24; ++i) {
            int count = size(open & contact[i]);
            if (!count) continue;
            int left = quota[i] - size(used & contact[i]);
            assert(left == 1 || left == 2);
            int ways = left == 1 ? count : count * (count - 1) / 2;
            if (ways < smallest) {
                smallest = ways;
                best = i;
                need = left;
            }
        }
        Mask choices = open & contact[best];
        open &= ~choices;
        for (Mask a = choices; a; a &= a - 1) {
            if (need == 1) enumerate(open, used | first(a), out);
            else for (Mask b = a ^ first(a); b; b &= b - 1)
                enumerate(open, used | first(a) | first(b), out);
        }
    }
};
struct MatchingSearch {
    Options options;
    Columns chosen{};
    long long nodes = 0, completions = 0;
    bool meets(int assigned, Mask candidate) const {
        for (int i = 0; i < 12; ++i) {
            if ((assigned >> i & 1) && size(chosen[i] & candidate) != 1) return false;
        }
        return true;
    }
    void enumerate(int assigned) {
        ++nodes;
        if (assigned == 4095) {
            ++completions;
            return;
        }
        int p = 0;
        while (assigned >> p & 1) ++p;
        for (int q = p + 1; q < 12; ++q) {
            if (assigned >> q & 1) continue;
            for (Mask a : options[p][q]) {
                if (!meets(assigned, a)) continue;
                for (Mask b : options[q][p]) {
                    if ((a & b) || !meets(assigned, b)) continue;
                    chosen[p] = a;
                    chosen[q] = b;
                    enumerate(assigned | 1 << p | 1 << q);
                }
            }
        }
    }
};
int main() {
    ColumnSearch columns;
    MatchingSearch matching;
    std::array<int, 12> u{}, v{}, f{};
    for (auto* map : {&u, &v, &f})
        for (int& value : *map) std::cin >> value;
    for (int t = 0; t < 60; ++t) {
        int a, b, c, d;
        if (!(std::cin >> a >> b >> c >> d)) return 2;
        for (int i : {a, b, 12 + c, 12 + d}) columns.contact[i] |= Mask(1) << t;
    }
    int optionCount = 0;
    for (int p = 0; p < 12; ++p) {
        for (int q = 0; q < 12; ++q) {
            if (p == q) continue;
            for (int i = 0; i < 12; ++i) {
                columns.quota[i] = 2 - (i == p) - (i == q) - (u[i] == p) - (f[i] == p);
                columns.quota[i + 12] = 2 - (i == p) - (i == q) - (v[i] == p) - (f[p] == i);
            }
            auto& opts = matching.options[p][q];
            columns.enumerate((Mask(1) << 60) - 1, 0, opts);
            optionCount += opts.size();
        }
    }
    matching.enumerate(0);
    std::cout << optionCount << " single-column options, " << matching.nodes
              << " matching-search nodes, " << matching.completions << " completions\n";
}
