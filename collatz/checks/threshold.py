"""Integer checks for the logarithmic extension in Note 006."""
from fractions import Fraction as F


def constants():
    # 2.7 < c = log_{3/2} 3 < 11/4, a = log_c 8 < 2.1.
    assert F(3, 2)**27 < 3**10 and F(3, 2)**11 > 3**4
    low = F(27, 10)
    assert low**21 > 8**10
    assert 3/low**2 + 1/low + 2/(low - 1) < 2
    # Cycle coefficient at t >= 3r - a log_2 r + 14. Square and
    # simplify the target to (128*4/30)^2 / 50 > 2^(21/10).
    assert (F(128 * 4, 30)**2 / 50)**10 > 2**21
    # Regular negative and positive signs.
    q = F(13, 9)
    assert q**84 < 2**45  # q^(21/10) < 2^(9/8)
    assert (q**2 / 2)**8 > F(29, 28)**9
    assert 57**2 < 4 * 2 * 28**2
    assert (F(12, 13) * q**14 / 5)**8 > 14**9
    assert F(8, 9) * 2**12 > 50**2
    assert F(7, 48) - F(2, 25) == F(79, 1200)
    assert F(4622, 10000) - F(2, 25) > F(382, 1000)


def thresholds(r):
    """Return (cycle even lower bound, regular t, cycle t, combined t)."""
    if not isinstance(r, int) or r < 1:
        raise ValueError("r must be a positive integer")
    e = 3
    while r * 4**e >= 2 * 11**e:
        e += 1

    def regular(t):
        return 12 * 13**(t - r) >= 65 * 9**(t - r) * 2**r

    lo, hi = r, 3 * r + 20
    assert not regular(lo) and regular(hi)
    while hi - lo > 1:
        t = (lo + hi) // 2
        if regular(t):
            hi = t
        else:
            lo = t
    cycle = 3 * r - 3 * e + 12
    return e, hi, cycle, min(3 * r, max(hi, cycle))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    constants()
    print("r, cycle even floor, regular t, cycle t, combined sufficient t")
    for r in (12, 32, 100, 128, 512, 1000, 4096, 10000):
        print(r, *thresholds(r))
