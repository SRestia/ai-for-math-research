"""Independent checker (plain Python big integers, no shared code with am5.cpp).

Reads squares and tests the ORIGINAL conditions of Boyer's enigma for an n x n square:
  * n*n pairwise distinct positive integers,
  * the n rows, n columns and 2 main diagonals all have the same sum S,
  * the n rows, n columns and 2 main diagonals all have the same product P.
For n = 5 that is 12 sum conditions + 12 product conditions = 24.

Input: a text file (or stdin). Every line that contains ':' is read as "<anything> : v1 v2 ... v(n*n)";
a line of only integers is read as the n*n entries, row by row. Other lines are ignored.

Output per square: number of line-sum conditions and line-product conditions satisfied, relative to the
row-0 sum and row-0 product, and the verdict FULL / not full.
Exit code 0 always; the summary line gives counts. Use --require-semi to make the script fail (exit 1)
if any square is not at least semi-magic (rows and columns), which is how engine output is validated.
"""
import sys, math

def lines_of(sq, n):
    rows = [sq[i * n:(i + 1) * n] for i in range(n)]
    cols = [sq[j::n] for j in range(n)]
    d1 = [sq[i * n + i] for i in range(n)]
    d2 = [sq[i * n + (n - 1 - i)] for i in range(n)]
    return rows, cols, d1, d2

def check(sq):
    n = math.isqrt(len(sq))
    if n * n != len(sq):
        return None
    rows, cols, d1, d2 = lines_of(sq, n)
    S = sum(rows[0]); P = math.prod(rows[0])
    positive = all(isinstance(x, int) and x > 0 for x in sq)
    distinct = len(set(sq)) == len(sq)
    rc = rows + cols
    rc_s = sum(1 for l in rc if sum(l) == S)
    rc_p = sum(1 for l in rc if math.prod(l) == P)
    d = [(sum(d1) == S), (math.prod(d1) == P), (sum(d2) == S), (math.prod(d2) == P)]
    semi = positive and distinct and rc_s == 2 * n and rc_p == 2 * n
    total = rc_s + rc_p + sum(d)
    full = semi and all(d)
    return dict(n=n, S=S, P=P, positive=positive, distinct=distinct, rc_s=rc_s, rc_p=rc_p,
                d1s=d[0], d1p=d[1], d2s=d[2], d2p=d[3], semi=semi, total=total, full=full)

def parse(stream):
    for raw in stream:
        line = raw.strip()
        if not line:
            continue
        head = ''
        if ':' in line:
            head, line = line.rsplit(':', 1)
        try:
            nums = [int(x) for x in line.split()]
        except ValueError:
            continue
        if len(nums) >= 9:
            yield head, nums

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    require_semi = '--require-semi' in sys.argv
    quiet = '--quiet' in sys.argv
    stream = open(args[0], encoding='utf-8') if args else sys.stdin
    n_sq = n_semi = n_full = 0
    hist = {}
    claims_bad = 0
    for head, nums in parse(stream):
        r = check(nums)
        if r is None:
            continue
        n_sq += 1; n_semi += r['semi']; n_full += r['full']
        dscore = r['d1s'] + r['d1p'] + r['d2s'] + r['d2p']
        hist[dscore] = hist.get(dscore, 0) + 1
        # if the engine line carries claims (S=, P=, diag=), compare them
        claim = dict(tok.split('=') for tok in head.split() if '=' in tok)
        if claim:
            if ('S' in claim and int(claim['S']) != r['S']) or ('P' in claim and int(claim['P']) != r['P']) \
               or ('diag' in claim and int(claim['diag']) != dscore):
                claims_bad += 1
                print('CLAIM MISMATCH:', head, r)
        if not quiet or r['full']:
            print(f"n={r['n']} S={r['S']} P={r['P']} positive={r['positive']} distinct={r['distinct']} "
                  f"row/col sums ok={r['rc_s']}/{2*r['n']} row/col products ok={r['rc_p']}/{2*r['n']} "
                  f"diag1 sum={r['d1s']} prod={r['d1p']} diag2 sum={r['d2s']} prod={r['d2p']} "
                  f"conditions={r['total']}/{4*r['n']+4} => {'FULL SOLUTION' if r['full'] else 'not full'}")
    print(f"SUMMARY squares={n_sq} semi_magic={n_semi} full={n_full} diag_score_hist={dict(sorted(hist.items()))} claim_mismatch={claims_bad}")
    if require_semi and (n_semi != n_sq or claims_bad):
        sys.exit(1)
