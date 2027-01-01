"""A uniform certificate for arbitrary common odd extensions. Note 031."""
from fractions import Fraction as Q
from ceiling import trace
from ladders import parse

Z, K, B = 10934132036923, 27, 33
G = Q(3**24, 2**38)


def compute():
    assert __debug__
    assert Q(3, 2)**K / 2**(B+1) < G
    assert Q(16, 15)**3 * Q(2, 3) < Q(19, 20)**4
    assert Q(4, 3) < Q(11, 10)**4
    assert Q(22*8, 7) <= 32
    assert Q(26, 15)**2 > 3  # (2+sqrt(3))/4 < 14/15
    assert 3**3 * 14**49 < 15**49
    pos_nodes = neg_nodes = cut = tail = 0
    hits = []

    def positive(y, i, e, v, initial):
        nonlocal pos_nodes
        pos_nodes += 1
        if (3**i << 38) >= (3**24 << (e+i)):
            assert v == 1 and initial == 0 and (i, e) == (24, 14)
            hits.append(y)
        r, m = K-i, B-e
        if not r:
            return 4**m
        if not y % 3:
            return 0
        b, subtotal = 2-y % 3, 0
        while b <= m:
            subtotal += positive(((y << (b+1))-1)//3, i+1, e+b, v, initial)
            b += 2
        return 15*subtotal + (1 << (2*(m-b+2*r)))

    def negative(v, e):
        nonlocal neg_nodes, cut, tail
        neg_nodes += 1
        assert 1 <= v <= 1 << e
        cut += positive(((Z+1) << e)-v, 0, e, v, e)
        if not v % 3:
            return
        b = 2 if v == 1 else v % 3-1
        while e+b <= B:
            child = ((v << (b+1))+1)//3
            assert child >= 3
            negative(child, e+b)
            b += 2
        assert B+1 <= e+b <= B+2
        tail += 4**(B+2-e-b)

    negative(1, 0)
    assert sorted(hits) == [10641774107643, 10641774107647]
    assert (neg_nodes, pos_nodes) == (324900, 7024517)
    scale = Q(9**K, 4**K)/G**2
    main = scale*Q(cut, 15**K*4**B)
    extra = scale*Q(16, 15)**K*Q(tail, 4**(B+2))*32*2**((B+5)//4)
    assert main < Q(197, 1000) and extra < Q(132, 1000)
    print("nodes", neg_nodes, pos_nodes)
    print("integers", cut, tail)
    print("bounds", float(main), float(extra), float(main+extra))
    return sorted(hits)


def verify_progressions(starts):
    for L in (0, 1, 11, 12, 13, 32, 128):
        n0 = (-(Z+1)//2 * pow(3**K, -1, 2**L)) % (2**L)
        for n in (n0, n0+2**L):
            center = Z + 2*3**K*n
            assert (center+1) % 2**(L+1) == 0
            target = 3**L*((center+1) >> L)-1
            for start, rank in zip(starts, (4, 2)):
                m = start + 2**39 * 3**(K-24) * n
                x, g, w = trace(m, 38+L)
                assert x[38] == center and x[-1] == target
                assert w[34:] == "OEOE"+"O"*L
                assert g[-1] == G*Q(3, 2)**L and min(g[1:]) > 1
                assert len(parse(w[:34])) == rank
                assert max(len(parse(w[:i])) for i in range(38)) <= 12
                assert len(parse(w)) == L+1
        print("checked length and progression start", L, n0)


if __name__ == "__main__":
    verify_progressions(compute())
