"""All-depth inverse tie certificates for Note 031, Python 3.9+."""
from fractions import Fraction


def exclude_short_ties():
    """Check the 21-odd boundary for two distinct globally maximizing sources."""
    h = [(3**i).bit_length() - 1 for i in range(21)]
    upper = 0
    for k, a in enumerate(h, 1):
        upper = 3 * upper + (1 << a)
        slack = upper - (3**k - 2**k) - 4 * 3**k
        assert slack < 0 if k < 21 else 0 <= 6 * slack < 3**k
    # At most one odd position moved, and then by only one place.
    losses = [0] + [2**(h[i]-1) * 3**(20-i)
                    for i in range(1, 21) if h[i] - h[i-1] == 2]
    for loss in losses:
        c = upper - loss - 4 * 3**21
        for i in range(21):
            if c <= 0 or (c & -c) > (1 << h[i]):
                break
            c -= (c & -c) * 3**(20-i)
        else:
            assert c != 0
    return len(losses)


def certify_tie(z=7787003855612645, K=34, B=33, p=22, duration=34):
    """Returns the attained ties, node count, scaled upper sum, and density loss."""
    if not __debug__:
        raise RuntimeError("Run without -O.")
    assert K > p and B >= duration-p >= 0 and z > 0 and z % 2 == 1
    # A skipped path has excess >= B+1 at every subsequent depth through K.
    assert 3**K * 2**duration < 3**p * 2**(K+B+1)
    ceiling = [((3**i << duration) + 3**p - 1) // 3**p for i in range(K+1)]
    ties, nodes = [], 0

    def visit(y, i, e):
        nonlocal nodes
        nodes += 1
        assert 1 << (i+e) >= ceiling[i]
        if i == p and e == duration-p:
            ties.append(y)
        r, m = K-i, B-e
        # Return an upper sum of 4^(-additional excess) scaled by 15^r 4^m.
        if r == 0:
            return 1 << (2*m)
        if y % 3 == 0:
            return 0
        a, total = 2 - y % 3, 0   # next inverse exponent is a+1
        while a <= m:
            total += visit(((y << (a+1)) - 1) // 3, i+1, e+a)
            a += 2
        return 15*total + (1 << (2*(m-a+2*r)))

    upper = visit(z, 0, 0)
    ties.sort()
    assert len(ties) == 2 and ties[1] == ties[0] + 4
    for x in ties:
        odd = 0
        for _ in range(duration):
            odd += x % 2
            x = (3*x+1)//2 if x % 2 else x//2
        assert (x, odd) == (z, p)
    loss = Fraction(upper * 9**(K-p) * 4**duration, 15**K * 4**(K+B))
    return ties, nodes, upper, loss


def verify_ranks(ties, duration, expected):
    from ceiling import trace
    from ladders import parse
    for start, target_rank in zip(ties, expected):
        states, gains, word = trace(start, duration)
        assert all(g > 1 for g in gains[1:])
        assert len(parse(word[:34])) == target_rank
        if duration == 50:
            assert word[34:] == "OEOE"+"O"*12
            assert len(parse(word[:38])) == 1
            assert len(parse(word)) == 13
            assert max(len(parse(word[:i])) for i in range(1, 50)) == 12


if __name__ == "__main__":
    assert exclude_short_ties() == 12
    cases = [
        (7787003855612645, 34, 33, 22, 34,
         4263071714008059, 2931538, 700),
        (213279006311388289781, 43, 31, 36, 50,
         1599862732350970875, 2797795, 4250),
    ]
    for z, K, B, p, d, lower, count, bound in cases:
        ties, nodes, upper, loss = certify_tie(z, K, B, p, d)
        assert ties == [lower, lower+4] and count == nodes
        verify_ranks(ties, d, (4, 2))
        assert loss*100000 < bound
        print("target, K, B, p, duration", z, K, B, p, d)
        print("ties and node count", ties, nodes)
        print("scaled sum", upper)
        print("loss bound", loss, float(loss))
