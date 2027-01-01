"""Note 009. Check finite identities on mixed affine tests and individual runs.

The asymptotic estimate uses Matveev, not a regression on the output.
Run using Python 3.9+ with assertions enabled.
"""
from itertools import product
from math import gcd


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def strip(n, primes):
    assert n > 0
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def mark(x, limit, primes, reverse=False):
    """Choose a single witness if there is one. Include negative intercepts."""
    candidates = [(a, b) for a in range(1, limit+1)
                  for b in range(-limit, limit+1)
                  if gcd(a, b) == 1 and a*x+b > 0]
    if reverse:
        candidates.reverse()
    for a, b in candidates:
        q = strip(a*x+b, primes)
        if q <= limit:
            return a, b, q
    return None


def audit(xs, labels, primes, cyclic=False):
    """Audit departures xs[0:-1]. For a cyclic list, repeat the initial site."""
    N = len(xs)-1
    assert all(T(x) == y for x, y in zip(xs, xs[1:]))
    assert not cyclic or xs[0] == xs[-1]
    assert len(labels) == N
    visits = [i for i, w in enumerate(labels) if w]
    if not visits:
        return 0, 0, 0, 0
    for i in visits:
        a, b, q = labels[i]
        assert a >= 1 and a*xs[i]+b > 0
        assert q == strip(a*xs[i]+b, primes)

    def linked(i, j):
        a, b, q = labels[i % N]
        c, d, r = labels[j % N]
        F, G = a*xs[i % N]+b, c*xs[j % N]+d
        A = sum(xs[h % N] % 2 for h in range(i, j))
        equal = (G*a << (j-i)) == F*c*3**A
        # Independent signed anchor calculation in rational coordinates.
        num, den = -b, a
        for h in range(i, j):
            if xs[h % N] % 2:
                num = 3*num + den
            den *= 2
        assert equal == (num*c == -d*den)
        return equal

    if cyclic:
        # Place a nonzero gap at the seam, including for a single mark.
        seam = next(i for i, j in zip(visits, visits[1:]+[N+visits[0]])
                    if not linked(i, j))
        visits = [i for i in visits if i > seam] + [N+i for i in visits if i <= seam]

    chains = [[visits[0], visits[0]]]
    for i, j in zip(visits, visits[1:]):
        if linked(i, j):
            chains[-1][1] = j
        else:
            chains.append([j, j])

    D, unmarked_rises = 0, 0
    for i in range(N):
        if labels[i] is None and xs[i] % 2 and xs[i+1] % 2:
            unmarked_rises += 1
    prior = chains[-1][1]-N if cyclic else 0
    outside_rises = 0
    cost = 1
    for left, right in chains:
        a, b, q = labels[left % N]
        c, d, r = labels[right % N]
        F, G = a*xs[left % N]+b, c*xs[right % N]+d
        length = right-left
        odds = sum(xs[h % N] % 2 for h in range(left, right))
        assert (G*a << length) == F*c*3**odds
        assert F*c % (1 << length) == G*a % (3**odds) == 0
        assert (1 << length) <= (xs[left % N]+1)*(a+abs(b))*c
        D += length
        low = min(range(prior, left+1), key=lambda h: xs[h % N])
        V = xs[low % N]+1
        rises = sum(labels[h % N] is None and xs[h % N] % 2 and xs[h % N+1] % 2
                    for h in range(low, left))
        outside_rises += rises
        assert (xs[left % N]+1) << (rises+2) <= V * 3**(rises+2)
        cost *= V*(a+abs(b))*c
        prior = right
    assert outside_rises <= unmarked_rises
    k, m = len(chains), len(visits)
    assert m <= D+k
    h = unmarked_rises+2*k
    assert (1 << (m+h)) <= (cost << k)*3**h
    return m, k, D, unmarked_rises


def orbit(n, length=320):
    x = [n]
    while x[-1] != 1 and len(x) <= length:
        x.append(T(x[-1]))
    return x


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    S = (2, 3, 5)
    cases = visits = links = 0
    for n, reverse in product(range(2, 502), (False, True)):
        xs = orbit(n)
        labels = [mark(x, 3, S, reverse) for x in xs[:-1]]
        m, k, D, U = audit(xs, labels, S)
        cases += 1
        visits += m
        links += m-k
    print("Mixed prefixes, marked sites with multiplicity, linked pairs:",
          cases, visits, links)
    # Exercise all rotations of the seam on the known primitive cycle.
    for n in (1, 2):
        xs = [n, T(n), n]
        for a, b in product((None, (1, 0), (1, 1)), repeat=2):
            labs = [None if v is None else (*v, strip(v[0]*x+v[1], S))
                    for x, v in zip(xs, (a, b))]
            audit(xs, labs, S, cyclic=True)
    for t in (3, 8, 32, 127, 256):
        xs = orbit((1 << t)-1, t+1)
        vals = [(1, 1, 1)]*(t+1)
        assert audit(xs, vals, S)[:3] == (t+1, 1, t)
    print("Cycle cases: 18. Single-chain examples: 5.")
    for form in ("shift", "moving"):
        xs = orbit(27)
        labels = [(1, 1, 1) if strip(x+1, S) == 1 else None
                  for x in xs[:-1]] if form == "shift" else [
                      mark(x, 3, S) for x in xs[:-1]]
        print("27:", form, "length", len(xs)-1, "marks, chains, span, free rises:",
              *audit(xs, labels, S))


if __name__ == "__main__":
    main()
