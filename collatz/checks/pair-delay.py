"""Exact first counted-merger deadlines for adjacent positive starts.

Python 3, standard library only. Run with assertions enabled.
"""
from functools import lru_cache
import argparse


def solve(J):
    """Max delay with at most J odd departures, and a maximizing bit trace."""
    powers = [3**i for i in range(J + 1)]

    def successors(i, j, D):
        d = i - j
        if D % 2 == 0:
            candidates = [(i, j, D // 2, (0, 0)),
                          (i + 1, j + 1, (3*D + powers[d] - 1)//2, (1, 1))]
        else:
            candidates = [(i + 1, j, (3*D - 1)//2, (1, 0))]
            if d:
                candidates.append((i, j + 1, (D + powers[d - 1])//2, (0, 1)))
            else:
                candidates.append((i + 1, j, (-3*D - 1)//2, (0, 1)))
        for a, b, E, parity in candidates:
            if a <= J and b <= J:
                yield (a, b, abs(E) if a == b else E), parity

    @lru_cache(None)
    def longest(i, j, D):
        if i == j and D == 0:
            return 0
        assert D != 0
        best = -1
        for state, _ in successors(i, j, D):
            tail = longest(*state)
            if tail >= 0:
                best = max(best, 1 + tail)
        return best

    state = (0, 0, 1)
    t = longest(*state)
    trace = []
    while longest(*state):
        current = longest(*state)
        for nxt, parity in successors(*state):
            if longest(*nxt) == current - 1:
                trace.append(parity)
                state = nxt
                break
        else:
            raise AssertionError("missing maximizing successor")
    assert len(trace) == t
    states = longest.cache_info().currsize
    longest.cache_clear()
    return t, trace, states


def replay(trace):
    # Build low bits for two starts. Track intercepts and odd counts
    # in the original left-right order; orientation for each choice
    # is determined by larger count, then smaller site when tied.
    rows = [[0, 0], [1, 0]]
    r = 0
    for s, (p, q) in enumerate(trace):
        X, Y = sorted(rows, key=lambda row: (-row[1], row[0]))
        bit = (p - X[0]) % 2
        r += bit << s
        for row, expected in [(X, p), (Y, q)]:
            x, k = row
            x += bit * 3**k
            assert x % 2 == expected
            row[:] = [(3*x + 1)//2 if expected else x//2, k + expected]
        assert s == len(trace) - 1 or rows[0] != rows[1]
    assert rows[0] == rows[1]
    # Now choose a strictly positive lift and replay from scratch.
    n = r + (1 << len(trace))
    a, b, i, j, M = n, n + 1, 0, 0, 0
    for s in range(len(trace)):
        p, q = a % 2, b % 2
        a = (3*a + 1)//2 if p else a//2
        b = (3*b + 1)//2 if q else b//2
        i += p
        j += q
        M = max(M, abs(i - j))
        assert (a, i) != (b, j) or s == len(trace) - 1
    assert a == b and i == j
    # Integer form of the sharper upper bound; no floating-point rounding.
    S = M * (2*i - M - 1)//2
    assert 2**len(trace) <= 2**(3*i) * 3**S
    # Check the ordinary Collatz clock separately.
    x, y, u, v = n, n+1, 0, 0
    first = None
    for h in range(1, len(trace) + i + 1):
        p, q = x % 2, y % 2
        x = 3*x+1 if p else x//2
        y = 3*y+1 if q else y//2
        u += p
        v += q
        if (x, u) == (y, v) and first is None:
            first = h
    assert first == len(trace) + i - 1
    assert x == y == a and u == v == i
    return n, i, M, a


def direct(J):
    """Independent low-bit exhaustive search using actual intercepts."""
    best = -1
    stack = [(0, 0, 0, 1, 0)]
    while stack:
        t, x, i, y, j = stack.pop()
        if x == y and i == j:
            best = max(best, t)
            continue
        # Conservative original cutoff from note 161a.
        assert t < (2*J+1)*(4*J+2)
        for bit in (0, 1):
            a, b = x + bit*3**i, y + bit*3**j
            p, q = a % 2, b % 2
            k, l = i+p, j+q
            if k > J or l > J:
                continue
            a = (3*a+1)//2 if p else a//2
            b = (3*b+1)//2 if q else b//2
            stack.append((t+1, a, k, b, l))
    return best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget', type=int, default=18)
    parser.add_argument('--direct-through', type=int, default=11)
    args = parser.parse_args()
    for J in range(1, args.budget+1):
        t, trace, states = solve(J)
        n, q, M, endpoint = replay(trace)
        assert q <= J
        if J <= args.direct_through:
            assert direct(J) == t
        print(J, t, q, M, states, n, endpoint, flush=True)


if __name__ == '__main__':
    main()
