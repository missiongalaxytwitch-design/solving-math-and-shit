"""Four-window affine cancellations and boundary checks for Note 021."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import log2
from interruptions import affine, core, realize
from targets import step


CLEAN = ("EOEO", "OEEO", "EEOO", "OOEE")
CARRY = ("EOOOE", "OOEOE", "EEOOO", "OEEOO")


def v2(x):
    assert x
    return (x & -x).bit_length()-1


def signed(xs):
    a, b, c, d = xs
    return a+b-c-d


def defect(words):
    values = list(map(affine, words))
    assert len(set((a, u) for a, _, u in values)) == 1
    return signed([b for _, b, _ in values])


def census(n):
    # An unordered pair of unordered pairs of distinct words. All weights equal.
    groups = defaultdict(list)
    for bits in product("EO", repeat=n):
        w = "".join(bits)
        groups[w.count("O")].append((w, affine(w)[1]))
    total = hidden = 0
    for group in groups.values():
        buckets = defaultdict(list)
        for (a, x), (b, y) in combinations(group, 2):
            for c, d in buckets[x+y]:
                assert len({a, b, c, d}) == 4
                total += 1
                if any((a[i]+b[i]).count("O") != (c[i]+d[i]).count("O")
                       for i in range(n)):
                    hidden += 1
            buckets[x+y].append((a, b))
    return total, hidden


def audit(blocks, lift=1):
    words = ["".join(row) for row in zip(*blocks)]
    n = len(words[0])
    xs = [realize(w)[0] for w in words]
    xs[0] += lift * (1 << n)
    z0 = signed(xs)
    total = F(z0)
    scale = F(1)
    date = previous = product_cost = 0
    min_abs = abs(z0)
    for block in blocks:
        D = defect(block)
        p, length = block[0].count("O"), len(block[0])
        assert abs(D) < 4 * 2**(length-p) * 3**p
        if D:
            weight = date + min(v2(D), length)
            assert previous <= weight <= date+length
            previous = weight
            term = scale*D/3**p
            assert v2(term.numerator)-v2(term.denominator) >= weight
            # The product at infinity and 3, divided by the nominal 2-weight.
            cost = core(abs(D)) << max(0, v2(D)-length)
            assert cost == core(abs(D)) * 2**(date+v2(D)-weight)
            product_cost += log2(cost)
            total += term
        for column in zip(*block):
            assert "".join("EO"[x % 2] for x in xs) == "".join(column)
            xs = [step(x, 1) for x in xs]
        scale *= F(2**length, 3**p)
        date += length
        z = signed(xs)
        assert total == scale*z
        min_abs = min(min_abs, abs(z))
    assert date == n
    return n, z0, signed(xs), min_abs, product_cost


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert [affine(w)[1] for w in CLEAN] == [14, 11, 20, 5]
    assert defect(CLEAN) == 0 and defect(CARRY) == -64
    assert audit([CLEAN], lift=0) == (4, 0, 0, 0, 0)
    assert audit([CLEAN]) == (4, 16, 9, 9, 0)
    assert audit([CARRY], lift=0) == (5, -32, -29, 29, 1)
    xs = [27]
    for _ in range(64):
        xs.append(step(xs[-1], 1))
    starts = (8, 23, 39, 60)
    words = tuple("".join("EO"[x % 2] for x in xs[i:i+4]) for i in starts)
    z0, z4 = [signed([xs[i+t] for i in starts]) for t in (0, 4)]
    assert words == CLEAN and (z0, z4) == (-2992, -1683)
    assert 16*z4 == 9*z0
    print("one path from 27", starts, z0, z4)
    print("length, equal sums, unequal column counts")
    for n in range(1, 11):
        print(n, *census(n))
    cases = 0
    library = (CLEAN, CARRY, ("EO", "OE", "EO", "EO"),
               ("EOO", "OOE", "OEO", "OEO"))
    for blocks in product(library, repeat=6):
        assert audit(blocks, lift=4)[3] > 0
        cases += 1
    print("six-block checks", cases)
    for k in (1, 2, 16, 128, 1024):
        length, initial, final, smallest, cost = audit([CLEAN]*k)
        # The minimal representatives need not always sum to zero exactly.
        assert initial and initial % 2**length == 0 and smallest
        assert 2**length * final == 9**k * initial and cost == 0
        print("clean copies, steps, start bits, end bits",
              k, length, initial.bit_length(), final.bit_length())


if __name__ == "__main__":
    main()
