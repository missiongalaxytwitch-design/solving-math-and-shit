"""Finite identities and tie checks for Note 029. Run with Python 3.9+."""
from collections import defaultdict
from fractions import Fraction as Q
from ladders import windows
from targets import step

A = Q(3, 2)


def trace(start, stop):
    x, g, word = [start], [Q(1)], ""
    for _ in range(stop):
        odd = x[-1] % 2
        word += "EO"[odd]
        x.append(step(x[-1], 1))
        g.append(g[-1] * Q(1 + 2*odd, 2))
    return x, g, word


def windows_and_tails(limit):
    count = shifts = 0
    for w, rank, a, b, den in windows(limit):
        count += 1
        n = len(w)
        start = (-b*pow(a, -1, den)) % den
        x, g, bits = trace(start, n)
        assert bits == w and g[-1] == Q(a, den)
        assert Q(b, den) >= Q(rank, 3)

        # Attach a formal all-odd tail (no integer escape assumption).
        K = Q(x[n]+1)/g[n]
        F = Q(3)
        even = Q(0)
        odd = Q(3)
        product = Q(1)
        for i in reversed(range(n+1)):
            if i < n:
                ratio = g[i]/g[i+1]
                even = int(w[i] == "E") + ratio*even
                odd = int(w[i] == "O") + ratio*odd
                F = 1 + ratio*F
                product *= F/(F-1)
            D = K*g[i]-x[i]
            assert D == odd/3 == 1+even
            assert F == 4*D-1 == odd+even
            assert g[n]/g[i] == 3*product/F

        # Compare congruences with directly stepping every possible start.
        for K in (Q(7, 2), Q(8)):
            lo, hi = b//den+1, int(K*a/den)
            for z in range(-5, 6):
                first = lo + ((b*pow(den, -1, a)+z)-lo) % a
                from_balls = {(den*(t-z)-b)//a for t in range(first, hi+1, a)}
                direct = set()
                for m in range(-5, 14):
                    if m % den != start:
                        continue
                    y, _, letters = trace(m, n)
                    assert letters == w
                    if -m*g[n] < z <= K*g[n]-y[n]:
                        direct.add(m)
                assert from_balls == direct
                shifts += 1
    print("eligible words, word/cutoff/shift comparisons", count, shifts)


def tie_scan(limit):
    first = defaultdict(list)
    for m in range(1, limit+1, 2):
        y, num, n, p, high = m, 1, 0, 0, 0
        stack = [(1, 0)]
        while True:
            if y % 2:
                num *= 3
                p += 1
            y = step(y, 1)
            n += 1
            if num <= 2**n or y*2**n > num*limit:
                break
            while (stack[-1][0] << n) > (num << stack[-1][1]):
                stack.pop()
            rank = len(stack)
            stack.append((num, n))
            if rank > high:
                assert rank == high+1 and y % 3 == 2
                high = rank
                v = (y & -y).bit_length()-1
                z = y >> v
                score = Q(y << n, num)
                assert score.denominator == 3**p
                assert score.numerator == z << (n+v)
                first[score].append((m, rank, n, y, (n+v, p, z)))
                if high == 64:
                    break
    ties = [rows for rows in first.values() if len(rows) > 1]
    for rows in ties:
        assert len({row[-1] for row in rows}) == 1
        for m, rank, n, y, (date, p, z) in rows:
            x, g, w = trace(m, date)
            assert x[n] == y and x[-1] == z and w.count("O") == p
            assert all(c == "E" for c in w[n:])
    same = [rows for rows in ties if len({r[1] for r in rows}) < len(rows)]
    print("first hits, repeated scores, repeated score at same rank",
          sum(map(len, first.values())), len(ties), len(same))
    if same:
        print("first example (start, rank, step, endpoint, (date, odds, odd state))",
              same[0])


def lifted_tie():
    """A common extension can erase a difference in rank offsets."""
    from ladders import parse, realize
    z = 233248473821
    extension = "OEOE" + "O"*12
    base, _ = realize(extension)
    period = 2**(len(extension)-1)
    k = ((base-z)//2 * pow(3**22, -1, period)) % period
    assert k == 31570
    scores = set()
    for m, r in ((127694167035, 4), (127694167039, 2)):
        start = m + (k << 35)
        x, g, w = trace(start, 50)
        assert x[34] == z+2*3**22*k and w[34:] == extension
        assert all(v > 1 for v in g[1:])
        ranks = [len(parse(w[:i])) for i in range(51)]
        assert ranks[34] == r and ranks[38] == 1
        assert max(ranks[:-1]) < 13 and ranks[-1] == 13
        assert x[-1] == 144624189649537961
        scores.add(x[-1]/g[-1])
        print("lift, meeting state, rank-13 endpoint", start, x[34], x[-1])
    assert len(scores) == 1


if __name__ == "__main__":
    windows_and_tails(11)
    tie_scan(100000)
    lifted_tie()
