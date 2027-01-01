"""Exact checks for Note 030. Python 3.9+, run without -O."""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import csv

from ceiling import trace
from ladders import first_hits, low_positions

A = Q(3, 2)


def identity(x, word):
    correction = Q(0)
    even = 0
    for i, bit in enumerate(word):
        if bit == "E":
            correction += 3**even / A**i
            even += 1
    n = len(word)
    assert x[0]+1+correction == Q(2**n*(x[n]+1), 3**(n-even))


def check():
    assert __debug__
    table = Path(__file__).resolve().parents[1]/"data"/"thresholds.csv"
    with table.open(newline="", encoding="utf8") as file:
        rows = {int(r["rank"]): (Q(r["threshold"]), int(r["seed"]),
                                int(r["steps"]), int(r["value"]))
                for r in csv.DictReader(file)}
    assert rows == first_hits(100000, 64)
    K = [Q(1)] + [rows[i][0] for i in range(1, len(rows)+1)]
    windows = blocks = positions = 0
    for R, (cost, m, N, y) in rows.items():
        x, G, w = trace(m, N)
        identity(x, w)
        assert x[-1] == y and cost == x[-1]/G[-1]
        r = [len(low_positions(w[:i])) for i in range(N+1)]
        t = low_positions(w)+[N]
        assert max(r[:-1]) == r[-2] == R-1 and r[-1] == R
        q = [G[u]/A**j for j, u in enumerate(t)]
        assert all(1 >= u >= v > 0 for u, v in zip(q, q[1:]))
        assert K[R]-K[R-1] >= 1/(2*G[N])
        F = [sum(G[i]/g for g in G[i:]) for i in range(N+1)]
        D = [g*cost-z for g, z in zip(G, x)]
        for i in range(N+1):
            assert F[i] == 4*D[i]+2*G[i]/G[N]-1
            assert D[i] == sum(G[i]/(3*G[s]) for s in range(i,N) if w[s]=="O")
        for S in range(R):
            windows += 1
            J = max(A**i*(K[i+1]-K[i]) for i in range(S,R))
            M = max(A**i*(K[R]-K[i]) for i in range(S,R))
            assert Q(1,3) <= J <= M <= 3*J and 3*M*q[-1] >= 1
            for j in range(S,R):
                blocks += 1
                u, v = t[j:j+2]
                gain = G[v]/G[u]
                assert 1 < gain <= A and (gain == A) == (v-u == 1)
                if v-u > 1:
                    assert 1-gain/A >= Q(1, 2**(v-u-1))
                bound = 8*M*q[j]
                assert max(F[u:v+1]) <= bound
                for i in range(u,v):
                    positions += 1
                    assert j <= r[i] < R
                    assert G[i] <= q[j]*A**r[i]
                    assert D[i] <= M*q[j] and G[i] <= 2*M*q[j]*G[N]
                product = prod(f/(f-1) for f in F[u:v])
                assert gain == F[v]/F[u]*product
                assert gain*bound >= (bound/(bound-1))**(v-u)
    print("ranks, choices of S and R, blocks, positions",
          len(rows), windows, blocks, positions)


def integer_grid():
    # Rational margins in the cover lemma. k = 0..10 is a spot check.
    assert 3**5 < 2**8 and 3**2 > 2**3
    for k in range(11):
        q = 100*10**(5*k)
        assert 10**(20*(k+1))//q >= 10**5*max(q, k+1)
    assert 50*55 > 52*45
    assert Q(55,100)*Q(8,5)+Q(7,10000)+Q(10000001,100000000) < 1
    # Check the nearest-integer record argument without floating-point logs.
    # Compare exp(abs(v*ln(3)-u*ln(2))) in the two possible directions.
    records = []
    for v in range(1,1001):
        y = 3**v
        b = y.bit_length()-1
        dist, u = min((Q(y, 2**b), b), (Q(2**(b+1), y), b+1))
        if not records or dist < records[-1][0]:
            if records:
                _, a, c = records[-1]
                assert abs(a*v-u*c) >= 1
            records.append((dist, u, v))
    print("record denominators through 1000", [r[2] for r in records])


if __name__ == "__main__":
    check()
    integer_grid()
