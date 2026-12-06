/* Role A independent verifier, v4 (fast).
 *
 * Mode "enum": enumerate all common transversals of (L,M) by backtracking that
 *   places one L-symbol per level (the free L-symbol with fewest available
 *   cells). Because L,M are orthogonal, the cells of L-symbol s are indexed by
 *   their M-symbol; for each free s we keep three projections of its set of
 *   still-available cells: rows mask, cols mask, M-symbols mask (bijective
 *   images of the same cell set). Prune when some free L-symbol has no cell,
 *   or some free row / column / M-symbol is not covered by any available cell.
 *   Work can be split over the top-level branches: part p of P takes the
 *   depth-0 branches with index % P == p.
 *     A_verify4 enum L.txt M.txt p P out.txt
 * Mode "xc": read L, M and a transversal list; re-check every line is a common
 *   transversal, check no duplicates, then decide whether 22 pairwise disjoint
 *   transversals exist (exact cover of the 484 cells) by bitset backtracking
 *   that branches on the uncovered cell with fewest live candidates.
 *     A_verify4 xc L.txt M.txt list.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#ifndef N
#define N 22
#endif
#define NC (N*N)
#define MAXT 2000000

static int L[N][N], M[N][N];
/* cell of L-symbol s with M-symbol m: cr[s][m], cc[s][m] */
static int cr[N][N], cc[N][N];
static int colOfL[N][N];  /* colOfL[r][s]: column in row r with L=s */
static int rowOfL[N][N];  /* rowOfL[c][s]: row in column c with L=s */

static void readsq(const char *fn, int S[N][N]) {
    FILE *f = fopen(fn, "r");
    if (!f) { perror(fn); exit(1); }
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++)
        if (fscanf(f, "%d", &S[i][j]) != 1 || S[i][j] < 0 || S[i][j] >= N) { fprintf(stderr, "bad input %s\n", fn); exit(1); }
    int extra; if (fscanf(f, "%d", &extra) == 1) { fprintf(stderr, "extra data in %s\n", fn); exit(1); }
    fclose(f);
}
static int is_latin(int S[N][N]) {
    for (int i = 0; i < N; i++) {
        int rs[N] = {0}, cs[N] = {0};
        for (int j = 0; j < N; j++) { rs[S[i][j]]++; cs[S[j][i]]++; }
        for (int k = 0; k < N; k++) if (rs[k] != 1 || cs[k] != 1) return 0;
    }
    return 1;
}
static void load(const char *fl, const char *fm) {
    readsq(fl, L); readsq(fm, M);
    int pairs[NC] = {0}, orth = 1;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) pairs[L[i][j] * N + M[i][j]]++;
    for (int k = 0; k < NC; k++) if (pairs[k] != 1) orth = 0;
    int a = is_latin(L), b = is_latin(M);
    fprintf(stderr, "latin_L=%d latin_M=%d orthogonal=%d\n", a, b, orth);
    if (!a || !b || !orth) exit(3);
    for (int r = 0; r < N; r++) for (int c = 0; c < N; c++) {
        int s = L[r][c], m = M[r][c];
        cr[s][m] = r; cc[s][m] = c; colOfL[r][s] = c; rowOfL[c][s] = r;
    }
}

/* ---------------- enumeration ---------------- */
typedef struct { uint32_t R[N], C[N], Mm[N]; } State;
static State st[N + 1];
static int cur[N];
static long long enumNodes = 0, nT = 0;
static FILE *fout;
static int part = 0, nparts = 1;

static void enum_rec(int depth, uint32_t freeL, uint32_t freeR, uint32_t freeC, uint32_t freeM) {
    enumNodes++;
    if (depth == N) {
        for (int r = 0; r < N; r++) fprintf(fout, r ? " %d" : "%d", cur[r]);
        fputc('\n', fout);
        nT++;
        return;
    }
    State *S = &st[depth];
    uint32_t orR = 0, orC = 0, orM = 0;
    int best = -1, bestCnt = 99;
    uint32_t f = freeL;
    while (f) {
        int s = __builtin_ctz(f); f &= f - 1;
        int cnt = __builtin_popcount(S->R[s]);
        if (cnt < bestCnt) { bestCnt = cnt; best = s; if (cnt == 0) return; }
        orR |= S->R[s]; orC |= S->C[s]; orM |= S->Mm[s];
    }
    if ((orR & freeR) != freeR || (orC & freeC) != freeC || (orM & freeM) != freeM) return;
    int s = best;
    uint32_t opts = S->Mm[s];
    int idx = 0;
    while (opts) {
        int m = __builtin_ctz(opts); opts &= opts - 1;
        int myidx = idx++;
        if (depth == 0 && (myidx % nparts) != part) continue;
        int r = cr[s][m], c = cc[s][m];
        State *T = &st[depth + 1];
        uint32_t nL = freeL & ~(1u << s);
        uint32_t g = nL;
        while (g) {
            int s2 = __builtin_ctz(g); g &= g - 1;
            uint32_t R = S->R[s2], C = S->C[s2], Mm = S->Mm[s2];
            /* row r used: cell of s2 in row r */
            { int c2 = colOfL[r][s2]; int m2 = M[r][c2]; R &= ~(1u << r); C &= ~(1u << c2); Mm &= ~(1u << m2); }
            /* column c used: cell of s2 in column c */
            { int r2 = rowOfL[c][s2]; int m2 = M[r2][c]; R &= ~(1u << r2); C &= ~(1u << c); Mm &= ~(1u << m2); }
            /* M-symbol m used: cell (s2,m) */
            { R &= ~(1u << cr[s2][m]); C &= ~(1u << cc[s2][m]); Mm &= ~(1u << m); }
            T->R[s2] = R; T->C[s2] = C; T->Mm[s2] = Mm;
        }
        cur[r] = c;
        enum_rec(depth + 1, nL, freeR & ~(1u << r), freeC & ~(1u << c), freeM & ~(1u << m));
        if (depth <= 1) { fprintf(stderr, "progress depth=%d sym=%d m=%d nT=%lld nodes=%lld\n", depth, s, m, nT, enumNodes); fflush(stderr); }
    }
}

static int do_enum(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: enum L M part nparts out\n"); return 1; }
    load(argv[2], argv[3]);
    part = atoi(argv[4]); nparts = atoi(argv[5]);
    fout = fopen(argv[6], "w");
    uint32_t full = (N == 32) ? 0xffffffffu : ((1u << N) - 1);
    for (int s = 0; s < N; s++) { st[0].R[s] = full; st[0].C[s] = full; st[0].Mm[s] = full; }
    enum_rec(0, full, full, full, full);
    fclose(fout);
    printf("part=%d/%d common_transversals=%lld enum_nodes=%lld\n", part, nparts, nT, enumNodes);
    return 0;
}

/* ---------------- exact cover ---------------- */
static int nTr = 0;
static unsigned char (*Tr)[N];
static int W;
static uint64_t *cellSet, *conflict;
static long long xcNodes = 0;
static int solFound = 0, solution[N];
static unsigned char covered[NC];

static void xc_rec(int depth, const uint64_t *A) {
    xcNodes++;
    if (depth == N) { solFound = 1; return; }
    int best = -1, bestCnt = 1 << 30;
    for (int cell = 0; cell < NC; cell++) {
        if (covered[cell]) continue;
        const uint64_t *cs = cellSet + (size_t)cell * W;
        int cnt = 0;
        for (int i = 0; i < W; i++) cnt += __builtin_popcountll(A[i] & cs[i]);
        if (cnt < bestCnt) { bestCnt = cnt; best = cell; if (cnt == 0) break; }
    }
    if (bestCnt == 0) return;
    uint64_t *B = malloc(sizeof(uint64_t) * W);
    const uint64_t *cs = cellSet + (size_t)best * W;
    for (int w = 0; w < W && !solFound; w++) {
        uint64_t bits = A[w] & cs[w];
        while (bits && !solFound) {
            int t = w * 64 + __builtin_ctzll(bits); bits &= bits - 1;
            const uint64_t *cf = conflict + (size_t)t * W;
            for (int i = 0; i < W; i++) B[i] = A[i] & ~cf[i];
            for (int r = 0; r < N; r++) covered[r * N + Tr[t][r]] = 1;
            solution[depth] = t;
            xc_rec(depth + 1, B);
            if (!solFound) for (int r = 0; r < N; r++) covered[r * N + Tr[t][r]] = 0;
        }
    }
    free(B);
}
static int cmp_t(const void *a, const void *b) { return memcmp(a, b, N); }

static int do_xc(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: xc L M list\n"); return 1; }
    load(argv[2], argv[3]);
    FILE *f = fopen(argv[4], "r");
    if (!f) { perror(argv[4]); return 1; }
    Tr = malloc((size_t)MAXT * N);
    int v;
    while (fscanf(f, "%d", &v) == 1) {
        if (nTr >= MAXT) { fprintf(stderr, "too many\n"); return 2; }
        Tr[nTr][0] = (unsigned char)v;
        for (int r = 1; r < N; r++) { if (fscanf(f, "%d", &v) != 1) { fprintf(stderr, "truncated\n"); return 2; } Tr[nTr][r] = (unsigned char)v; }
        nTr++;
    }
    fclose(f);
    for (int t = 0; t < nTr; t++) {
        int uc[N] = {0}, ul[N] = {0}, um[N] = {0};
        for (int r = 0; r < N; r++) { int c = Tr[t][r]; if (c >= N) { printf("BAD col\n"); return 4; } uc[c]++; ul[L[r][c]]++; um[M[r][c]]++; }
        for (int k = 0; k < N; k++) if (uc[k] != 1 || ul[k] != 1 || um[k] != 1) { printf("BAD transversal %d\n", t); return 4; }
    }
    qsort(Tr, nTr, N, cmp_t);
    for (int t = 1; t < nTr; t++) if (!memcmp(Tr[t - 1], Tr[t], N)) { printf("DUPLICATE\n"); return 5; }
    printf("list_ok transversals=%d (all verified common transversals, no duplicates)\n", nTr);
    int cellCnt[NC] = {0};
    for (int t = 0; t < nTr; t++) for (int r = 0; r < N; r++) cellCnt[r * N + Tr[t][r]]++;
    int mn = 1 << 30, mx = 0, zeros = 0;
    for (int k = 0; k < NC; k++) { if (cellCnt[k] < mn) mn = cellCnt[k]; if (cellCnt[k] > mx) mx = cellCnt[k]; if (!cellCnt[k]) zeros++; }
    printf("cell_coverage min=%d max=%d cells_with_zero=%d\n", mn, mx, zeros);
    W = (nTr + 63) / 64; if (!W) W = 1;
    cellSet = calloc((size_t)NC * W, 8);
    conflict = calloc((size_t)(nTr ? nTr : 1) * W, 8);
    for (int t = 0; t < nTr; t++) for (int r = 0; r < N; r++)
        cellSet[(size_t)(r * N + Tr[t][r]) * W + t / 64] |= 1ULL << (t % 64);
    for (int t = 0; t < nTr; t++) for (int r = 0; r < N; r++) {
        const uint64_t *cs = cellSet + (size_t)(r * N + Tr[t][r]) * W;
        for (int i = 0; i < W; i++) conflict[(size_t)t * W + i] |= cs[i];
    }
    uint64_t *A = calloc(W, 8);
    for (int t = 0; t < nTr; t++) A[t / 64] |= 1ULL << (t % 64);
    xc_rec(0, A);
    printf("exact_cover_exists=%s xc_nodes=%lld\n", solFound ? "yes" : "no", xcNodes);
    if (solFound) {
        /* independent check of the found cover */
        int cov[NC] = {0};
        for (int i = 0; i < N; i++) for (int r = 0; r < N; r++) cov[r * N + Tr[solution[i]][r]]++;
        int ok = 1; for (int k = 0; k < NC; k++) if (cov[k] != 1) ok = 0;
        printf("cover_check=%s\n", ok ? "ok" : "FAILED");
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "enum")) return do_enum(argc, argv);
    if (argc >= 2 && !strcmp(argv[1], "xc")) return do_xc(argc, argv);
    fprintf(stderr, "mode enum|xc\n");
    return 1;
}
