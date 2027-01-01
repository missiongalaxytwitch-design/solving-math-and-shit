"""Exact finite checks for Note 018. Python 3.10+, no dependencies."""
from fractions import Fraction as F
from itertools import product
from cuts import example
from interruptions import affine, core, realize
from targets import step


def least_record(word, cut, copies=1, digits=1):
    """Smallest starting record for these successive gaps with k matched digits."""
    seed, _ = realize(word*copies)
    modulus = 2**(len(word)*copies)
    mod = 3**digits
    y = seed + modulus*((-1-seed)*pow(modulus, -1, mod) % mod)
    # An O into a strict high forces residue -1 mod 3.
    # For k>1 we additionally request -1 mod 3^k.
    for _ in range(2):
        prior = ((y+1)//mod)*2**digits - 1
        for _ in range(digits):
            assert 0 < prior < y and prior % 2
            prior = step(prior, 1)
        assert prior == y
        x = y
        first_low = first_z = None
        for r in range(copies):
            high, low = x, x
            for i, bit in enumerate(word):
                if i and x >= high:
                    break
                if i == cut:
                    z = x
                assert (x % 2 == 1) == (bit == "O")
                x = step(x, 1)
                low = min(low, x)
            else:
                assert x > high and z == 2*low and x % mod == mod-1
                if r == 0:
                    first_z, first_low = z, low
                    assert (x-y) % (2**((copies-1)*len(word))) == 0
                continue
            break
        else:
            return y, first_z, first_low
        y += mod*modulus
    raise AssertionError("No witness at this scale")


def partition(V, K):
    """Group entire runs in aligned powers of two, leaving one tail."""
    if V.startswith("EO"):
        blocks = ["E"+s for s in V.split("E")[1:]]
    else:
        blocks = [s+"O" for s in V.split("O")[:-1]]
    h = len(blocks)
    q = 1 << ((h//K).bit_length()-1)
    parts = ["".join(blocks[i:i+q]) for i in range(0, h, q)]
    assert "".join(parts) == V
    assert len(parts) <= 2*K+1 and len(set(parts)) <= 6
    return parts


def check_expansion(parts, x):
    # M = inverse multiplier at a piece boundary. Store each offset once.
    M = F(1)
    correction = F(0)
    coordinates = {}
    z = x
    for part in parts:
        a, b, u = affine(part)
        if b:
            coordinates[part] = F(b, a)
        correction += M*F(b, a)
        M *= F(u, a)
        z, rem = divmod(a*z+b, u)
        assert not rem and z > 0
    assert x + correction == M*z
    for w, v in coordinates.items():
        assert core(v.numerator) == core(affine(w)[1])


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for bits in product("OE", repeat=9):
        w = "".join(bits)
        x, _ = realize(w)
        for width in (1, 2, 3, 4, 5, 9):
            check_expansion([w[i:i+width] for i in range(0, 9, width)], x)
    print("stride,odds,steps,least_high_bits,low_bits,matched_digits,"
          "matched_bits,triple_bits,triple_matched_bits,blocks,distinct,distinct_length")
    for stride in (1, 2):
        for target in (128, 256, 512, 1024, 2048, 4096, 8192):
            p = target
            while (result := example(p, stride=stride)) is None:
                p += 1
            w, cut, _, digits = result
            y, z, low = least_record(w, cut)
            match = least_record(w, cut, 1, digits)[0]
            triple = least_record(w, cut, 3)[0]
            tripmatch = least_record(w, cut, 3, digits)[0]
            assert y <= match and triple <= tripmatch
            V = w[cut:]
            assert len(V) == p
            for K in (1, 2, 4, 8):
                left = partition(w[:cut], K)
                right = partition(V, K)
                parts = left + right
                check_expansion(parts, y)
                check_expansion(right, z)
            unique = set(parts)
            print(stride, p, len(w), y.bit_length(), low.bit_length(),
                  digits, match.bit_length(), triple.bit_length(),
                  tripmatch.bit_length(), len(parts), len(unique),
                  sum(map(len, unique)), sep=",")


if __name__ == "__main__":
    main()
