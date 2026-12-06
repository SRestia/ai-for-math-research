/* Role A independent verifier.
 * 1) check L, M are Latin squares of order 22 and orthogonal
 * 2) enumerate common transversals by backtracking over L-symbols 0..21
 *    (for symbol s pick a cell (r,c) with L[r][c]=s, r,c unused, M[r][c] unused)
 * 3) decide exact cover of all 484 cells by disjoint common transversals,
 *    bitset backtracking branching on uncovered cell with fewest live candidates.
 * Usage: A_verify L.txt M.txt out_list.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#ifndef N
#define N 22
#endif
#define NC (N*N)
#define MAXT 200000

static int L[N][N], M[N][N];
static int cellsBySym[N][N][2]; /* for L symbol s: list of N cells (r,c) */
static int nT = 0;
static unsigned char (*T)[N]; /* T[t][r] = column in row r */
static long long enumNodes = 0;

static int cur[N];

/* v2: same search as v1 (each level places one L-symbol, the unused L-symbol
 * with fewest available cells; forward checks on rows, columns, M-symbols),
 * but state kept as per-row bitmasks of still-available columns. */
static unsigned colL[N][N], colM[N][N]; /* colL[r][s] = bit of the column in row r holding L-symbol s */

/* v3 addition: Hall/perfect-matching pruning. The remaining free cells must
 * contain a partial transversal covering all free rows, columns, L- and
 * M-symbols; hence for each of the 6 pairs of coordinates the bipartite graph
 * induced by available cells must have a perfect matching between the free
 * items of the two sides. (Necessary condition only, so no transversal lost.) */
static unsigned bAdj[N]; static int bMatch[N]; static unsigned bVis;
static int b_try(int u) {
    unsigned cand = bAdj[u] & ~bVis;
    while (cand) {
        int v = __builtin_ctz(cand); cand &= cand - 1;
        bVis |= 1u << v;
        if (bMatch[v] < 0 || b_try(bMatch[v])) { bMatch[v] = u; return 1; }
    }
    return 0;
}
/* adj[u] for u in freeU: mask over v; returns 1 if all free u can be matched */
static int has_pm(const unsigned *adj, unsigned freeU) {
    for (int i = 0; i < N; i++) { bAdj[i] = adj[i]; bMatch[i] = -1; }
    unsigned f = freeU;
    while (f) {
        int u = __builtin_ctz(f); f &= f - 1;
        bVis = 0;
        if (!b_try(u)) return 0;
    }
    return 1;
}
static int hall_ok(const unsigned *av, unsigned freeRows, unsigned freeCols, unsigned freeL) {
    /* coordinates of cell: 0=row 1=col 2=L 3=M */
    unsigned adj[6][N];
    memset(adj, 0, sizeof adj);
    for (int r = 0; r < N; r++) {
        unsigned a = av[r];
        while (a) {
            int c = __builtin_ctz(a); a &= a - 1;
            int s = L[r][c], m = M[r][c];
            adj[0][r] |= 1u << c;  /* row-col */
            adj[1][r] |= 1u << s;  /* row-L */
            adj[2][r] |= 1u << m;  /* row-M */
            adj[3][c] |= 1u << s;  /* col-L */
            adj[4][c] |= 1u << m;  /* col-M */
            adj[5][s] |= 1u << m;  /* L-M */
        }
    }
    /* all four free sets have equal size; the right side's adjacency only
       ever contains free items since av excludes used cols/L/M */
    if (!has_pm(adj[0], freeRows)) return 0;
    if (!has_pm(adj[1], freeRows)) return 0;
    if (!has_pm(adj[2], freeRows)) return 0;
    if (!has_pm(adj[3], freeCols)) return 0;
    if (!has_pm(adj[4], freeCols)) return 0;
    if (!has_pm(adj[5], freeL)) return 0;
    return 1;
}
static void enum_rec2(int depth, const unsigned *av, unsigned freeRows, unsigned freeCols, unsigned freeL, unsigned freeM) {
    enumNodes++;
    if (depth == N) {
        if (nT >= MAXT) { fprintf(stderr, "too many\n"); exit(2); }
        for (int r = 0; r < N; r++) T[nT][r] = (unsigned char)cur[r];
        nT++;
        return;
    }
    unsigned orc = 0;
    for (int r = 0; r < N; r++) if (freeRows >> r & 1) { if (!av[r]) return; orc |= av[r]; }
    if ((orc & freeCols) != freeCols) return;
    int best = -1, bestCnt = 1 << 30;
    for (int s = 0; s < N; s++) if (freeL >> s & 1) {
        int cnt = 0;
        for (int r = 0; r < N; r++) if (av[r] & colL[r][s]) cnt++;
        if (cnt < bestCnt) { bestCnt = cnt; best = s; }
    }
    if (bestCnt == 0) return;
    unsigned seenM = 0;
    for (int r = 0; r < N; r++) if (av[r]) for (int m = 0; m < N; m++) if (av[r] & colM[r][m]) seenM |= 1u << m;
    if ((seenM & freeM) != freeM) return;
    if (!hall_ok(av, freeRows, freeCols, freeL)) return;
    int s = best;
    unsigned nav[N];
    for (int r = 0; r < N; r++) {
        if (!(av[r] & colL[r][s])) continue;
        int c = __builtin_ctz(colL[r][s]); int m = M[r][c];
        for (int r2 = 0; r2 < N; r2++)
            nav[r2] = (r2 == r) ? 0u : (av[r2] & ~(1u << c) & ~colL[r2][s] & ~colM[r2][m]);
        cur[r] = c;
        enum_rec2(depth + 1, nav, freeRows & ~(1u << r), freeCols & ~(1u << c), freeL & ~(1u << s), freeM & ~(1u << m));
        if (depth <= 1) { fprintf(stderr, "progress depth=%d sym=%d row=%d nT=%d nodes=%lld\n", depth, s, r, nT, enumNodes); fflush(stderr); }
    }
}
static void enum_rec(int depth) {
    (void)depth;
    unsigned full = (1u << N) - 1, av[N];
    for (int r = 0; r < N; r++) for (int c = 0; c < N; c++) { colL[r][L[r][c]] = 1u << c; colM[r][M[r][c]] = 1u << c; }
    for (int r = 0; r < N; r++) av[r] = full;
    enum_rec2(0, av, full, full, full, full);
}

/* ---- exact cover with bitsets ---- */
static int W;               /* words per transversal bitset */
static uint64_t *cellSet;   /* cellSet[cell*W ..] : transversals containing cell */
static uint64_t *conflict;  /* conflict[t*W ..] : transversals sharing a cell with t (incl t) */
static long long xcNodes = 0;
static int solFound = 0;
static int solution[N];
static unsigned char covered[NC];

static int popc_and(const uint64_t *a, const uint64_t *b) {
    int s = 0;
    for (int i = 0; i < W; i++) s += __builtin_popcountll(a[i] & b[i]);
    return s;
}

static void xc_rec(int depth, uint64_t *A /* W words */) {
    xcNodes++;
    if (depth == N) { solFound = 1; return; }
    int best = -1, bestCnt = 1 << 30;
    for (int cell = 0; cell < NC; cell++) {
        if (covered[cell]) continue;
        int cnt = popc_and(A, cellSet + (size_t)cell * W);
        if (cnt < bestCnt) { bestCnt = cnt; best = cell; if (cnt == 0) break; }
    }
    if (bestCnt == 0) return;
    uint64_t *B = (uint64_t *)malloc(sizeof(uint64_t) * W);
    const uint64_t *cs = cellSet + (size_t)best * W;
    for (int w = 0; w < W && !solFound; w++) {
        uint64_t bits = A[w] & cs[w];
        while (bits && !solFound) {
            int b = __builtin_ctzll(bits); bits &= bits - 1;
            int t = w * 64 + b;
            const uint64_t *cf = conflict + (size_t)t * W;
            for (int i = 0; i < W; i++) B[i] = A[i] & ~cf[i];
            for (int r = 0; r < N; r++) covered[r * N + T[t][r]] = 1;
            solution[depth] = t;
            xc_rec(depth + 1, B);
            if (solFound) break;
            for (int r = 0; r < N; r++) covered[r * N + T[t][r]] = 0;
        }
    }
    free(B);
}

static int cmp_t(const void *a, const void *b) { return memcmp(a, b, N); }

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

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 1; }
    readsq(argv[1], L); readsq(argv[2], M);
    int latL = is_latin(L), latM = is_latin(M);
    int pairs[NC] = {0}, orth = 1;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) pairs[L[i][j] * N + M[i][j]]++;
    for (int k = 0; k < NC; k++) if (pairs[k] != 1) orth = 0;
    printf("latin_L=%d latin_M=%d orthogonal=%d\n", latL, latM, orth);
    if (!latL || !latM || !orth) return 3;

    int cnt[N] = {0};
    for (int r = 0; r < N; r++) for (int c = 0; c < N; c++) {
        int s = L[r][c]; cellsBySym[s][cnt[s]][0] = r; cellsBySym[s][cnt[s]][1] = c; cnt[s]++;
    }
    T = malloc((size_t)MAXT * N);
    enum_rec(0);
    printf("common_transversals=%d enum_nodes=%lld\n", nT, enumNodes);

    /* independent re-check of each transversal */
    for (int t = 0; t < nT; t++) {
        int uc[N] = {0}, ul[N] = {0}, um[N] = {0};
        for (int r = 0; r < N; r++) { int c = T[t][r]; uc[c]++; ul[L[r][c]]++; um[M[r][c]]++; }
        for (int k = 0; k < N; k++) if (uc[k] != 1 || ul[k] != 1 || um[k] != 1) { printf("BAD transversal %d\n", t); return 4; }
    }
    qsort(T, nT, N, cmp_t);
    for (int t = 1; t < nT; t++) if (memcmp(T[t - 1], T[t], N) == 0) { printf("DUPLICATE\n"); return 5; }

    FILE *fo = fopen(argv[3], "w");
    for (int t = 0; t < nT; t++) {
        for (int r = 0; r < N; r++) fprintf(fo, r ? " %d" : "%d", T[t][r]);
        fprintf(fo, "\n");
    }
    fclose(fo);

    /* per-cell coverage stats */
    int cellCnt[NC] = {0};
    for (int t = 0; t < nT; t++) for (int r = 0; r < N; r++) cellCnt[r * N + T[t][r]]++;
    int mn = 1 << 30, mx = 0, zeros = 0;
    for (int k = 0; k < NC; k++) { if (cellCnt[k] < mn) mn = cellCnt[k]; if (cellCnt[k] > mx) mx = cellCnt[k]; if (!cellCnt[k]) zeros++; }
    printf("cell_coverage min=%d max=%d cells_with_zero=%d\n", mn, mx, zeros);

    W = (nT + 63) / 64; if (W == 0) W = 1;
    cellSet = calloc((size_t)NC * W, sizeof(uint64_t));
    conflict = calloc((size_t)nT * W + 1, sizeof(uint64_t));
    for (int t = 0; t < nT; t++) for (int r = 0; r < N; r++) {
        int cell = r * N + T[t][r];
        cellSet[(size_t)cell * W + t / 64] |= 1ULL << (t % 64);
    }
    for (int t = 0; t < nT; t++) {
        uint64_t *cf = conflict + (size_t)t * W;
        for (int r = 0; r < N; r++) {
            const uint64_t *cs = cellSet + (size_t)(r * N + T[t][r]) * W;
            for (int i = 0; i < W; i++) cf[i] |= cs[i];
        }
    }
    uint64_t *A = calloc(W, sizeof(uint64_t));
    for (int t = 0; t < nT; t++) A[t / 64] |= 1ULL << (t % 64);
    xc_rec(0, A);
    printf("exact_cover_exists=%s xc_nodes=%lld\n", solFound ? "yes" : "no", xcNodes);
    if (solFound) {
        printf("solution:");
        for (int i = 0; i < N; i++) printf(" %d", solution[i]);
        printf("\n");
    }
    return 0;
}
