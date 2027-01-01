"""Independent shortcut inverse-tree audit. Run with Python 3.9+.

Condition on v3(n)=b and v2(n+1)>=k. For the union condition on
v2(n+1)>=3. Counts are among the 2*3**11 unit classes N=n/3**b mod 3**12.
"""

H = 12
MOD = 3**H
DENOMINATOR = 2 * 3**(H - 1)


def classes(b, k):
    # At reverse depth j with a odd inverses the current value is
    # (2**j * 3**(k+b) * N + Q) / (2**k * 3**a).
    base, binary, ternary = k + b, 2**k, 3**b
    limit = base + H
    powers = [3**i for i in range(limit + 1)]
    unit_scale = powers[base]
    result = set()
    # E and O multiply (x+1) by >=3/2 and exactly 2/3 respectively.
    # Thus e+k<a is necessary for m<n, so e never exceeds b+H-1.
    stack = [(1, 0, 2 * (3**k - binary))]  # first reverse step must be E
    while stack:
        j, a, Q = stack.pop()
        e = j - a
        if e < b + H - 1:
            stack.append((j + 1, a, 2 * Q))
        if a < limit:
            # Invert O by (2*x-1)/3. Integrality at the deepest
            # node implies all ancestor tests, since 2 is a unit mod 3.
            q = 2 * Q - binary * powers[a]
            if a < base:
                viable = q % powers[a + 1] == 0
            else:
                viable = q % powers[base + 1] != 0
            if viable:
                stack.append((j + 1, a + 1, q))
        if e + k >= a:
            continue

        # The sign of D is that of the inverse slope minus one.
        # D*N + Q < 0 exactly when this predecessor is smaller than n.
        D = (unit_scale << j) - binary * powers[a] * ternary
        if D > 0 and D + Q >= 0:
            continue
        h = a - base
        if h <= 0:
            modulus, residues = 3, (1, 2)
        else:
            modulus = powers[h]
            residues = ((-Q // unit_scale * pow(2**j, -1, modulus)) % modulus,)
        for residue in residues:
            # Test the smallest admissible N by CRT. Monotonicity then
            # excludes finite exceptions, including those with slope >1.
            lift = (-1 - ternary * residue) * pow(ternary * modulus, -1, binary)
            N = residue + modulus * (lift % binary)
            if ternary * N == 1:
                N += modulus * binary
            if (D * N + Q < 0) != (D < 0):
                raise ArithmeticError("finite exception", b, k, j, a, N, D, Q)
            if D < 0:
                result.update(range(residue, MOD, modulus))
    return result


def audit():
    counts = {}
    for b in range(4):
        union = set()
        for k in (1, 2, 3):
            hit = classes(b, k)
            counts[b, k] = len(hit)
            union.update(hit)
        counts[b, 0] = len(union)
    return counts


if __name__ == "__main__":
    print(audit())
