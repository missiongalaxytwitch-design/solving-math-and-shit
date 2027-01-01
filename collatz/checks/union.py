"""Compute the union of all even-entry classes through excess 12.

From the repository root run python collatz/checks/union.py (Python 3.9+).
The reference scan and the inverse audit have different search directions.
"""
from collections import defaultdict
import csv
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from all_depths import recover
from ascent import T
from inverse_audit import audit


H = 12
MOD = 3**H


def references():
    """Every possible cut immediately after odd number h of the visitor."""
    for w in range(1, (MOD-1)//2**H + 1):
        if w % 3 == 2:
            continue
        u, p = w, 0
        for r in range(1, 10001):
            p += u % 2
            u = T(u)
            if u == 1 and 2**(r+H) >= 3**(p-1+H):
                break
            pair = recover(u)
            if pair:
                ell, suffix = pair
                b = p - ell
                if b >= 0 and 2**(r+H) < 3**(b+H):
                    yield b, len(suffix), w, r
        else:
            raise ArithmeticError("Reference not exhausted", w)


@lru_cache(None)
def offsets(h, e):
    """Affine offsets for all words of length h+e ending in the h-th O."""
    last = h + e - 1
    return tuple(2**last + sum(2**i * 3**(h-1-j) for j, i in enumerate(positions))
                 for positions in combinations(range(last), h-1))


def locations():
    cells = defaultdict(set)
    checks = 0
    for b, k, w, r in references():
        for h in range(1, H + 1):
            modulus = 3**h
            for e in range(h):
                if 2**(r+h-e) >= 3**(b+h-e):
                    break
                scale = 2**(r+h+e)
                delta = scale - 3**(b+h)
                if delta > 0 and delta + 2**(h+e)*w >= 2**e * (modulus-2**h):
                    continue
                inv = pow(scale, -1, modulus)
                for B in offsets(h, e):
                    intercept = 2**(h+e) * w - B
                    residue = (-intercept * inv) % modulus
                    if residue % 3 == 0:
                        raise ArithmeticError("Nonunit lift")
                    if delta > 0:
                        checks += 1
                        # Even the smallest positive representative must fail.
                        if delta * residue + intercept < 0:
                            raise ArithmeticError("Check binary lift", b,k,h,w,r,e,B)
                    else:
                        cells[b,k,h].add(residue)
    return cells, checks


def main():
    hits, checked = locations()
    independent = audit()
    by_cell, rows = {}, []
    for b,k in sorted({(b,k) for b,k,h in hits}):
        union = set()
        for h in range(1, H+1):
            current = hits.get((b,k,h), ())
            for residue in current:
                union.update(range(residue, MOD, 3**h))
            if current:
                rows.append((b,k,h,len(current),len(union),2*3**(H-1)))
        by_cell[b,k] = union
    for (b,k), expected in independent.items():
        actual = by_cell.get((b,k), set()) if k else set().union(
            *(by_cell.get((b,i), set()) for i in (1,2,3)))
        if len(actual) != expected:
            raise ArithmeticError("Searches disagree", b,k,len(actual),expected)
    path = Path(__file__).resolve().parents[1] / "data" / "union-12.csv"
    with path.open("w", encoding="ascii", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(("b","k","h","classes_at_h_mod_3powh","union_through_h_mod_3pow12",
                      "eligible_units_mod_3pow12"))
        out.writerows(rows)
    print("Cells:", len(by_cell), "Inverse comparisons:", len(independent))
    print("Individual positive-slope-difference tests:", checked)
    print("Overlapping unit residues at b=2, k=1 and 2:",
          sorted(by_cell[2,1] & by_cell[2,2]))
    for b in sorted({b for b,k in by_cell}):
        sets = [by_cell.get((b,k), set()) for k in (1,2,3)]
        print(b, *(len(s) for s in sets), len(set.union(*sets)))


if __name__ == "__main__":
    main()
