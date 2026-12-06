#!/usr/bin/env python3
"""平移对称的机器核对(直接对文件做, 不依赖 proof.md 的公式) + 立方体清单。
用法: sym_check.py L.txt M.txt list.txt [cubes_out.txt]
phi(x) = x+1 mod 21 (x<21), phi(21)=21;  Phi(r,c) = (phi(r), phi(c)).
"""
import sys, hashlib
rd = lambda p: [list(map(int, l.split())) for l in open(p) if l.strip()]
L = rd(sys.argv[1]); M = rd(sys.argv[2]); T = rd(sys.argv[3])
n = 22
phi = lambda x: 21 if x == 21 else (x + 1) % 21
# (S1) L(phi r, phi c) = phi(L(r,c)), M 同理 —— 484 格逐格
ok1 = all(L[phi(r)][phi(c)] == phi(L[r][c]) and M[phi(r)][phi(c)] == phi(M[r][c]) for r in range(n) for c in range(n))
print('S1  L,M 在 Phi 下不变 (484 格逐格):', ok1)
# (S2) 清单每行是公共横截线, 两两不同
def is_ct(t):
    return sorted(t) == list(range(n)) and len({L[r][t[r]] for r in range(n)}) == n and len({M[r][t[r]] for r in range(n)}) == n
S = {tuple(t) for t in T}
print('S2  清单 %d 行, 互异 %d, 全部是公共横截线:' % (len(T), len(S)), all(is_ct(t) for t in T))
# (S3) 清单在 Phi 下封闭:  T' = Phi(T), 即 T'[phi(r)] = phi(T[r])
def img(t):
    u = [0] * n
    for r in range(n): u[phi(r)] = phi(t[r])
    return tuple(u)
print('S3  清单在 Phi 下封闭:', all(img(t) in S for t in S))
# (S4) 按 ∞ 行所取的列分类
cnt = [0] * n
for t in T: cnt[t[21]] += 1
print('S4  过 (21,c) 的条数 c=0..21:', cnt)
A = {t for t in S if t[21] == 21}; B = {t for t in S if t[21] == 0}
orb = set()
for t in B:
    u = t
    for k in range(21):
        orb.add(u); u = img(u)
print('S5  |A|=%d |B|=%d  A ∪ (B 的 21 个平移) == 清单:' % (len(A), len(B)), (A | orb) == S, ' 361+21*135 =', 361 + 21 * 135)
# 立方体: (a,b,c) = 行 21 取列 a, 行 0 取列 b, 行 1 取列 c;  a ∈ {21, 0}
if len(sys.argv) > 4:
    def compat(p, q):
        (r1, c1), (r2, c2) = p, q
        return c1 != c2 and L[r1][c1] != L[r2][c2] and M[r1][c1] != M[r2][c2]
    out = []; nt = 0; per = {}
    for a in (21, 0):
        for b in range(n):
            for c in range(n):
                cells = [(21, a), (0, b), (1, c)]
                triv = not (compat(cells[0], cells[1]) and compat(cells[0], cells[2]) and compat(cells[1], cells[2]))
                k = sum(1 for t in T if t[21] == a and t[0] == b and t[1] == c)
                out.append('%d %d %d %s %d\n' % (a, b, c, 'trivial' if triv else 'nontrivial', k))
                if not triv: nt += 1; per[a] = per.get(a, 0) + 1
    open(sys.argv[4], 'w', newline='\n').write(''.join(out))
    print('立方体: 共 %d 个, 非平凡 %d 个 (a=21: %d, a=0: %d); 清单条数之和 %d' % (len(out), nt, per[21], per[0], sum(int(l.split()[4]) for l in out)))
