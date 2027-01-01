"""Upper and lower bounds for the natural density of H(n) = 3.

All comparisons and error bounds use integers or fractions.
Run python collatz/checks/third.py from the repository root.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def branches():
    """Minimal representatives for the inverse gaps with periods 18,6,2."""
    for gaps in product(range(1, 19), range(6), range(2)):
        s = 1
        for gap in gaps:
            s, remainder = divmod((s << (gap + 1)) + 1, 3)
            if remainder:
                break
        else:
            yield gaps


def total():
    return sum(F(1, 4**sum(t)) for t in branches()) / prod(
        1 - F(1, 4**p) for p in (18, 6, 2))


def small_branches(limit):
    """List the offsets in the part of the series evaluated individually."""
    def extend(s, ell, level):
        if level == 3:
            yield ell, s
            return
        for gap in range(int(level == 0), limit - ell + 1):
            z, rem = divmod((s << (gap+1)) + 1, 3)
            if not rem:
                yield from extend(z, ell+gap, level+1)
    return list(extend(1, 0, 0))


def first_crossings(ell, cap):
    """Return disjoint winning classes (odd depth, residue of Z).

    Stop a branch at its first gain > 2^ell. Remove duplicate or nested
    ternary classes as well. This handles the small earlier-meeting tests.
    """
    result = []
    for a in range(1, cap+1):
        # To cross at the a-th odd, the word has exactly this many evens.
        e = (3**a).bit_length()-1 - a - ell
        if e < 0 or 3**(a-1) > 2**(a-1+e+ell):
            continue
        residues = set()
        for positions in combinations(range(1, a+e), a-1):
            if any(3**(i+1) > 2**(t+ell) for i,t in enumerate(positions)):
                continue
            z = sum(3**i * pow(2, -t, 3**a)
                    for i,t in enumerate(positions+(a+e,))) % 3**a
            if all(z % 3**q != v for q,v in result):
                residues.add(z)
        result.extend((a,z) for z in sorted(residues))
    return result


def earlier(d):
    """Residues of n ruled out by a smaller visitor at n or 4n+1."""
    excluded = set()
    for ell,s in [(0,1), (2,3)]:
        for a,z in first_crossings(ell, d):
            n = ((z+s) * pow(2, -ell, 3**a) - 1) % 3**a
            excluded.update(range(n, 3**d, 3**a))
    return excluded


def tilted_prefix(d, L):
    """Counts of words at the d-th O, grouped by time and legal residue."""
    mod = 3**d
    hist = [Counter() for _ in range(L+1)]
    step = [pow(2,-j,mod) for j in range(L+1)]
    def extend(a, j, residue):
        if a == d:
            hist[j][residue] += 1
            return
        for t in range(j+1, L-(d-a)+2):
            extend(a+1, t, (residue+3**a*step[t]) % mod)
    extend(0,0,0)
    return hist


SCALE = 10**25


def continuation(ell, d, L, R):
    """Upward-rounded expectation of inverse squared overshoot at a crossing."""
    def ceildiv(x,y):
        return (x+y-1)//y

    # F(j,a) at virtual time j after a odd letters. At R charge 1 on misses.
    output = {}
    powers = [3**i for i in range(R+1)]
    next_row = []
    for j in range(R, d-1, -1):
        row = [0]*(j+1)
        for a in range(d,j+1):
            if powers[a] > 2**(j+ell):
                row[a] = ceildiv(SCALE << (2*(j+ell)), powers[a]**2)
            elif j == R:
                row[a] = SCALE
            else:
                row[a] = ceildiv(next_row[a]+3*next_row[a+1],4)
        if j <= L:
            output[j] = row[d]
        next_row = row
    return output


def upper(d=6, L=24, R=256, limit=20):
    if not 1 <= d <= 11 or not d <= L <= R:
        raise ValueError("bad limits")
    mod = 3**d
    kill = earlier(d)
    hist = tilted_prefix(d,L)
    weights = [3**d * 4**(L-j) for j in range(L+1)]
    timeout = 4**L - sum(sum(hist[j].values()) * weights[j] for j in range(d,L+1))
    # Charge the omitted large ell terms at their full 4^-ell bound.
    bound = total()
    offsets = small_branches(limit)
    for ell in sorted({ell for ell,s in offsets}):
        if 3**d >= 2**(ell+d):
            raise ValueError("prefix may already have crossed")
        dp = continuation(ell,d,L,R)
        for ell_s,s in offsets:
            if ell_s != ell:
                continue
            # A class of n fixes Z=2^ell(n+1)-s at the same precision.
            forbidden = {((n+1)*2**ell-s) % mod for n in kill}
            charge = timeout * SCALE
            for j in range(d,L+1):
                allowed = sum(count for z,count in hist[j].items() if z not in forbidden)
                charge += weights[j] * allowed * dp[j]
            bound -= F(4**L * SCALE - charge, 4**(L+ell) * SCALE)
    return bound / 8


def stopped(root, depth, cap):
    """Maximum gain through depth, plus kept and omitted squared-gain sums."""
    kept, omitted = Counter(), Counter()
    stack = [(root, 0, 0)]
    while stack:
        y, a, e = stack.pop()
        if 4 * 3**a > 9 * 2**(a+e):
            return None
        if a == depth:
            kept[e] += 1
            continue
        if y % 3 == 0:
            continue
        gap = 2 - y%3
        while e + gap <= cap:
            stack.append((((y << (gap+1))-1)//3, a+1, e+gap))
            gap += 2
        omitted[a+1,e+gap] += 1
    main = sum(F(count * 9**depth, 4**(depth+e)) for e,count in kept.items())
    rest = sum(count*F(9**a,4**(a+e))*F(16,15)*F(12,5)**(depth-a)
               for (a,e),count in omitted.items())
    return main, rest


def example_bound():
    # n=3695175+8*3^12*i has y=T^2(n)=8314145+3^14*i*2.
    n, m = 3695175, 3645439
    def replay(x, length):
        track = [x]
        for _ in range(length):
            x = (3*x+1)//2 if x%2 else x//2
            track.append(x)
        return track
    path = replay(m,22)
    if not (path[-1] == replay(n,3)[-1] and sum(v%2 for v in path[:-1]) == 15
            and path[-2]%2 == 0 and m<n and 2**22 < 8*3**12):
        raise ValueError("visitor construction")
    depth, cap = 14, 23
    root = replay(n,2)[-1]
    if 3**depth >= 2**(depth+cap+1):
        raise ValueError("omitted part may win")
    main, rest = stopped(root,depth,cap)
    return (1-F(16,81)*(main+rest))/(8*3**12)


def lower_classes(cap=18, budget=19):
    # (odd count, ternary class of n) for a winning side path.
    cells = set()
    for ell,s in small_branches((3**cap).bit_length() - 1 - cap):
        for a,z in first_crossings(ell, cap):
            n = ((z+s)*pow(2,-ell,3**a)-1) % 3**a
            cells.add((a,n))
    disjoint = []
    bound = F(0)
    credited = 0
    for a,n in sorted(cells):
        if any(n % 3**q == v for q,v in disjoint):
            continue
        disjoint.append((a,n))
        depth = a+2
        if 3**depth >= 2**(depth+budget+1):
            raise ValueError("omitted part may win")
        root = (9*n+5)*pow(4,-1,3**depth) % 3**depth
        result = stopped(root,depth,budget)
        if result is not None:
            gain = 1-F(16,81)*sum(result)
            if gain > 0:
                credited += 1
                bound += gain/(8*3**a)
    return bound, len(disjoint), credited


if __name__ == "__main__":
    print("Gap vectors:", len(list(branches())), "Raw bound:", total()/8)
    print("Example lower bound:", example_bound())
    lo, cells, credited = lower_classes()
    hi = upper()
    print("Disjoint cells:", cells, "Credited:", credited)
    if not F(1051,10**9) < lo < hi < F(6837,10**9):
        raise ArithmeticError("Enclosure failed")
    print("Lower:", lo, "Upper:", hi)
    print("Approximate bounds:", float(lo), float(hi))
