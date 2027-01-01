"""Classify every (b,k) attainable at excess h <= 20, without bounding b or k.

Run from the root: python collatz/checks/all_depths.py
The independent finite-box scan in ascent.py is a cross-check on the overlap.
"""
import csv
from pathlib import Path

from ascent import solve, witness


def recover(u):
    """Invert u=3^ell-d. The negative shortcut orbit fixes the whole suffix."""
    power, ell = 3, 1
    while power <= u:
        power *= 3
        ell += 1
    d = power - u
    if d < 2:
        return None
    left, suffix = ell, ""
    while d > 1:
        if d > 2**left:
            return None
        if d % 2 == 0:
            d //= 2
            left -= 1
            suffix += "E"
        else:
            d = (3 * d - 1) // 2
            suffix += "O"
    return (ell, suffix) if left == 0 else None


def classify(cap=20, safety_limit=10000):
    """Fail closed if any small reference has not been exhausted."""
    best = {}
    count = longest = 0
    for w in range(1, (3**cap - 1) // 2**cap + 1):
        if w % 3 == 2:
            continue
        count += 1
        u, p = w, 0
        for r in range(1, safety_limit + 1):
            if u % 2 == 0:
                u //= 2
            else:
                u = (3 * u + 1) // 2
                p += 1
            # At 1, ell=1. Following a lap multiplies 2^r/3^(p-1) by 4/3.
            # No offset is possible at 2. Stop only once no later 1 can qualify.
            if u == 1 and 2**(r + cap) >= 3**(p - 1 + cap):
                longest = max(longest, r)
                break
            word = recover(u)
            if word is None:
                continue
            ell, suffix = word
            b = p - ell
            if b < 0:
                continue
            for h in range(1, cap + 1):
                if 2**(r + h) < 3**(b + h):
                    key = b, len(suffix)
                    candidate = h, w, r, suffix
                    if key not in best or candidate < best[key]:
                        best[key] = candidate
                    break
        else:
            raise RuntimeError(f"Unresolved reference w={w}. No complete result.")
    return best, count, longest


def main():
    result, count, longest = classify()
    restricted = {key: value for key, value in result.items()
                  if key[0] <= 40 and key[1] <= 8}
    if restricted != solve():
        raise ValueError("The finite-box and all-depth searches disagree")
    path = Path(__file__).resolve().parents[1] / "data" / "all-depths.csv"
    rows = []
    for (b, k), entry in sorted(result.items()):
        h, w, r, suffix = entry
        n, m = witness(b, k, entry)
        rows.append((b, k, h, w, r, suffix, n, m, h+r+k, k+b+h))
    with path.open("w", encoding="ascii", newline="") as stream:
        output = csv.writer(stream, lineterminator="\n")
        output.writerow(("b", "k", "h", "w", "r", "suffix", "n", "m", "j", "odd_steps"))
        output.writerows(rows)
    print("Reference starts:", count, "Longest reference replay:", longest)
    print("Pairs:", len(rows), "Maximum b:", max(b for b,k in result),
          "Maximum k:", max(k for b,k in result))
    print("Overlap matched:", len(restricted), "pairs across 328 cells")
    print("All (b,k,h) with minimum h <= 10:")
    print([row[:3] for row in rows if row[2] <= 10])


if __name__ == "__main__":
    main()
