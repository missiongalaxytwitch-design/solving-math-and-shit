"""Exact checks for Note 024. Python 3.9+, assertions on."""
from collections import defaultdict, deque
from fractions import Fraction as F
from targets import step


def valuation(x, p=2):
    assert x
    n, d = x.numerator, x.denominator
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    while d % p == 0:
        d //= p
        e -= 1
    return e


def window(x, length):
    rows = []
    p = 0
    for s in range(length + 1):
        rows.append((x, F(3**p, 2**s)))
        p += x % 2
        x = step(x, 1)
    return rows


def match(blocks, total, D):
    hits, edges, removed = {}, [], set()
    for v, block in enumerate(blocks):
        for x, a in block:
            key = (v % 2, x)
            assert key not in hits
            hits[key] = v, a
    for (side, x), (v, a) in hits.items():
        if side or (1, total - x) not in hits:
            continue
        u, b = hits[1, total - x]
        if min(x, total - x) * 2**(4*D) < total:
            large = v if 2*x > total else u
            assert large not in removed
            removed.add(large)
        else:
            edges.append((v, u, a, b))
    return edges, len(removed)


def fit(blocks, edges, total, R, D):
    """Fit exact rational starts on one connected ball."""
    L = R*D
    assert 2**(100*L) <= total and R >= 1 and D >= 1
    adj = defaultdict(list)
    for u, v, a, b in edges:
        adj[u].append((v, a, b))
        adj[v].append((u, b, a))
    root = min(adj)
    forms = {root: (F(1), F(0))}
    dist = {root: 0}
    queue = deque([root])
    while queue:
        u = queue.popleft()
        A, B = forms[u]
        for v, a, b in adj[u]:
            if v not in forms:
                forms[v] = -a*A/b, (1-a*B)/b
                dist[v] = dist[u]+1
                queue.append(v)
    assert len(forms) == len(adj) and max(dist.values()) <= R
    initial = {v: F(blocks[v][0][0], total) for v in forms}
    z = initial[root]
    H, M = 6**((R+1)*D), 2**(16*L)
    pinned = None
    for u, v, a, b in edges:
        A, B = forms[u]
        C, E = forms[v]
        P, Q = H*(a*A+b*C), H*(1-a*B-b*E)
        assert P.denominator == Q.denominator == 1
        assert max(abs(P), abs(Q), abs(P*z-Q)*total) <= M
        if P:
            assert pinned is None or pinned == Q/P
            pinned = Q/P
        else:
            assert Q == 0
    z = z if pinned is None else pinned
    Y = {v: A*z+B for v, (A, B) in forms.items()}
    assert all(y > 0 and abs(y-initial[v])*total <= 2**(19*L)
               for v, y in Y.items())
    assert all(a*Y[u]+b*Y[v] == 1 for u, v, a, b in edges)
    return Y, pinned is not None


def labels(Y, edges):
    used, zeros, out = set(), set(), []
    for u, v, a, b in edges:
        i, j = valuation(a*Y[u]), valuation(b*Y[v])
        if i == 0 or j == 0:
            w = u if i == 0 else v
            assert w not in zeros
            zeros.add(w)
            continue
        assert i == j < 0
        t = -i
        for w in (u, v):
            assert (w, t) not in used
            used.add((w, t))
        p, q = valuation(a, 3), valuation(b, 3)
        U, V = [Y[w] / F(2)**valuation(Y[w]) for w in (u, v)]
        assert 3**p * U + 3**q * V == 2**t
        out.append((u, v, t, p-q))
    return out


def path_tests():
    a = 2**4100
    S = 438 + 576*a
    blocks = [window(339+448*a, 6), window(99+128*a, 7)]
    edges, discarded = match(blocks, S, 7)
    assert (len(edges), discarded) == (3, 0)
    Y, fixed = fit(blocks, edges, S, 1, 7)
    assert fixed and Y == {0: F(7, 9), 1: F(2, 9)}
    reduced = labels(Y, edges)
    assert reduced == [(0, 1, 3, 0), (0, 1, 6, 2)]
    assert valuation(3**2 - 1) == 3
    print("Three matches, forced starts", Y, "remaining labels", reduced)

    # Each next block starts at the complement of the preceding second site.
    S = 2**2100
    x = 3*S//8
    blocks = []
    for _ in range(19):
        blocks.append(window(x, 1))
        x = S - step(x, 1)
    edges, discarded = match(blocks, S, 1)
    assert (len(edges), discarded) == (18, 0)
    Y, fixed = fit(blocks, edges, S, 18, 1)
    assert not fixed
    assert len(labels(Y, edges)) == 18
    print("18 edges, free root, distinct labels at each block")
    edges, discarded = match([window(1, 0), window(S-1, 1)], S, 1)
    assert (len(edges), discarded) == (0, 1)


def trie(values, edges):
    """Count the matching at each binary split, on integer inputs."""
    charged = defaultdict(int)
    seen = set()
    for u, v in edges:
        t = valuation(values[u]-values[v])
        for w in (u, v):
            assert (w, t) not in seen
            seen.add((w, t))
        charged[t, values[u] % (2**t)] += 1
    for (t, r), n in charged.items():
        size = [0, 0]
        for x in values:
            if x % (2**t) == r:
                size[(x >> t) % 2] += 1
        assert n <= min(size)
    assert len(edges) <= len(values) * (len(values).bit_length()-1)


def arithmetic_tests():
    for d in range(1, 2049):
        assert valuation(3**d-1) == (1 if d % 2 else 2+valuation(d))
        assert valuation(2**d-1, 3) == (0 if d % 2 else 1+valuation(d, 3))
    for d in range(1, 11):
        # Abstract test of the splitting lemma, independent of Collatz.
        values = [2*i+1 for i in range(2**d)]
        pairs = [(u, u ^ (1 << j)) for u in range(2**d)
                 for j in range(d) if (u >> j) % 2 == 0]
        trie(values, pairs)
        assert len(pairs) == d*2**(d-1)
    print("Both valuation identities through 2048, binary cubes through dimension 10")


def rigid(adj, start):
    """Homogeneous equations W_u = 3^delta W_v after signing one part."""
    powers = {start: 0}
    queue = [start]
    for u in queue:
        for v, delta in adj[u]:
            d = powers[u]-delta
            if v not in powers:
                queue.append(v)
                powers[v] = d
            elif powers[v] != d:
                return True
    return False


def pin_test():
    # Generate positive odd integers U,V solving U + 3^k V = 2^t.
    # Negative indices tag the targets. Enforce local time uniqueness.
    candidates, seen = [], set()
    for t in range(2, 16):
        for u in range(1, min(2**(t-1), 160), 2):
            if u % 3 == 0:
                continue
            k = valuation(2**t-u, 3)
            v = (2**t-u)//3**k
            if v < 160 and (v, t) not in seen:
                seen.add((v, t))
                candidates.append((u, -v, t, k))
    offsets = {}
    for u, v, t, k in candidates:
        offsets[v] = min(k, offsets.get(v, k))
    adj, free = defaultdict(list), defaultdict(list)
    kept = pins = later = 0
    for u, v, t, k0 in candidates:
        k, V = k0-offsets[v], -v * 3**offsets[v]
        assert 1 < V and 0 <= k < t and 2**(t-1) < 3**k*V == 2**t-u
        already = rigid(adj, u) and rigid(adj, v)
        adj[u].append((v, k))
        adj[v].append((u, -k))
        if not rigid(adj, u):
            free[u].append((v, k))
            free[v].append((u, -k))
            kept += 1
        elif not already:
            pins += 1
        else:
            later += 1
    assert not any(rigid(free, x) for x in free)
    assert pins <= len(adj) and min(pins, kept, later) > 0
    print("Synthetic graph vertices, free, first pins, later edges:",
          len(adj), kept, pins, later)


if __name__ == "__main__":
    assert __debug__
    path_tests()
    arithmetic_tests()
    pin_test()
