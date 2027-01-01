"""Sharp bounds at strict records, Note 012. Pure integer arithmetic."""
from targets import step


def separation():
    # For any d with 2^d > 3^p, it suffices to check the first such d.
    for p in range(1, 257):
        q = 3**p
        d = q.bit_length()
        assert 2**d - q >= 2**(d-p) - 1
        assert p == 1 or 2**d - q > 2**(d-p) - 1
    # Large p: ln(2^d/3^p) > 1/(484*p^14).
    assert 2**257 > 968 * 257**14
    assert 2 * 257**14 > 258**14


def search(r):
    """Depth first over the signed tree. Words here run backwards."""
    best = "O" * r
    nodes = 0
    # The first E ends the initial string of O's. Track (s,3^p,2^d,word).
    stack = [(2, 3**r, 2**(r + 1), best + "E")]
    maximum = r
    while stack:
        s, den, num, word = stack.pop()
        if num >= den:
            continue
        nodes += 1
        if den > 3**maximum:
            assert word.endswith("O")
            best = word
            maximum = word.count("O")
        # At a multiple of 3, only E is available forever.
        if s % 3 == 0:
            continue
        stack.append((2*s, den, 2*num, word+"E"))
        if s % 3 == 1:
            stack.append(((2*s+1)//3, 3*den, 2*num, word+"O"))
    return maximum, best, nodes


def realize(word, q):
    """No use of the search state. Trace the inverse branches at a positive X-1."""
    assert q > 0 and q % 3
    A = word.count("O")
    endpoint = x = 3**A * q - 1
    for c in word:
        if c == "O":
            assert x % 3 == 2
            x = (2*x - 1)//3
        else:
            x *= 2
        assert 0 < x < endpoint
    y = x
    for c in reversed(word):
        assert (y % 2 == 1) == (c == "O")
        y = step(y, 1)
    assert y == endpoint
    return x, endpoint


def inspect(limit):
    """An independent enumeration on positive endpoint 3^limit-1, for small limits."""
    best = list(range(limit + 1))
    end = 3**limit - 1
    # Force the endpoint's exact initial reverse O count, then branch.
    for r in range(1, limit):
        x = end
        for _ in range(r):
            x = (2*x-1)//3
        stack = [(2*x, r)]
        while stack:
            x, p = stack.pop()
            if x >= end:
                continue
            best[r] = max(best[r], p)
            if p < limit:
                stack.append((2*x, p))
                if x % 3 == 2:
                    stack.append(((2*x-1)//3, p+1))
    return best


def shared_search(limit):
    """One tree shared by all terminal run lengths up to limit."""
    # need[e] is the least positive p for which 2^(p+e) < 3^p.
    need = [1]
    best = [(0, 1)] * (limit + 1)
    stack = [(1, 0, 0, 1)]
    visited = 0
    while stack:
        s, a, e, least = stack.pop()
        visited += 1
        if s % 2 and a > best[least][0]:
            best[least] = (a, s)
        if s % 3 == 0:
            continue
        if e + 1 == len(need):
            p = need[-1]
            while 2**(p + e + 1) >= 3**p:
                p += 1
            need.append(p)
        nxt = max(least, need[e+1] - a)
        if nxt <= limit:
            stack.append((2*s, a, e+1, nxt))
        # An extra inverse O reduces the ratio. Do not count the loop at 1.
        if s != 1 and s % 3 == 1:
            stack.append(((2*s+1)//3, a+1, e, least))
    for r in range(1, limit + 1):
        if best[r-1][0] > best[r][0]:
            best[r] = best[r-1]
    return best, visited


def witness(r, s):
    letters = []
    while s != 1:
        letters.append("O" if s % 2 else "E")
        s = step(s, -1)
    return "O"*r + "".join(reversed(letters))


def main():
    from argparse import ArgumentParser
    from sys import stderr
    parser = ArgumentParser()
    parser.add_argument("--limit", type=int, default=36, choices=range(1, 49))
    limit = parser.parse_args().limit
    separation()
    cross = inspect(24)
    best, visited = shared_search(limit)
    print("States in shared traversal:", visited, file=stderr)
    print("r,R(r),steps,minus_label,witness_start_q1,record_q1")
    for r in range(1, limit+1):
        a, s = best[r]
        A = a + r
        word = witness(r, s)
        assert word.endswith('O')
        if r <= 36:
            assert search(r)[0] == A
        if r <= 24:
            assert min(A, 24) == cross[r]
        p = 0
        for d, c in enumerate(word, 1):
            p += c == "O"
            assert 2**d < 3**p
            if c == "O" and d >= r:
                for q in (1, 2, 5, 7):
                    realize(word[:d], q)
        assert p == A and len(word) - len(word.lstrip("O")) == r
        m, x = realize(word, 1)
        print(r, A, len(word), s, m, x, sep=",")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
