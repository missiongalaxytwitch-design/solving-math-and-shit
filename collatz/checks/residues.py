"""Recover all minimum-excess residue classes for the published 207 pairs.

Run python collatz/checks/residues.py after the all-depths check.
"""
import csv
from fractions import Fraction
from pathlib import Path

from ascent import T, suffixes, witness


def minimal_references(b, k, h, words):
    power = 3**b
    # At a minimum there is room for only one integer r (see Note 002).
    r = ((3**(b+h) - 1) // 2**h).bit_length() - 1
    if r < 1 or 2**(r+h-1) < 3**(b+h-1):
        raise ValueError("No candidate r in the minimum interval")
    modulus = 3**h
    classes = {}
    for w in range(1, (2**r-1)//power + 1):
        if w % 3 == 2:
            continue
        u, p = w, 0
        for _ in range(r):
            p += u % 2
            u = T(u)
        for length, ell, word in words.get(u, ()):
            if length != k or p != b + ell:
                continue
            N0 = (-(w + 1) * pow(2**r, -1, modulus)) % modulus
            if N0 in classes or N0 % 3 == 0:
                raise ValueError("Unexpected residue collision or nonunit")
            if 2**h * (w + 1) >= modulus:
                raise ValueError("Check the finite size threshold for this class")
            n, m = witness(b, k, (h, w, r, word))
            if (n // power) % modulus != N0:
                raise ValueError("Witness did not match its class")
            classes[N0] = (w, r, word, n, m)
    return classes


def main():
    directory = Path(__file__).resolve().parents[1] / "data"
    with (directory / "all-depths.csv").open(encoding="ascii", newline="") as fp:
        cells = list(csv.DictReader(fp))
    words = suffixes(max(int(cell["k"]) for cell in cells))
    rows = []
    for cell in cells:
        b, k, h = (int(cell[t]) for t in ("b", "k", "h"))
        classes = minimal_references(b, k, h, words)
        if not classes or int(cell["w"]) != min(x[0] for x in classes.values()):
            raise ValueError("Minimum witness disagrees with all-depths table")
        share = Fraction(len(classes), 2 * 3**(h-1))
        for N0, (w, r, suffix, n, m) in sorted(classes.items()):
            rows.append((b, k, h, w, r, suffix, N0, 3**h, len(classes),
                         share.numerator, share.denominator, n, m))
    with (directory / "residues.csv").open("w", encoding="ascii", newline="") as fp:
        out = csv.writer(fp, lineterminator="\n")
        out.writerow(("b", "k", "h", "w", "r", "suffix", "N_residue", "modulus",
                      "cell_classes", "share_num", "share_den", "n", "m"))
        out.writerows(rows)
    print("Cells:", len(cells), "Class witnesses:", len(rows))
    print("Most classes in one cell:", max(row[8] for row in rows))


if __name__ == "__main__":
    main()
