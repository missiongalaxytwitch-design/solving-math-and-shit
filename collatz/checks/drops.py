"""Exact checks of the cost bound and sample values for Note 019."""
from math import expm1, log2
from interruptions import affine, core
from targets import step


def verify_gap(values):
    # The starting high and final high are both included.
    start, end, low = values[0], values[-1], min(values)
    d = len(values)-1
    assert d >= 2 and max(values[1:-1]) < start < end
    word = "".join("O" if x % 2 else "E" for x in values[:-1])
    a = d-len(word.lstrip("E"))
    b = d-len(word.rstrip("O"))
    assert a >= 1 and b >= 1 and a+b <= d
    middle = word[a:d-b]
    s, B, u = affine(middle)
    last = values[d-b]
    assert s*values[a]+B == u*last
    assert 3**b*(last+1) == 2**b*(end+1)
    cost = core(B) if B else 1
    # Both the untrimmed and trimmed versions use only integer arithmetic.
    assert cost*(low+1) <= (len(middle)+1)*u*(last+1)
    assert cost*2**a*3**b*(low+1) <= (d-a-b+1)*2**d*(end+1)
    # S is positive exactly under this last comparison.
    positive = start+1 > (low+1)*2**a*3**b
    S = log2((start+1)/(low+1)) - a - b*log2(3)
    if abs(S) > 1e-9:
        assert positive == (S > 0)
    return positive


def sample(limit):
    # Count actual ordered pairs only once even if several seeds reach them.
    gaps = set()
    positive = 0
    longest = (0, 0, 0)
    for seed in range(1, limit+1):
        x = seed
        path = [x]
        seen = set()
        for _ in range(256):
            if x in seen:
                break
            seen.add(x)
            x = step(x, 1)
            path.append(x)
            if x <= path[0]:
                continue
            key = (path[0], x)
            if len(path) > 2 and key not in gaps:
                gaps.add(key)
                positive += verify_gap(path)
                longest = max(longest, (len(path)-1, *key))
            path = [x]
    return len(gaps), positive, longest


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    path = [49209]
    for _ in range(88):
        path.append(step(path[-1], 1))
    assert max(path[:4]) < path[4] == 83042 and path[-1] == 83501
    assert min(path[4:]) == 703 and verify_gap(path[4:])
    summary = sample(50000)
    assert summary == (14927, 30, (87, 110708, 125252))
    print("gaps, positive S, longest (steps, start, end)", summary)
    beta = log2(1.5)
    delta = beta/(1+beta)
    A = beta*delta/(1+delta)
    print("C, u, actual rate cap, running-maximum rate cap")
    for C in (2.5, 3, 4, 5, 10):
        u = expm1(1/C)/beta
        print(C, *(f"{z:.8f}" for z in
                   (u, A*(1-u)/(1+A*u), A/(1+A*u/delta))))


if __name__ == "__main__":
    main()
