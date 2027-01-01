"""Exact surplus bounds for a merger into the initial odd run of a Collatz orbit.

Python 3.9+, standard library. Run from the repository root:
    python collatz/checks/ascent.py > reproduced.csv
See collatz/notes/001-ascent.md for the proof and scope.
"""
from collections import defaultdict
import csv
import sys


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def suffixes(max_k):
    """Index legal reverse words by the positive offset u after k inverses."""
    by_offset = defaultdict(list)
    states = {(1, 2): "E"}  # the physical path must finish via an even input
    for k in range(1, max_k + 1):
        next_states = {}
        for (ell, d), reverse in states.items():
            by_offset[3**ell - d].append((k, ell, reverse[::-1]))
            next_states[ell + 1, 2 * d] = reverse + "E"
            if d % 3 == 1:
                next_states[ell, (2 * d + 1) // 3] = reverse + "O"
        states = next_states
    return by_offset


def solve(max_b=40, max_k=8, cap=20):
    """For each b,k find the smallest excess h <= cap over every eligible n."""
    offsets = suffixes(max_k)
    # Every h <= cap has w < (3/2)^cap and 2^r < 3^max_b * (3/2)^cap.
    limit = 3**cap
    max_w = (limit - 1) // 2**cap
    max_power = (limit * 3**max_b - 1) // 2**cap
    max_r = max_power.bit_length() - 1
    best = {}
    for w in range(1, max_w + 1):
        if w % 3 == 2:
            continue
        p, u = 0, w
        for r in range(1, max_r + 1):
            p += u % 2
            u = T(u)
            if p > max_b + max_k:
                break
            for k, ell, suffix in offsets.get(u, ()):
                b = p - ell
                if not 0 <= b <= max_b:
                    continue
                if 2**(r + cap) >= 3**(b + cap):
                    continue
                h = 1
                while 2**(r + h) >= 3**(b + h):
                    h += 1
                candidate = (h, w, r, suffix)
                key = (b, k)
                if key not in best or candidate < best[key]:
                    best[key] = candidate
    return best


def witness(b, k, result):
    """Choose a ternary unit N giving n=3^b N and exactly k initial odd steps."""
    h, w, r, suffix = result
    ternary, binary = 3**h, 2**(k + 1)
    first = (-(w + 1) * pow(2**r, -1, ternary)) % ternary
    second = ((2**k - 1) * pow(3**b, -1, binary)) % binary
    N = first + ternary * ((second - first) * pow(ternary, -1, binary) % binary)
    # Jump directly to the first representative strictly satisfying m < n.
    period = ternary * binary
    gap = 3**(b + h) - 2**(r + h)
    need = (2**h * (w + 1) - ternary) // gap + 1
    N += max(0, (need - N + period - 1) // period) * period
    n = 3**b * N
    m = (2**h * (2**r * N + w + 1)) // ternary - 1
    verify(n, m, b, k, result)
    return n, m


def verify(n, m, b, k, result):
    """Direct forward replay. No inverse-word or congruence search here."""
    h, w, r, suffix = result
    if not (0 < m < n and n % 3**b == 0 and n % 3**(b+1) != 0):
        raise ValueError("start or ternary valuation failed")
    y = n
    for _ in range(k):
        if y % 2 == 0:
            raise ValueError("short odd run")
        y = T(y)
    if y % 2:
        raise ValueError("run too long")
    x, odds = m, 0
    for i in range(h + r + k):
        odd = x % 2
        if i < h and not odd:
            raise ValueError("initial odd prefix failed")
        if i >= h + r and "EO"[odd] != suffix[i - h - r]:
            raise ValueError("suffix failed")
        odds += odd
        x = T(x)
    if x != y or odds != k + b + h or not suffix.endswith("E"):
        raise ValueError("meeting or odd-step count failed")


def main():
    max_b, max_k, cap = 40, 8, 20
    best = solve(max_b, max_k, cap)
    rows = csv.writer(sys.stdout, lineterminator="\n")
    rows.writerow(("b", "k", "h", "w", "r", "suffix", "n", "m", "j", "odd_steps"))
    for b in range(max_b + 1):
        for k in range(1, max_k + 1):
            if (b, k) not in best:
                rows.writerow((b, k, f">{cap}", "", "", "", "", "", "", ""))
                continue
            result = best[b, k]
            h, w, r, suffix = result
            n, m = witness(b, k, result)
            rows.writerow((b, k, h, w, r, suffix, n, m, h + r + k, k + b + h))


if __name__ == "__main__":
    main()
