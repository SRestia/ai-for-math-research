#!/usr/bin/env python3
"""对 22 阶基础 CNF 做语义审计, 并重算每个立方体 CNF 的 SHA-256。
与 gen_complete.py 不共用代码; 这里从定义出发按"集合"比较。
用法: audit_cnf.py L.txt M.txt list.txt base.cnf cubes.txt [cube_results.txt]
"""
import sys, hashlib, itertools
rd = lambda p: [list(map(int, l.split())) for l in open(p) if l.strip()]
L = rd(sys.argv[1]); M = rd(sys.argv[2]); T = rd(sys.argv[3])
n = len(L)
raw = open(sys.argv[4], 'rb').read()
lines = raw.decode().split('\n')
assert lines[-1] == ''
hdr = lines[0].split(); body = lines[1:-1]
assert hdr[:2] == ['p', 'cnf'] and int(hdr[2]) == n * n and int(hdr[3]) == len(body)
cls = []
for l in body:
    x = list(map(int, l.split())); assert x[-1] == 0 and 0 not in x[:-1]
    cls.append(tuple(x[:-1]))
cell = lambda v: divmod(v - 1, n)            # 变量号 -> (r, c)
coords = lambda v: (cell(v)[0], cell(v)[1], L[cell(v)[0]][cell(v)[1]], M[cell(v)[0]][cell(v)[1]])
pos = [c for c in cls if all(x > 0 for x in c)]
neg2 = [c for c in cls if len(c) == 2 and all(x < 0 for x in c)]
negn = [c for c in cls if len(c) == n and all(x < 0 for x in c)]
print('子句总数', len(cls), '= 全正', len(pos), '+ 二元全负', len(neg2), '+ %d 元全负' % n, len(negn), ' 其他', len(cls) - len(pos) - len(neg2) - len(negn))
# 期望的 "至少一格": 对 4 个坐标方向的每个取值, 该类的 n 个格
exp_pos = set()
for k in range(4):
    for val in range(n):
        exp_pos.add(frozenset(v for v in range(1, n * n + 1) if coords(v)[k] == val))
print('至少一格: 期望 %d, 文件 %d, 相等:' % (len(exp_pos), len(pos)), exp_pos == {frozenset(c) for c in pos} and len(pos) == len(exp_pos))
# 期望的 "至多一格": 所有在某个坐标上相同的不同格对
exp_neg = set()
for a, b in itertools.combinations(range(1, n * n + 1), 2):
    ca, cb = coords(a), coords(b)
    same = sum(1 for k in range(4) if ca[k] == cb[k])
    assert same <= 1          # 拉丁 + 正交: 两个不同的格至多在一个坐标上相同
    if same == 1: exp_neg.add((a, b))
got_neg = {tuple(sorted(-x for x in c)) for c in neg2}
print('至多一格: 期望 %d, 文件 %d (去重后 %d), 相等:' % (len(exp_neg), len(neg2), len(got_neg)), exp_neg == got_neg and len(neg2) == len(got_neg))
# 阻断子句: 与清单逐行相同(作为集合, 且条数相同)
exp_blk = {frozenset(1 + n * r + t[r] for r in range(n)) for t in T}
got_blk = {frozenset(-x for x in c) for c in negn}
print('阻断子句: 清单 %d 行 (互异 %d), 文件 %d, 相等:' % (len(T), len(exp_blk), len(negn)), exp_blk == got_blk and len(negn) == len(exp_blk))
print('基础 CNF sha256', hashlib.sha256(raw).hexdigest())
# 立方体 CNF = 头部子句数 +3, 末尾追加三条单位子句
body_bytes = raw[raw.index(b'\n') + 1:]
want = {}
if len(sys.argv) > 6:
    import re
    for l in open(sys.argv[6]):
        m = re.search(r'cnf_sha256=([0-9a-f]{64})', l)
        if m and 's VERIFIED' in l: want[tuple(map(int, l.split()[:3]))] = m.group(1)
ok = bad = 0
for l in open(sys.argv[5]):
    a, b, c = map(int, l.split()[:3])
    h = hashlib.sha256()
    h.update(b'p cnf %d %d\n' % (n * n, len(body) + 3)); h.update(body_bytes)
    h.update(b'%d 0\n%d 0\n%d 0\n' % (1 + n * 21 + a, 1 + b, 1 + n + c))
    if (a, b, c) in want:
        if want[(a, b, c)] == h.hexdigest(): ok += 1
        else: bad += 1
if want: print('已 VERIFIED 的立方体 %d 个; 其 CNF 的 sha256 由 "基础 CNF + 三条单位子句" 重算: 相符 %d, 不符 %d' % (len(want), ok, bad))
