"""Check the absence of 4-, 8- and 16-cycles in a finite example.

The five group coordinates are the X, Y, XY, XXY, XYY coefficients of a
truncated Magnus series. The side determines whether the step uses a
generator or its inverse.
"""

from itertools import combinations


def move(v, label, p):
    side, a,b,c,d,e = v
    s = 1-2*side
    if label == '1':
        a = (a+s) % p
    if label == '2':
        e = (e + s*c + a*(s*(s-1)//2)) % p
        d = (d + s*(a*(a-1)//2)) % p
        c = (c + s*a) % p
        b = (b+s) % p
    return 1-side, a,b,c,d,e


def small_cycle(p, length):
    origin = (0,0,0,0,0,0)
    paths = [(origin, (origin,))]
    for _ in range(length//2):
        paths = [(w,path+(w,)) for v,path in paths for j in '012'
                 if (w:=move(v,j,p)) not in path]
    by_end = {}
    for v,path in paths:
        by_end.setdefault(v,[]).append(set(path[1:-1]))
    return any(not u.intersection(v) for ps in by_end.values()
               for u,v in combinations(ps,2))


def run(p):
    word = '10101010202012010102012102020120'
    start = (0,0,0,0,0,0)
    v = start
    vertices = set()
    for j in word:
        if v in vertices:
            break
        vertices.add(v)
        v = move(v,j,p)
    return [k for k in (4,8,16) if small_cycle(p,k)], len(vertices)==32 and v==start, word


if __name__ == '__main__':
    short, has_32, word = run(5)
    assert short == [] and has_32
    print('6250 vertices; no 4-, 8- or 16-cycle; 32-cycle:',word)
