"""Compare ordinary two-player minimax to the three-node cylinder identity."""

from functools import lru_cache


def odd(n):
    return n // (n & -n)


def leaf(n,seed):
    return ((n*n*19 + seed*n*13) ^ (n >> (seed%7+1))) % 3


def check():
    checked = 0
    for seed in range(7):
        @lru_cache(None)
        def game(n, depth):
            if n==1:
                return 2
            if depth==0:
                return leaf(n,seed)
            return 2-max(game(odd(3*n-1),depth-1),game(odd(3*n+1),depth-1))

        for k in range(1,10):
            for t in (1,2,3,5):
                for eps in (-1,1):
                    for u in range(1,20,2):
                        a = (eps + (u << (3*k+t)))
                        x = [odd(eps + (9**k*u << (t+j))) for j in (-1,0,1)]
                        lo,mid,hi = [game(i,0) for i in x]
                        assert game(a,2*k) == max(mid,min(lo,hi))
                        checked += 1
        game.cache_clear()
    print("exact finite-payoff comparisons",checked)


if __name__ == "__main__":
    check()
