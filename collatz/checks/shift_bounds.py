"""Integer certificates for Note 005. Run with Python 3.9+ and assertions on.

The M,W recursions and the shift truncation are from Avitia, paper 484,
section 4. We certify them by checking inequalities on every ternary row.
No calculation of a Collatz stopping time is assumed to halt.
"""
from fractions import Fraction as Q

RANK, CAP = 12, 10
SCALE = 1 << 40


def tables(rank):
    """Maximal gain scaled by 4**b, squared weight rounded up on SCALE."""
    M, W = [1], [SCALE]
    for b in range(1, rank + 1):
        q, unit = 3**b, 4**b
        m, w = [unit] * q, [0] * q
        # Scan backwards on the doubling cycle. Start with a safe upper
        # weight and warm up for two laps or at least 40 steps.
        y = 1
        period = 2 * (q // 3)
        x, cost = unit, q * SCALE
        for _ in range((2 + 40 // period) * period):
            if y % 3 == 2:
                v = (2 * y - 1) // 3 % (q // 3)
                x = max(unit, x // 2, 6 * M[v])
                cost = (cost + 9 * W[v] + 3) // 4
            else:
                x, cost = max(unit, x // 2), (cost + 3) // 4
            m[y], w[y] = x, cost
            y = (y + q * (y % 2)) // 2
        # These checks suffice regardless of the details of the scan.
        for y in range(q):
            z = (2 * y) % q
            rhs, mass = max(2 * unit, m[z]), w[z]
            if y % 3 == 2:
                v = (2 * y - 1) // 3 % (q // 3)
                rhs = max(rhs, 12 * M[v])
                mass += 9 * W[v]
            assert 2 * m[y] == rhs
            assert 4 * w[y] >= mass
        M, W = m, w
    return M, W


def roots(cap):
    """List (odd magnitude, even count, odd count) through cap evens."""
    for s in range(1, 2**cap + 1, 2):
        x, f, a = s, 0, 0
        while x != 1 and f <= cap:
            if x % 2:
                x, a = (3 * x - 1) // 2, a + 1
            else:
                x, f = x // 2, f + 1
        if x == 1 and f <= cap:
            yield s, f, a


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    M, W = tables(RANK)
    q = len(M)
    S = list(roots(CAP))
    assert len(S) == 30
    tests = sorted((f + d, s) for s, f, a in S for d in range(CAP + 1 - f))
    assert len(tests) == 90
    # These tests are present whenever W begins EO and t >= 2.
    pair = sorted((f + d, s) for s, f, a in S for d in (0, 1) if a <= 2 + d)
    # The rise alone uses just shift d=0.
    rise = sorted((f, s) for s, f, a in S)
    unit = SCALE * 4**CAP

    def lower(rows):
        total = safe = 0
        for n in range(q):
            credit = unit
            for h, s in rows:
                y = (((n + 1) << h) - s) % q
                if M[y] > 1 << (2 * RANK + h):
                    break
                credit -= W[y] << (2 * (CAP - h))
            else:
                safe += 1
                total += max(0, credit)
        return safe, Q(total, unit * q)

    def upper(rows):
        return sum(all(M[(((n + 1) << h) - s) % q] <= 1 << (2 * RANK + h)
                       for h, s in rows) for n in range(q))

    tail = Q(1, 2**(CAP + 1))
    omitted = Q(4, 3) * (tail + Q(len(S), 4**(CAP + 1)))
    safe, raw = lower(tests)
    all_shifts = raw - omitted
    just_rise = lower(rise)[1] - tail
    pair_count = upper(pair)
    pair_upper = Q(pair_count, q)
    print("Roots, tests, classes without an early crossing:", len(S), len(tests), safe)
    print("All shifts lower:", all_shifts, float(all_shifts))
    print("Rise alone lower:", just_rise, float(just_rise))
    print("EO upper:", pair_count, "/", q, float(pair_upper))
    leak = Q(4, 3) * (Q(1, 64) + Q(1, 18))
    assert leak == Q(41, 432)
    assert Q(7, 48) - leak == Q(11, 216) > Q(1, 20)
    print("Worst-case lower after the deduction:", float(all_shifts - leak))
    assert pair_count == 262731 and safe == 259220
    assert just_rise > Q(1, 2) > pair_upper
    assert all_shifts > Q(4622, 10000)


if __name__ == "__main__":
    main()
