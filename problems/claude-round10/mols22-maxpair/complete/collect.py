#!/usr/bin/env python3
"""汇总各立方体的结果。用法: collect.py cubes.txt <res 目录> cube_results.txt
写 cube_results.txt (每个立方体一行, 按 cubes.txt 的顺序), 并打印汇总。"""
import sys, os, re
cubes = [l.split() for l in open(sys.argv[1])]
R = sys.argv[2]
rows = []; S = {}
for a, b, c, typ, k in cubes:
    p = os.path.join(R, '%s_%s_%s.res' % (a, b, c))
    st = S.setdefault(a, dict(total=0, nontriv=0, ver=0, ver_nontriv=0, pend=0, bad=0, full=0, k=0, kver=0, mism=0, lem=0, nodes=0, chk=0.0, gen=0.0))
    st['total'] += 1; st['nontriv'] += typ == 'nontrivial'; st['k'] += int(k)
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        st['pend'] += 1; rows.append('%s %s %s | %s | listed=%s | PENDING' % (a, b, c, typ, k)); continue
    txt = ' ; '.join(x.strip() for x in open(p).read().split('\n') if x.strip())
    f = [x.strip() for x in txt.split('|')]
    ok = 'drat-trim: s VERIFIED exit=0' in txt
    m = re.search(r'nodes=(\d+) lemmas=(\d+) full=(\d+) trivial=(\d)', txt)
    t = re.search(r'gen=(-?[\d.]+)s check=(-?[\d.]+)s', txt)
    if ok and not (m and t): print('无法解析:', p, repr(txt)); ok = False
    if ok:
        st['ver'] += 1; st['ver_nontriv'] += typ == 'nontrivial'; st['full'] += int(m.group(3)); st['kver'] += int(k)
        st['mism'] += int(m.group(3)) != int(k); st['lem'] += int(m.group(2)); st['nodes'] += int(m.group(1))
        st['chk'] += float(t.group(2)); st['gen'] += float(t.group(1))
    else: st['bad'] += 1
    rows.append('%s %s %s | %s | listed=%s | %s' % (a, b, c, typ, k, ' | '.join(f[1:])))
open(sys.argv[3], 'w', newline='\n').write('\n'.join(rows) + '\n')
for a in S:
    s = S[a]
    print('a=%s: 立方体 %d (非平凡 %d) | drat-trim VERIFIED %d (非平凡 %d) | 未做 %d | 未通过 %d' % (a, s['total'], s['nontriv'], s['ver'], s['ver_nontriv'], s['pend'], s['bad']))
    print('      已通过的立方体里: 生成器走到的 22 格全选叶子共 %d, 清单在这些立方体里的条数共 %d, 逐立方体不相等的 %d 个; 清单过 (21,%s) 的总条数 %d' % (s['full'], s['kver'], s['mism'], a, s['k']))
    print('      已通过的立方体: 搜索结点 %d, 引理 %d, 生成用时合计 %.0f s, drat-trim 用时合计 %.0f s' % (s['nodes'], s['lem'], s['gen'], s['chk']))
tot = sum(s['total'] for s in S.values()); ver = sum(s['ver'] for s in S.values()); bad = sum(s['bad'] for s in S.values())
print('合计: %d / %d 个立方体 VERIFIED, 未通过 %d, 未做 %d' % (ver, tot, bad, tot - ver - bad))
