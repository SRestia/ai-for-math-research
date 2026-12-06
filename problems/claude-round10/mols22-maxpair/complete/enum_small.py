#!/usr/bin/env python3
"""小阶对照用: 生成循环对 L=i+j, M=i+2j (mod n) 以及它的全部公共横截线。
枚举器是这里自写的最朴素的按行回溯(不剪枝, 只查冲突), 与项目里其他枚举器无关。
用法: enum_small.py n outdir   -> outdir/ctl{n}_L.txt, _M.txt, _list.txt
"""
import sys
n = int(sys.argv[1]); d = sys.argv[2]
L = [[(i + j) % n for j in range(n)] for i in range(n)]
M = [[(i + 2 * j) % n for j in range(n)] for i in range(n)]
res = []
sel = [0] * n
def rec(r, uc, ul, um):
    if r == n:
        res.append(sel[:]); return
    for c in range(n):
        if uc >> c & 1: continue
        l = L[r][c]; m = M[r][c]
        if ul >> l & 1 or um >> m & 1: continue
        sel[r] = c
        rec(r + 1, uc | 1 << c, ul | 1 << l, um | 1 << m)
rec(0, 0, 0, 0)
w = lambda p, rows: open(p, 'w', newline='\n').write(''.join(' '.join(map(str, x)) + '\n' for x in rows))
w('%s/ctl%d_L.txt' % (d, n), L); w('%s/ctl%d_M.txt' % (d, n), M); w('%s/ctl%d_list.txt' % (d, n), res)
print(n, len(res))
