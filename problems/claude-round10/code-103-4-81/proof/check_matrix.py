"""Extract the 4 x 104 generator matrix from section 9 of a proof draft and compare it with the verified columns;
recompute the minimum distance from the extracted matrix.   usage: python proof/check_matrix.py proof/draft_v1.md"""
import io, json, itertools, sys

t = io.open(sys.argv[1], encoding='utf-8').read()
sec = t[t.index('## 9.'):t.index('## 10.')]
BEGIN, END = '\\begin{', '\\end{'
cols, pos = [], 0
while True:
    i = sec.find(BEGIN, pos)
    if i < 0:
        break
    j = sec.find(END, i)
    body = sec[i:j]
    k = body.find('}') + 1
    if body[k:k + 1] == '{':  # array column spec
        k = body.find('}', k) + 1
    rows = [r.strip() for r in body[k:].split('\\\\') if r.strip()]
    rows = [[int(x) for x in r.split('&')] for r in rows]
    assert len(rows) == 4 and len({len(r) for r in rows}) == 1, rows
    cols += [tuple(r[c] for r in rows) for c in range(len(rows[0]))]
    pos = j + 1
ref = [tuple(c) for c in json.load(open('control_104_23_columns.json'))]
print('columns', len(cols), 'identical to verified file:', cols == ref)
mind = min(sum(1 for c in cols if sum(a * b for a, b in zip(m, c)) % 5)
           for m in itertools.product(range(5), repeat=4) if any(m))
print('n', len(cols), 'min weight', mind)
