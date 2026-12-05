// am5.cpp -- exhaustive search for N x N additive-multiplicative (semi-)magic squares
// for given magic products P (all magic sums S, or a restricted S range).
//
// A "line" is a set of N distinct divisors of P with product P and sum S.
// For every S, the lines with that sum are assembled into all semi-magic squares
// (N disjoint rows + N disjoint columns, each row meets each column in one cell).
// Every semi-magic square is then tested on all N! transversals: a full solution needs
// two transversals T1,T2 with sum S and product P whose relative permutation is an
// involution with exactly (N mod 2) fixed points (then rows/columns can be reordered so
// that T1,T2 become the two main diagonals).
//
// build: g++ -O3 -march=native -pthread -DN=5 -o am5 am5.cpp
// usage:
//   am5 one P [S] [--sratio r] [--dump]         single P (optionally a single S), verbose
//   am5 batch plist.txt outprefix [--threads T] [--block K] [--sratio r] [--allp] [--dumpmin s]
//   am5 lines P S [maxentry]                    print all lines of (S,P), one per row (for cross-checks)
//   am5 pts P S pointsfile                      like "one P S" but only divisors listed in pointsfile may be used
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
#include <array>
#include <string>
#include <algorithm>
#include <thread>
#include <mutex>
#include <atomic>
#include <chrono>
#include <set>
#include <unistd.h>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;

#ifndef N
#define N 5
#endif
static const int M = N - 1;
static const int NN = N * N;
static const unsigned FULLMASK = (1u << M) - 1;

struct Line { u64 S; uint32_t k[N]; };

struct Stats {
    u64 lines = 0, groups = 0, core = 0, pairs = 0, semi = 0;
    u64 score[5] = {0, 0, 0, 0, 0};   // best diagonal score 0..4 (4 = full solution)
    u64 nS = 0, nP = 0, nSP = 0;      // transversal counts summed over semi-magic squares
    u64 nPdiag = 0;                   // squares having a valid involution pair with both products right
    u64 c1 = 0, c2 = 0, c3 = 0, c4 = 0;   // search-depth counters (profiling)
    u64 skipped = 0;                  // P skipped (not factorable by small primes / too many divisors)
    void add(const Stats& o) {
        lines += o.lines; groups += o.groups; core += o.core; pairs += o.pairs; semi += o.semi;
        for (int i = 0; i < 5; i++) score[i] += o.score[i];
        nS += o.nS; nP += o.nP; nSP += o.nSP; nPdiag += o.nPdiag; skipped += o.skipped; c1 += o.c1; c2 += o.c2; c3 += o.c3; c4 += o.c4;
    }
};

// ---------- permutation tables (shared, read-only) ----------
static vector<array<uint8_t, N>> PERMS;
static vector<array<uint8_t, N>> INVOLS;        // involutions with exactly N%2 fixed points
static vector<vector<int>> PAIRIDX;             // PAIRIDX[s1][m] = index of perm s1 o mu_m
static void initPerms() {
    array<uint8_t, N> p; for (int i = 0; i < N; i++) p[i] = i;
    do { PERMS.push_back(p); } while (next_permutation(p.begin(), p.end()));
    for (auto& q : PERMS) {
        bool inv = true; int fix = 0;
        for (int i = 0; i < N; i++) { if (q[q[i]] != i) inv = false; if (q[i] == i) fix++; }
        if (inv && fix == N % 2) INVOLS.push_back(q);
    }
    auto rank = [&](const array<uint8_t, N>& q) { return (int)(lower_bound(PERMS.begin(), PERMS.end(), q) - PERMS.begin()); };
    PAIRIDX.assign(PERMS.size(), vector<int>(INVOLS.size()));
    for (size_t s = 0; s < PERMS.size(); s++) for (size_t m = 0; m < INVOLS.size(); m++) {
        array<uint8_t, N> q; for (int i = 0; i < N; i++) q[i] = PERMS[s][INVOLS[m][i]];
        PAIRIDX[s][m] = rank(q);
    }
}

struct Options {
    double sratio = 0;        // if >0: only S <= sratio * N * P^(1/N)
    u64 Sfix = 0;             // if >0: only this S
    int dumpmin = 0;          // dump squares whose diagonal score >= dumpmin (0..4)
    bool verbose = false;
    size_t cap = 4000000;     // max lines stored at once
    int minlines = 2 * N;     // a semi-magic square needs 2N lines
};

struct Worker {
    Options opt;
    Stats st;
    string out;               // buffered text output (squares)
    string hits;              // full solutions
    // ---- per-P data ----
    u64 P; int np; u64 pr[24]; int ex[24];
    vector<u64> V, PK; vector<uint32_t> CODE, idxOfCode;
    u64 guard; uint32_t Pidx;
    vector<int> subOff, subLen; vector<uint32_t> arena;
    u64 Smin, Smax;
    vector<Line> store;
    vector<uint32_t> hist; vector<uint16_t> win;
    int passMode; uint16_t curWin; bool overflow;
    uint32_t chosen[N];
    const set<u64>* allowed = nullptr;   // optional restriction of usable divisors
    // ---- per-group buffers ----
    vector<uint32_t> locGen, locId; uint32_t ggen = 0;
    vector<uint32_t> uniq;
    vector<array<int, N>> ln, cl;
    vector<int> deg, newId; vector<char> alive;
    vector<u64> val;
    vector<int> incStart, incList, anchorStart, anchorList;
    vector<uint32_t> inRC, cmGen, rmGen, headGen, l0Gen, usedC, colGen, usedR; vector<unsigned> colmask, rowmask;
    vector<int> head, colOf; vector<int> ej, em, enext;
    uint32_t gen2 = 0, gen3 = 0, gen4 = 0, gen5 = 0;
    vector<int> colC[M], rowC[M];
    int G[N][N];
    u64 curS;

    // ---------- factorisation and divisor tables ----------
    bool setupP(u64 P_) {
        P = P_; np = 0; u64 n = P;
        // complete trial division; gives up (P is skipped and counted) only if a cofactor
        // with no prime factor below 2e6 is still composite-sized (never happens for P <= 4e12)
        u64 p = 2;
        for (; p <= 2000000 && p * p <= n; p += (p == 2 ? 1 : 2)) {
            if (n % p == 0) { pr[np] = p; ex[np] = 0; while (n % p == 0) { n /= p; ex[np]++; } np++; if (np >= 23) return false; }
        }
        if (n > 1) { if (p * p <= n) return false; pr[np] = n; ex[np] = 1; np++; }
        u64 tau = 1; int bits = 0; int sh[24], wd[24];
        for (int i = 0; i < np; i++) {
            tau *= (ex[i] + 1); int w = 1; while ((1 << w) <= ex[i]) w++; w++; sh[i] = bits; wd[i] = w; bits += w;
            if (tau > 400000) return false;
        }
        if (bits > 64) return false;
        guard = 0; for (int i = 0; i < np; i++) guard |= 1ULL << (sh[i] + wd[i] - 1);
        size_t T = (size_t)tau;
        vector<u64> v0(T), pk0(T);
        v0[0] = 1; pk0[0] = 0; size_t cnt = 1;       // mixed radix: code = sum e_i * rad_i
        for (int i = 0; i < np; i++) {
            size_t base = cnt; u64 pw = 1;
            for (int e = 1; e <= ex[i]; e++) { pw *= pr[i]; for (size_t j = 0; j < base; j++) { v0[cnt] = v0[j] * pw; pk0[cnt] = pk0[j] + ((u64)e << sh[i]); cnt++; } }
        }
        vector<uint32_t> ord(T); for (size_t i = 0; i < T; i++) ord[i] = (uint32_t)i;
        sort(ord.begin(), ord.end(), [&](uint32_t a, uint32_t b) { return v0[a] < v0[b]; });
        V.resize(T); PK.resize(T); CODE.resize(T); idxOfCode.resize(T);
        for (size_t k = 0; k < T; k++) { V[k] = v0[ord[k]]; PK[k] = pk0[ord[k]]; CODE[k] = ord[k]; idxOfCode[ord[k]] = (uint32_t)k; }
        Pidx = (uint32_t)(T - 1);
        subOff.assign(T, -1); subLen.assign(T, 0); arena.clear();
        if (locGen.size() < T) { locGen.assign(T, 0); locId.assign(T, 0); ggen = 0; }
        return true;
    }
    inline bool divides(uint32_t d, uint32_t R) const { return ((((PK[R] | guard) - PK[d]) & guard) == guard); }
    inline uint32_t quot(uint32_t R, uint32_t d) const { return idxOfCode[CODE[R] - CODE[d]]; }
    // divisors d of R with d*d < R, ascending
    inline void sub(uint32_t R, const uint32_t*& ptr, int& len) {
        if (subOff[R] < 0) {
            subOff[R] = (int)arena.size(); u64 r = V[R]; int c = 0;
            for (uint32_t d = 0; d < R; d++) {
                u64 x = V[d]; if (x >= 4294967296ULL || x * x >= r) break;
                if (allowed && !allowed->count(x)) continue;
                if (divides(d, R)) { arena.push_back(d); c++; }
            }
            subLen[R] = c;
        }
        ptr = arena.data() + subOff[R]; len = subLen[R];
    }
    static inline bool powGE(u64 x, int k, u64 R) {   // x^k >= R ?
        u64 p = 1;
        for (int i = 0; i < k; i++) { if (p > R / x) return true; p *= x; }
        return p >= R;
    }
    inline void emit(u64 S) {
        if (S < Smin || S > Smax) return;
        if (passMode == 0) {
            st.lines++;
            if (overflow) { hist[S & (hist.size() - 1)]++; return; }
            if (store.size() >= opt.cap) {      // switch to histogram mode
                overflow = true; hist.assign(1u << 22, 0);
                for (auto& l : store) hist[l.S & (hist.size() - 1)]++;
                store.clear(); hist[S & (hist.size() - 1)]++; return;
            }
            Line l; l.S = S; memcpy(l.k, chosen, sizeof(chosen)); store.push_back(l);
        } else {
            if (win[S & (hist.size() - 1)] != curWin) return;
            Line l; l.S = S; memcpy(l.k, chosen, sizeof(chosen)); store.push_back(l);
        }
    }
    void rec(int depth, uint32_t R, int lowIdx, u64 sum) {
        int rem = N - depth; const uint32_t* ptr; int len; sub(R, ptr, len);
        int lo = (int)(upper_bound(ptr, ptr + len, (uint32_t)lowIdx) - ptr);
        if (lowIdx < 0) lo = 0;
        u64 r = V[R];
        if (rem > 2) {   // valid range: x^rem < r (monotone), found by binary search
            int a = lo, b = len;
            while (a < b) { int mid = (a + b) / 2; if (powGE(V[ptr[mid]], rem, r)) b = mid; else a = mid + 1; }
            len = a;
        }
        if (Smax != ~0ULL) {
            // f(x) = x + (rem-1)*(r/x)^(1/(rem-1)) is decreasing for x^rem < r; need sum + f(x) <= Smax
            if (sum >= Smax) return;
            long double B = (long double)(Smax - sum) + 1.0L;
            int a = lo, b = len;
            while (a < b) {
                int mid = (a + b) / 2; long double x = (long double)V[ptr[mid]];
                long double f = (rem == 2) ? x + (long double)r / x : x + (rem - 1) * powl((long double)r / x, 1.0L / (rem - 1));
                if (f <= B) b = mid; else a = mid + 1;
            }
            lo = a;
        }
        if (rem == 2) {
            for (int i = lo; i < len; i++) {
                uint32_t d = ptr[i]; uint32_t e = quot(R, d);
                if (allowed && !allowed->count(V[e])) continue;
                chosen[N - 2] = d; chosen[N - 1] = e; emit(sum + V[d] + V[e]);
            }
            return;
        }
        for (int i = lo; i < len; i++) {
            uint32_t x = ptr[i];
            chosen[depth] = x;
            rec(depth + 1, quot(R, x), (int)x, sum + V[x]);
            ptr = arena.data() + subOff[R];   // arena may have been reallocated
        }
    }
    void enumerate() { rec(0, Pidx, -1, 0); }

    // ---------- transversal analysis of one semi-magic square ----------
    void analyze() {
        st.semi++;
        static thread_local vector<uint8_t> fl; fl.resize(PERMS.size());
        u64 g[N][N]; for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) g[i][j] = val[G[i][j]];
        int nS = 0, nP = 0, nSP = 0;
        for (size_t s = 0; s < PERMS.size(); s++) {
            const auto& p = PERMS[s]; u64 sum = 0; for (int i = 0; i < N; i++) sum += g[i][p[i]];
            uint8_t f = (sum == curS) ? 1 : 0;
            u64 q = P; bool ok = true;
            for (int i = 0; i < N; i++) { u64 x = g[i][p[i]]; if (q % x) { ok = false; break; } q /= x; }
            if (ok && q == 1) f |= 2;
            fl[s] = f; nS += f & 1; nP += (f >> 1) & 1; nSP += (f == 3);
        }
        st.nS += nS; st.nP += nP; st.nSP += nSP;
        int best = -1, bs = 0, bm = 0; bool pd = false;
        for (size_t s = 0; s < PERMS.size(); s++) for (size_t m = 0; m < INVOLS.size(); m++) {
            int t = PAIRIDX[s][m]; int sc = __builtin_popcount(fl[s]) + __builtin_popcount(fl[t]);
            if ((fl[s] & 2) && (fl[t] & 2)) pd = true;
            if (sc > best) { best = sc; bs = (int)s; bm = (int)m; }
        }
        st.score[best]++; if (pd) st.nPdiag++;
        if (best >= opt.dumpmin || best == 4) {
            // arrange: rho = (x, y, .., f, .., y', x'), kappa(a) = sigma1(rho(a))
            const auto& mu = INVOLS[bm]; const auto& s1 = PERMS[bs];
            int rho[N]; int a = 0, b = N - 1; bool used[N] = {false};
            for (int i = 0; i < N; i++) { if (used[i]) continue; if (mu[i] == i) { rho[N / 2] = i; used[i] = true; } else { rho[a++] = i; rho[b--] = mu[i]; used[i] = used[mu[i]] = true; } }
            char buf[64]; string line = "SQ N=" + to_string(N) + " S=" + to_string(curS) + " P=" + to_string(P) + " diag=" + to_string(best)
                + " nS=" + to_string(nS) + " nP=" + to_string(nP) + " nSP=" + to_string(nSP) + " pd=" + to_string((int)pd) + " :";
            for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) { snprintf(buf, sizeof buf, " %llu", g[rho[i]][s1[rho[j]]]); line += buf; }
            line += "\n"; out += line;
            if (best == 4) { hits += line; fprintf(stderr, "FULL-CANDIDATE %s", line.c_str()); FILE* f = fopen("HIT_am5.txt", "a"); if (f) { fputs(line.c_str(), f); fflush(f); fsync(fileno(f)); fclose(f); } }
        }
    }

    // ---------- assembly for one (R1, C1) anchor pair ----------
    int sel[M]; int rowSel[M]; int l0pt[M];
    void rowsRec(int i) {
        if (i == M) {
            for (int a = 1; a < M; a++) { int l = rowSel[a]; for (int t = 0; t < N; t++) { int q = cl[l][t]; if (q != G[a + 1][0]) G[a + 1][colOf[q] + 1] = q; } }
            analyze(); return;
        }
        int ci = G[i + 1][0];
        for (int l : rowC[i]) {
            unsigned mask = 0; bool ok = true;
            for (int t = 0; t < N && ok; t++) { int q = cl[l][t]; if (q == ci) continue; if (colGen[q] != gen4 || usedR[q] == gen5) ok = false; else mask |= 1u << colOf[q]; }
            if (!ok || mask != FULLMASK) continue;
            for (int t = 0; t < N; t++) { int q = cl[l][t]; if (q != ci) usedR[q] = gen5; }
            rowSel[i] = l; rowsRec(i + 1);
            for (int t = 0; t < N; t++) { int q = cl[l][t]; if (q != ci) usedR[q] = 0; }
        }
    }
    uint32_t genC = 0;
    vector<char> lAlive; vector<uint32_t> lineGen; vector<int> lineJ;
    void colsRec(int t, unsigned usedJ) {
        st.c2++;
        if (t == M) {
            st.c3++; gen4++; gen5++;
            for (int j = 0; j < M; j++) { int m = sel[j]; int rj = G[0][j + 1]; for (int u = 0; u < N; u++) { int q = cl[m][u]; if (q != rj) { colGen[q] = gen4; colOf[q] = j; } } }
            for (int u = 0; u < M; u++) { int q = l0pt[u]; G[1][colOf[q] + 1] = q; usedR[q] = gen5; }
            rowsRec(1); return;
        }
        int q = l0pt[t];
        for (int a = incStart[q]; a < incStart[q + 1]; a++) {
            int m = incList[a]; if (lineGen[m] != gen2) continue;
            int j = lineJ[m]; if (usedJ >> j & 1) continue; bool ok = true;
            int rj = r1pt[j + 1]; unsigned rm = 0;   // the other rows must be able to cross this column
            for (int u = 0; u < N && ok; u++) { int x = cl[m][u]; if (x == q || x == rj) continue; if (l0Gen[x] == gen3 || usedC[x] == gen3 || headGen[x] != genC) ok = false; else rm |= rowmask[x]; }
            if (!ok || (rm | 1u) != FULLMASK) continue;
            for (int u = 0; u < N; u++) usedC[cl[m][u]] = gen3;
            sel[j] = m; colsRec(t + 1, usedJ | 1u << j);
            for (int u = 0; u < N; u++) usedC[cl[m][u]] = 0;
        }
    }
    // Structures that depend on R1 only: column candidates through each r_j = alive lines
    // meeting R1 only in r_j; lineJ[m] = j and colmask[q] = set of j reachable from point q.
    // R1 is stored with the pivot point first (r1pt). With testOnly: only report whether
    // every r_j has at least one candidate.
    int r1pt[N], c1pt[N];
    bool buildR1(int R1, int v, bool testOnly) {
        gen2++;
        { int u = 1; for (int t = 0; t < N; t++) { int q = cl[R1][t]; inRC[q] = gen2; if (q == v) r1pt[0] = q; else r1pt[u++] = q; } }
        for (int j = 0; j < M; j++) {
            int rj = r1pt[j + 1]; int cnt = 0;
            for (int a = incStart[rj]; a < incStart[rj + 1]; a++) {
                int m = incList[a]; if (!lAlive[m]) continue; bool ok = true;
                for (int t = 0; t < N; t++) { int q = cl[m][t]; if (q != rj && inRC[q] == gen2) { ok = false; break; } }
                if (!ok) continue;
                cnt++; if (testOnly) break;
                lineGen[m] = gen2; lineJ[m] = j;
                for (int t = 0; t < N; t++) { int q = cl[m][t]; if (q == rj) continue;
                    if (cmGen[q] != gen2) { cmGen[q] = gen2; colmask[q] = 0; } colmask[q] |= 1u << j; }
            }
            if (!cnt) return false;
        }
        return true;
    }
    void tryPair(int R1, int C1, int v) {   // buildR1(R1, v, false) must be current
        st.pairs++; genC++;
        { int u = 1; for (int t = 0; t < N; t++) { int q = cl[C1][t]; rmGen[q] = genC; if (q == v) c1pt[0] = q; else c1pt[u++] = q; } }
        G[0][0] = v; for (int j = 0; j < M; j++) { G[0][j + 1] = r1pt[j + 1]; G[j + 1][0] = c1pt[j + 1]; }
        for (int i = 0; i < M; i++) {
            rowC[i].clear(); int ci = G[i + 1][0];
            for (int a = incStart[ci]; a < incStart[ci + 1]; a++) {
                int m = incList[a]; if (!lAlive[m]) continue; bool ok = true; unsigned mask = 0;
                for (int t = 0; t < N; t++) { int q = cl[m][t]; if (q == ci) continue; if (rmGen[q] == genC || inRC[q] == gen2 || cmGen[q] != gen2) { ok = false; break; } mask |= colmask[q]; }
                if (!ok || mask != FULLMASK) continue;
                rowC[i].push_back(m);
            }
            if (rowC[i].empty()) return;
        }
        st.c4++;
        // rowmask[q] = set of rows i that have a candidate through q (points off C1 only)
        for (int i = 0; i < M; i++) { int ci = G[i + 1][0]; for (int m : rowC[i]) for (int t = 0; t < N; t++) { int q = cl[m][t]; if (q == ci) continue; if (headGen[q] != genC) { headGen[q] = genC; rowmask[q] = 0; } rowmask[q] |= 1u << i; } }
        for (int l0 : rowC[0]) {
            st.c1++; gen3++; int u = 0; int c0 = G[1][0];
            for (int t = 0; t < N; t++) { int q = cl[l0][t]; l0Gen[q] = gen3; if (q != c0) l0pt[u++] = q; }
            rowSel[0] = l0;
            colsRec(0, 0);
        }
    }

    double tEnum = 0, tSort = 0, tGroup = 0, tPeel = 0;
    static double clk() { return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
    // ---------- one group of lines with common sum S ----------
    void processGroup(const Line* g, int L, u64 S) {
        st.groups++; curS = S; double tg0 = clk();
        ggen++; uniq.clear();
        for (int l = 0; l < L; l++) for (int t = 0; t < N; t++) { uint32_t k = g[l].k[t]; if (locGen[k] != ggen) { locGen[k] = ggen; uniq.push_back(k); } }
        if ((int)uniq.size() < NN) return;
        sort(uniq.begin(), uniq.end());
        for (size_t i = 0; i < uniq.size(); i++) locId[uniq[i]] = (uint32_t)i;
        int Vn = (int)uniq.size();
        ln.resize(L); deg.assign(Vn, 0); alive.assign(L, 1);
        for (int l = 0; l < L; l++) for (int t = 0; t < N; t++) { ln[l][t] = locId[g[l].k[t]]; deg[ln[l][t]]++; }
        // Iterated pruning of lines that cannot belong to any semi-magic square:
        //  (a) every point of the line lies on >= 2 surviving lines;
        //  (b) through every point of the line there is another surviving line meeting it only there.
        incStart.assign(Vn + 1, 0);
        for (int l = 0; l < L; l++) for (int t = 0; t < N; t++) incStart[ln[l][t] + 1]++;
        for (int p = 0; p < Vn; p++) incStart[p + 1] += incStart[p];
        incList.assign(incStart[Vn], 0); { vector<int> pos(incStart.begin(), incStart.end() - 1);
            for (int l = 0; l < L; l++) for (int t = 0; t < N; t++) incList[pos[ln[l][t]]++] = l; }
        if ((int)inRC.size() < Vn) inRC.resize(Vn);
        fill(inRC.begin(), inRC.begin() + Vn, 0); uint32_t pg = 0;
        int aliveL = L; bool ch = true;
        while (ch) {
            ch = false;
            for (int l = 0; l < L; l++) if (alive[l]) {
                bool bad = false; for (int t = 0; t < N; t++) if (deg[ln[l][t]] < 2) { bad = true; break; }
                if (!bad) {
                    pg++; for (int t = 0; t < N; t++) inRC[ln[l][t]] = pg;
                    for (int t = 0; t < N && !bad; t++) {
                        int p = ln[l][t]; bool found = false;
                        for (int a = incStart[p]; a < incStart[p + 1] && !found; a++) {
                            int m = incList[a]; if (m == l || !alive[m]) continue; int c = 0;
                            for (int u = 0; u < N; u++) c += (inRC[ln[m][u]] == pg);
                            if (c == 1) found = true;
                        }
                        if (!found) bad = true;
                    }
                }
                if (bad) { alive[l] = 0; aliveL--; ch = true; for (int t = 0; t < N; t++) deg[ln[l][t]]--; }
            }
            if (aliveL < 2 * N) return;
        }
        tPeel += clk() - tg0;
        newId.assign(Vn, -1); int V2 = 0;
        for (int p = 0; p < Vn; p++) if (deg[p] > 0) newId[p] = V2++;
        if (V2 < NN) return;
        st.core++;
        val.assign(V2, 0);
        for (int p = 0; p < Vn; p++) if (newId[p] >= 0) val[newId[p]] = V[uniq[p]];
        cl.clear();
        for (int l = 0; l < L; l++) if (alive[l]) { array<int, N> a; for (int t = 0; t < N; t++) a[t] = newId[ln[l][t]]; cl.push_back(a); }
        int Ln = (int)cl.size();
        incStart.assign(V2 + 1, 0);
        for (int l = 0; l < Ln; l++) for (int t = 0; t < N; t++) incStart[cl[l][t] + 1]++;
        for (int p = 0; p < V2; p++) incStart[p + 1] += incStart[p];
        incList.assign(incStart[V2], 0); { vector<int> pos(incStart.begin(), incStart.end() - 1);
            for (int l = 0; l < Ln; l++) for (int t = 0; t < N; t++) incList[pos[cl[l][t]]++] = l; }
        auto fit = [&](vector<uint32_t>& a) { if ((int)a.size() < V2) a.resize(V2); fill(a.begin(), a.begin() + V2, 0); };
        fit(inRC); fit(cmGen); fit(rmGen); fit(l0Gen); fit(usedC); fit(colGen); fit(usedR); fit(headGen);
        if ((int)colmask.size() < V2) { colmask.resize(V2); colOf.resize(V2); rowmask.resize(V2); }
        lAlive.assign(Ln, 1); lineGen.assign(Ln, 0); if ((int)lineJ.size() < Ln) lineJ.resize(Ln);
        gen2 = gen3 = gen4 = gen5 = 0; genC = 0;
        // Pivot elimination: repeatedly take the point of smallest remaining degree, find every
        // semi-magic square through it that uses only surviving lines, then delete its lines.
        // Each square is found exactly once (when its first eliminated point is the pivot).
        vector<int>& d2 = deg; d2.assign(V2, 0);
        for (int l = 0; l < Ln; l++) for (int t = 0; t < N; t++) d2[cl[l][t]]++;
        int aliveN = Ln; vector<int> vl, stack; int maxd = 0;
        for (int p = 0; p < V2; p++) maxd = max(maxd, d2[p]);
        vector<vector<int>> bucket(maxd + 1);
        for (int p = 0; p < V2; p++) if (d2[p] >= 2) bucket[d2[p]].push_back(p);
        auto kill = [&](int l) { lAlive[l] = 0; aliveN--; for (int t = 0; t < N; t++) { int q = cl[l][t]; int d = --d2[q]; if (d == 1) stack.push_back(q); else if (d >= 2) bucket[d].push_back(q); } };
        for (int p = 0; p < V2; p++) if (d2[p] == 1) stack.push_back(p);
        while (true) {
            while (!stack.empty()) {       // cascade: a point on a single line makes that line useless
                int q = stack.back(); stack.pop_back(); if (d2[q] != 1) continue;
                for (int a = incStart[q]; a < incStart[q + 1]; a++) if (lAlive[incList[a]]) { kill(incList[a]); break; }
            }
            if (aliveN < 2 * N) break;
            int v = -1;   // point of smallest remaining degree >= 2 (lazy bucket queue)
            for (int d = 2; d <= maxd && v < 0; d++) while (!bucket[d].empty()) { int p = bucket[d].back(); bucket[d].pop_back(); if (d2[p] == d) { v = p; break; } }
            if (v < 0) break;
            vl.clear();
            for (int a = incStart[v]; a < incStart[v + 1]; a++) { int x = incList[a]; if (lAlive[x] && buildR1(x, v, true)) vl.push_back(x); }
            for (size_t xi = 0; xi + 1 < vl.size(); xi++) {
                int x = vl[xi]; buildR1(x, v, false);
                for (size_t yi = xi + 1; yi < vl.size(); yi++) {
                    int y = vl[yi]; int c = 0;
                    for (int t = 0; t < N; t++) c += (inRC[cl[y][t]] == gen2);
                    if (c == 1) tryPair(x, y, v);
                }
            }
            for (int a = incStart[v]; a < incStart[v + 1]; a++) if (lAlive[incList[a]]) kill(incList[a]);
        }
    }
    void processStore() {
        double t0 = clk();
        sort(store.begin(), store.end(), [](const Line& a, const Line& b) { return a.S < b.S; });
        double t1 = clk(); tSort += t1 - t0;
        struct Tm { double& acc; double t; ~Tm() { acc += clk() - t; } } tm{tGroup, t1};
        size_t i = 0, n = store.size();
        while (i < n) {
            size_t j = i; while (j < n && store[j].S == store[i].S) j++;
            if ((int)(j - i) >= opt.minlines) {
                if (opt.verbose && opt.Sfix) printf("S=%llu lines=%zu\n", (u64)store[i].S, j - i);
                processGroup(&store[i], (int)(j - i), store[i].S);
            }
            i = j;
        }
    }
    // returns false if P was skipped
    bool runP(u64 P_) {
        if (!setupP(P_)) { st.skipped++; return false; }
        if ((int)V.size() < NN) return true;
        Smin = 0; Smax = ~0ULL;
        if (opt.Sfix) { Smin = Smax = opt.Sfix; }
        else if (opt.sratio > 0) { Smax = (u64)floor(opt.sratio * N * pow((double)P, 1.0 / N)); }
        store.clear(); passMode = 0; overflow = false;
        { double t0 = clk(); enumerate(); tEnum += clk() - t0; }
        if (!overflow) { processStore(); return true; }
        // histogram mode: split candidate buckets into windows of at most cap lines
        size_t H = hist.size(); win.assign(H, 0xFFFF); uint16_t w = 0; u64 acc = 0; bool any = false;
        for (size_t b = 0; b < H; b++) if ((int)hist[b] >= opt.minlines) {
            if (acc + hist[b] > opt.cap && acc > 0) { w++; acc = 0; }
            win[b] = w; acc += hist[b]; any = true;
        }
        if (!any) return true;
        passMode = 1;
        for (uint16_t cw = 0; cw <= w; cw++) { curWin = cw; store.clear(); enumerate(); processStore(); }
        return true;
    }
};

static double now() { return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
static string statLine(const Stats& s) {
    char b[512];
    snprintf(b, sizeof b, "lines=%llu groups=%llu core=%llu pairs=%llu semi=%llu d0=%llu d1=%llu d2=%llu d3=%llu d4=%llu nS=%llu nP=%llu nSP=%llu pd=%llu skipped=%llu prof=%llu/%llu/%llu/%llu",
        s.lines, s.groups, s.core, s.pairs, s.semi, s.score[0], s.score[1], s.score[2], s.score[3], s.score[4], s.nS, s.nP, s.nSP, s.nPdiag, s.skipped, s.c4, s.c1, s.c2, s.c3);
    return b;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: see header of am5.cpp\n"); return 1; }
    initPerms();
    string mode = argv[1];
    Options opt; int threads = 1; int block = 1; bool allp = false;
    vector<string> pos;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a == "--sratio") opt.sratio = atof(argv[++i]);
        else if (a == "--threads") threads = atoi(argv[++i]);
        else if (a == "--block") block = atoi(argv[++i]);
        else if (a == "--dumpmin") opt.dumpmin = atoi(argv[++i]);
        else if (a == "--cap") opt.cap = (size_t)atoll(argv[++i]);
        else if (a == "--minlines") opt.minlines = atoi(argv[++i]);
        else if (a == "--allp") allp = true;
        else pos.push_back(a);
    }
    if (mode == "one" || mode == "pts") {
        Worker w; w.opt = opt; w.opt.verbose = true;
        u64 P = strtoull(pos[0].c_str(), 0, 10);
        if (pos.size() > 1) w.opt.Sfix = strtoull(pos[1].c_str(), 0, 10);
        set<u64> allowed;
        if (mode == "pts") { FILE* f = fopen(pos[2].c_str(), "r"); u64 x; while (f && fscanf(f, "%llu", &x) == 1) allowed.insert(x); if (f) fclose(f); w.allowed = &allowed; printf("allowed points: %zu\n", allowed.size()); }
        double t0 = now(); bool ok = w.runP(P);
        printf("%s", w.out.c_str());
        printf("P=%llu ok=%d tau=%zu %s sec=%.3f (enum %.3f sort %.3f groups %.3f of which peel %.3f)\n", P, (int)ok, w.V.size(), statLine(w.st).c_str(), now() - t0, w.tEnum, w.tSort, w.tGroup, w.tPeel);
        return 0;
    }
    if (mode == "lines") {
        Worker w; w.opt = opt; u64 P = strtoull(pos[0].c_str(), 0, 10); w.opt.Sfix = strtoull(pos[1].c_str(), 0, 10);
        u64 maxe = pos.size() > 2 ? strtoull(pos[2].c_str(), 0, 10) : ~0ULL;
        if (!w.setupP(P)) return 2; w.Smin = w.Smax = w.opt.Sfix; w.passMode = 0; w.overflow = false; w.enumerate();
        for (auto& l : w.store) { if (w.V[l.k[N - 1]] > maxe) continue; for (int t = 0; t < N; t++) printf("%llu%c", w.V[l.k[t]], t == N - 1 ? '\n' : ' '); }
        return 0;
    }
    if (mode == "batch") {
        // plist: one P per line. Outputs: <out>.blocks.tsv (checkpoint), <out>.P.tsv, <out>.squares.txt, <out>.hits.txt
        string plist = pos[0], outp = pos[1];
        vector<u64> Ps; { FILE* f = fopen(plist.c_str(), "r"); if (!f) { fprintf(stderr, "cannot open %s\n", plist.c_str()); return 2; } u64 x; while (fscanf(f, "%llu", &x) == 1) Ps.push_back(x); fclose(f); }
        size_t nb = (Ps.size() + block - 1) / block;
        vector<char> done(nb, 0); size_t ndone = 0;
        { FILE* f = fopen((outp + ".blocks.tsv").c_str(), "r"); if (f) { char buf[1024]; while (fgets(buf, sizeof buf, f)) { size_t b; u64 p0; if (sscanf(buf, "BLOCK %zu %llu", &b, &p0) == 2 && b < nb && Ps[b * block] == p0 && !done[b]) { done[b] = 1; ndone++; } } fclose(f); } }
        fprintf(stderr, "plist=%zu P, blocks=%zu, already done=%zu, threads=%d\n", Ps.size(), nb, ndone, threads);
        FILE* fb = fopen((outp + ".blocks.tsv").c_str(), "a"); FILE* fp = fopen((outp + ".P.tsv").c_str(), "a");
        FILE* fs = fopen((outp + ".squares.txt").c_str(), "a"); FILE* fh = fopen((outp + ".hits.txt").c_str(), "a");
        if (!fb || !fp || !fs || !fh) { fprintf(stderr, "cannot open outputs\n"); return 2; }
        atomic<size_t> next(0); mutex mu; Stats total; double t0 = now(); atomic<bool> stop(false); size_t newdone = 0;
        string stopfile = outp + ".stop";
        auto work = [&]() {
            Worker w; w.opt = opt;
            while (!stop) {
                size_t b = next++; if (b >= nb) break; if (done[b]) continue;
                if (access(stopfile.c_str(), F_OK) == 0) { stop = true; break; }
                double tb = now(); Stats bs; string pl; w.out.clear(); w.hits.clear();
                size_t lo = b * block, hi = min(Ps.size(), lo + block);
                for (size_t i = lo; i < hi; i++) {
                    w.st = Stats(); double tp = now(); w.runP(Ps[i]);
                    if (allp || w.st.semi > 0) { char buf[64]; snprintf(buf, sizeof buf, "P %llu sec=%.3f ", Ps[i], now() - tp); pl += buf; pl += statLine(w.st); pl += "\n"; }
                    bs.add(w.st);
                }
                lock_guard<mutex> lk(mu);
                if (!w.hits.empty()) { fputs(w.hits.c_str(), fh); fflush(fh); fsync(fileno(fh)); }
                if (!w.out.empty()) { fputs(w.out.c_str(), fs); fflush(fs); }
                if (!pl.empty()) { fputs(pl.c_str(), fp); fflush(fp); }
                fprintf(fb, "BLOCK %zu %llu %llu n=%zu sec=%.3f %s\n", b, Ps[lo], Ps[hi - 1], hi - lo, now() - tb, statLine(bs).c_str()); fflush(fb);
                total.add(bs); newdone++;
                if (newdone % 50 == 0 || now() - tb > 30) fprintf(stderr, "[%.0fs] blocks %zu/%zu  %s\n", now() - t0, ndone + newdone, nb, statLine(total).c_str());
            }
        };
        vector<thread> th; for (int i = 0; i < threads; i++) th.emplace_back(work);
        for (auto& t : th) t.join();
        fprintf(stderr, "END elapsed=%.1fs newblocks=%zu stopped=%d %s\n", now() - t0, newdone, (int)stop.load(), statLine(total).c_str());
        printf("END elapsed=%.1fs newblocks=%zu done=%zu/%zu stopped=%d %s\n", now() - t0, newdone, ndone + newdone, nb, (int)stop.load(), statLine(total).c_str());
        fclose(fb); fclose(fp); fclose(fs); fclose(fh);
        return 0;
    }
    fprintf(stderr, "unknown mode\n"); return 1;
}
