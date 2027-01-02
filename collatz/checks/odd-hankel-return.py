#!/usr/bin/env python3
"""Exact finite controls for Note 174j. Python 3 + SymPy (factor control only)."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
import sympy as sp


def v2(n):
    assert n
    n = abs(n)
    return (n & -n).bit_length() - 1


def qv2(x):
    x = F(x)
    return v2(x.numerator) - v2(x.denominator) if x else float("inf")


def step(x):
    n = 3*x+1
    e = v2(n)
    return n >> e, e


def branch(x, e):
    return (3*F(x)+1)/(1 << e)


def rank(rows, width):
    """Incremental exact Gaussian elimination, no tolerance."""
    pivots = {}
    for row in rows:
        row = list(map(F, row))
        assert len(row) == width
        for j in range(width):
            if not row[j]:
                continue
            if j not in pivots:
                pivots[j] = [z/row[j] for z in row]
                break
            r, b = row[j], pivots[j]
            row = [z-r*t for z,t in zip(row,b)]
        if len(pivots) == width:
            return width
    return len(pivots)


def hankel_rank(y, d):
    return rank((y[i:i+d+1] for i in range(len(y)-d)), d+1)


def first_repeat(x):
    ys, es, seen = [], [], {}
    while x not in seen:
        if len(ys) >= 1000:
            return None
        seen[x] = len(ys)
        ys.append(x)
        x,e = step(x)
        es.append(e)
    return ys, es, seen[x], len(ys)-seen[x]


def orbit_controls():
    count, rejected, short_checks, short_cert = 0, 0, 0, 0
    # Compare the finite rank profile and a width-d relation against direct orbits.
    for x in range(1, 1024, 2):
        record = first_repeat(x)
        assert record is not None
        ys, es, a, p = record
        assert p == 1 and ys[a] == 1  # observed only for these starts
        d, m = a+1, len(set(es))
        N = max(2*d, comb(d+m,m))
        while (1 << (N-d+1)) <= (x+1)*3**(d-1):
            N += 1
        if N > 2000:
            rejected += 1
        else:
            seq = ys+[1]*(N+1-len(ys))
            # Width d is on the central plateau if N>=2d:
            # width d-1 has full rank d, width d has rank d.
            assert hankel_rank(seq, d-1) == d
            assert hankel_rank(seq, d) == d
            assert all(seq[i+d]-seq[i+d-1] == 0 for i in range(N-d+1))
            assert a+p <= m**d
            count += 1
        # Independently compute the central rank on small prefixes.
        seq = ys+[1]*24
        for n in (2, 4, 8, 12, 18, 24):
            y = seq[:n+1]
            k = hankel_rank(y, n//2)
            ms = len({step(z)[1] for z in y[:-1]})
            short_checks += 1
            if n >= max(2*k, comb(k+ms,ms)) and (1 << (n-k+1)) > (x+1)*3**(k-1):
                assert a+p <= ms**k and k == d
                short_cert += 1
    print(f"orbit certificates: {count}; N>2000 skipped: {rejected}; "
          f"short central-rank checks: {short_checks}; qualifying: {short_cert}")


def affine_controls():
    n = 0
    # Exhaust all branch assignments to m+1 distinct positive dyadic inputs.
    for E in ((1,), (1,4), (2,3,7), (1,4,6,9), (1,2,3,5,8)):
        m = len(E)
        xs = [F(2*j*j+1, 2**(j%3)) for j in range(1,m+2)]
        assert len(set(xs)) == m+1
        for choices in product(E, repeat=m+1):
            ys = [branch(x,e) for x,e in zip(xs,choices)]
            aligned = all((ys[j]-ys[0])*(xs[1]-xs[0]) ==
                          (ys[1]-ys[0])*(xs[j]-xs[0]) for j in range(2,m+1))
            assert aligned == (len(set(choices)) == 1)
            n += 1
    print(f"affine branch assignments: {n}")


def factor_controls():
    Z = sp.Symbol("Z")
    rng = Random(174)
    factors, backward = 0,0
    for q in range(1, 13):
        for H in range(q, 4*q+1):
            coeff = sp.Rational(3**q, 2**H)
            _, fs = sp.factor_list(Z**q-coeff, Z)
            for factor, mult in fs:
                poly = sp.Poly(factor,Z,domain=sp.QQ).monic()
                b = [F(poly.nth(j)) for j in range(poly.degree()+1)]
                v = len(b)-1
                assert all(qv2(b[j]/b[0]) >= j for j in range(1,v+1))
                factors += 1
                # reverse recurrence from integral final values, using 2-local
                # arithmetic; do NOT assume the earlier values are integers.
                R=7
                u = [F(0)]*R + [F(rng.randrange(-30,31)) for _ in range(v)]
                for i in reversed(range(R)):
                    u[i] = -sum(b[j]/b[0]*u[i+j] for j in range(1,v+1))
                    assert qv2(u[i]) >= R-i
                    backward += 1
                assert all(sum(b[j]*u[i+j] for j in range(v+1)) == 0
                           for i in range(R))
    print(f"monic factor controls: {factors}; backward congruences: {backward}")


def exponent_controls():
    wrong, later = 0,0
    for x in range(1,256,2):
        e = step(x)[1]
        for f in range(1,12):
            if e==f:
                continue
            wrong += 1
            y=branch(x,f)
            if f<e:
                assert y.denominator==1 and y.numerator%2==0
                y=branch(y,2)
            assert y.denominator>1 and y.numerator%2==1
            for t in (1,5,2,3,1,7):
                old=y.denominator
                y=branch(y,t)
                assert y.denominator==old*2**t and y.numerator%2==1
                later+=1
    print(f"wrong initial exponents: {wrong}; later denominator updates: {later}")


def propagation_controls():
    # Product spaces: test polynomial-in-state transition by exact symbolic
    # coefficients, then use independent numeric sequence ranks.
    rng=Random(100)
    cases=0
    for l in range(1,4):
        X=sp.symbols("x:"+str(l))
        for m in range(1,5):
            E=tuple(range(1,m+1))
            B=comb(l+m,m)
            for _ in range(3):
                c=[rng.randrange(-2,3) for _ in range(l)]
                Y=list(X[1:])+[sum(a*b for a,b in zip(c,X))]
                nxt = Y[0]
                R=sp.prod((1<<e)*nxt-3*X[0]-1 for e in E)
                # R at each shift is a polynomial of degree <=m in l variables.
                # Verify successive symbolic shifts stay in that basis.
                cur=sp.Poly(R,*X)
                for i in range(2*B+1):
                    assert cur.total_degree()<=m
                    assert len(cur.terms())<=B
                    if i < 2*B:
                        cur=sp.Poly(cur.as_expr().subs(dict(zip(X,Y)), simultaneous=True),*X)
                y=[rng.randrange(1,4) for _ in range(l)]
                for i in range(2*B+2-l):
                    y.append(sum(a*b for a,b in zip(c,y[-l:])))
                vals=[sp.prod((1<<e)*y[i+1]-3*y[i]-1 for e in E)
                      for i in range(len(y)-1)]
                assert hankel_rank(vals, B) <= B
                cases+=1
    print(f"polynomial product-space controls: {cases}")


if __name__=="__main__":
    orbit_controls()
    affine_controls()
    factor_controls()
    exponent_controls()
    propagation_controls()
