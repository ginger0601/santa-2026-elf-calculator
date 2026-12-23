#include <bits/stdc++.h>
using namespace std;
using u64 = unsigned long long;
using i128 = __int128_t;

static const u64 LIM = 1000000000000000000ULL;

struct Block {
    string id;
    u64 target = 0, limit = LIM;
    int c = 0;
    vector<u64> rest;
};

static inline void push_if(vector<u64>& v, u64 x, u64 lim) {
    if (x > 0 && x <= lim) v.push_back(x);
}

static inline void cands(u64 t, u64 a, u64 lim, vector<u64>& out) {
    out.clear();
    push_if(out, (t > a ? t - a : 0), lim);
    if (t <= lim - a) out.push_back(t + a);
    if (a > t) out.push_back(a - t);
    if (a && t % a == 0) out.push_back(t / a);
    if (t && a % t == 0) out.push_back(a / t);
    if (a && t <= lim / a) out.push_back(t * a);
    sort(out.begin(), out.end());
    out.erase(unique(out.begin(), out.end()), out.end());
}

static bool has2(const vector<u64>& a, const vector<u64>& b, u64 t, u64 lim) {
    // cost <=2: t = a_i op b_j (a=R0, b=R1) plus R0/R1 membership handled by caller
    for (u64 x : a) {
        if (t > x && binary_search(b.begin(), b.end(), t - x)) return true;
        if (t <= lim - x && binary_search(b.begin(), b.end(), t + x)) return true;
        if (x > t && binary_search(b.begin(), b.end(), x - t)) return true;
        if (x && t % x == 0 && binary_search(b.begin(), b.end(), t / x)) return true;
        if (t && x % t == 0 && binary_search(b.begin(), b.end(), x / t)) return true;
        if (x && t <= lim / x && binary_search(b.begin(), b.end(), t * x)) return true;
    }
    return false;
}

static bool can3(u64 x, u64 lim, const vector<u64>& R0, const vector<u64>& R1, const vector<u64>& R2) {
    if (binary_search(R2.begin(), R2.end(), x)) return true;
    // (0,2): x = seed op R2  (also covers R2 op seed via candidates)
    if (has2(R0, R2, x, lim)) return true;
    // (1,1): x = R1 op R1
    if (has2(R1, R1, x, lim)) return true;
    return false;
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "usage: tail4 input.txt [cap_s]\n"); return 2; }
    double cap = argc > 2 ? atof(argv[2]) : 30.0;
    ifstream fin(argv[1]);
    int n; fin >> n;
    for (int z = 0; z < n; z++) {
        Block B; int rs;
        fin >> B.id >> B.target >> B.limit >> B.c >> rs;
        B.rest.resize(rs);
        for (int i = 0; i < rs; i++) fin >> B.rest[i];
        auto t0 = chrono::steady_clock::now();
        auto el = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
        vector<u64> R0 = B.rest; sort(R0.begin(), R0.end()); R0.erase(unique(R0.begin(), R0.end()), R0.end());
        // R1
        vector<u64> R1;
        for (size_t i = 0; i < R0.size(); i++) for (size_t j = i; j < R0.size(); j++) {
            u64 a = R0[i], b = R0[j];
            if (a <= B.limit - b) R1.push_back(a + b);
            if (b > a) R1.push_back(b - a);
            if (a == 0 || b <= B.limit / a) R1.push_back(a * b);
            if (b && a % b == 0) R1.push_back(a / b);
            if (a && b % a == 0 && a != b) R1.push_back(b / a);
        }
        sort(R1.begin(), R1.end()); R1.erase(unique(R1.begin(), R1.end()), R1.end());
        if (el() > cap) { printf("%s TIMEOUT_R1 %.2f\n", B.id.c_str(), el()); fflush(stdout); continue; }
        // R2 = R0 | R1 | (R0 op R1)
        vector<u64> R2; R2.reserve(R1.size() + (size_t)min<u64>(30000000ULL, (u64)R0.size() * R1.size() * 4));
        R2.insert(R2.end(), R0.begin(), R0.end()); R2.insert(R2.end(), R1.begin(), R1.end());
        for (u64 a : R0) for (u64 b : R1) {
            if (a <= B.limit - b) R2.push_back(a + b);
            if (b > a) R2.push_back(b - a);
            if (a == 0 || b <= B.limit / a) R2.push_back(a * b);
            if (b && a % b == 0) R2.push_back(a / b);
            if (a && b % a == 0 && a != b) R2.push_back(b / a);
        }
        sort(R2.begin(), R2.end()); R2.erase(unique(R2.begin(), R2.end()), R2.end());
        if (el() > cap) { printf("%s TIMEOUT_R2 %.2f R1=%zu R2=%zu\n", B.id.c_str(), el(), R1.size(), R2.size()); fflush(stdout); continue; }
        string status = "NOT_FOUND_LE4";
        unsigned found = 0;
        if (binary_search(R2.begin(), R2.end(), B.target)) { status = "LE2"; found = 2; }
        else if (can3(B.target, B.limit, R0, R1, R2)) { status = "LE3"; found = 3; }
        else {
            vector<u64> cs;
            // (1,2)
            for (u64 u : R1) {
                cands(B.target, u, B.limit, cs);
                for (u64 v : cs) if (binary_search(R2.begin(), R2.end(), v)) {
                    printf("%s FOUND4_12 u=%llu v=%llu\n", B.id.c_str(), u, v);
                    status = "LE4"; found = 4; break;
                }
                if (found) break;
                if ((u & 4095) == 0 && el() > cap) break;
            }
            if (!found && el() <= cap) {
                // (0,3)
                for (u64 a : R0) {
                    cands(B.target, a, B.limit, cs);
                    for (u64 x : cs) if (can3(x, B.limit, R0, R1, R2)) {
                        printf("%s FOUND4_03 a=%llu x=%llu\n", B.id.c_str(), a, x);
                        status = "LE4"; found = 4; break;
                    }
                    if (found) break;
                    if (el() > cap) break;
                }
            }
            if (!found && el() > cap) status = "TIMEOUT";
        }
        printf("%s c=%d R0=%zu R1=%zu R2=%zu status=%s foundcost=%u sec=%.2f\n", B.id.c_str(), B.c, R0.size(), R1.size(), R2.size(), status.c_str(), found, el());
        fflush(stdout);
    }
    return 0;
}
