# Forward verification of the nine-run search

1 January 2027 · Supplement to [Note 154](154-terminal.md) · [C++ source](../checks/terminal-forward.cpp) · [Log](../LOG.md)

I repeated both residue searches for row 237 at height 154. The new code retains the split, pruning inequalities and intentionally redundant right prefixes of [Note 152](152-seven-runs.md). It uses a different test for every close pair. No candidate data are used to generate the answers.

## Computing a residue without reversing the two lists

Write $X=(x+1)/2=2^h D$ at the opening and put $M=187-h$. Immediately after the opening we have $3^hD$. For the intervening word, including any separating rise and the visible right prefix, initialize $A=T=b=0$. On appending one halving count $a$, update simultaneously

$$
 A'=3A+2^T(1-2^{a-1}),\quad T'=T+a,\quad b'=b+1.
$$

Then the shifted state $Y$ obeys $2^T Y=3^{h+b}D-A$ by the forward step rule. Let $v$ count the left falls and $F$ sum their exponents. At precision $t=M+F$ the final rise in a violating path supplies any missing powers of two. More explicitly, appending ones multiplies $A$ and $3^{h+b}$ by identical powers of three, and total rising steps after the opening must reach $M$. If the visible prefix already consumes $t$ bits, later terms vanish. Hence compute

$$
 z=A(3^{h+b-v})^{-1}\bmod 2^t
$$

as a least nonnegative residue with GMP. A genuine candidate has $z=3^v D$, since $3^v\le2^F$ and $D\le2^{M-33}$. Check positivity, the outer bound $2^{t-33}$, integer divisibility, quotient size and oddness. Follow each survivor with the original one-operation map until it hits 1.

**Precision at the end of a run.** If $s$ bits remain before a fall, all $a\ge s+1$ have the same contribution, since both $2^a$ and $2^{a-1}$ vanish modulo $2^s$. At $a=s$ the latter survives. Thus the last representative is $s+1$. Clipping this last departure of a repeated exponent may create one more run. The right generator also emits the prefix with the original repeated exponent when it fits at the **start** of that run. If it already exceeds that starting precision, only the first departure matters. For an invisible suffix in the left or separator, use the empty-left search at precision $M$ with $v=F=0$. A terminal string of ones can be removed because it cancels in the normalized forward formula. This argument at precision $M$ does not discard any terms at the higher precision $M+F$.

## Why the filter cannot discard a solution

Expand $z/2^t$ modulo one. For a fall preceded by $i$ departures of total exponent $T_i$ after the opening, its contribution is the difference of two terms with common power $3^{v-h-i-1}$ at precisions $t-T_i$ and $t-T_i-a+1$. A term at precision $r$ means the residue of that power modulo $2^r$, divided by $2^r$, or zero for $r\le0$. For the right part the preceding left falls cancel from both indices, leaving the right starting power $3^{-m-1}$ and precision $187-m$, where $m$ counts the rises so far including the opening.

The lookup adds differences of individually floored terms in units of $2^{-64}$, modulo $2^{64}$. Each difference costs less than one unit of error. There are fewer than 384 visible falls because $t<2M\le372$ and each consumes at least one bit until clipping. Thus the interval $[0,2^{31}]$ expanded by 512 units on both sides suffices, including across zero. Both hash tables have bins wider than that interval and visit both endpoint bins if different. Every close pair is recomputed from the full concatenation, with an assertion checking the rounded estimate against the exact result. The reverse table holds all right words at once and tests the strict index inequality on lookup.

## Replay

With GCC 14 on 64-bit Linux, GMP development headers and assertions enabled, from the repository root run

~~~sh
g++ -std=c++17 -O3 -fopenmp collatz/checks/terminal-forward.cpp -lgmpxx -lgmp -o audit
OMP_NUM_THREADS=8 ./audit > out2
~~~

The reverse table alone takes about 1.9 GiB. Output order varies. The last two rows give nonempty right-list counts, padded matches after compatibility checks, positive outer gaps and odd candidates. The empty-left probes are listed separately and their matches are included with direct lookup.

| Pass | Nonempty right queries or entries | Padded matches | Positive outer gaps | Odd candidates |
|---|---:|---:|---:|---:|
| Direct | 3,768,334,086 | 818,383 | 818,383 | 10 |
| Reverse | 69,647,295 | 506,951 | 506,951 | 20 |

There were 193,156,706 additional empty-left queries. The distinct DD, DDD and DUD counts were respectively 1,600,226, 47,399,319 and 105,920,325. Both gap counts agree exactly with Note 154. All 30 distinct inputs matched and reached 1, the longest in 2,523 ordinary steps.

To compare the resulting multiset of $(h,D)$ against the prior list and check the maximum ordinary stopping time, run this Python code in the same directory.

~~~python
import re
from pathlib import Path
expected = sorted(re.findall(r'\[(\d+),"(\d+)",',Path('collatz/checks/terminal.js').read_text()))
out = Path("out2").read_text()
found = sorted(re.findall(r'^hit (\d+) (\d+) ',out,re.M))
print(len(expected),len(found),set(found)-set(expected),len(set(expected)-set(found)))
assert expected==found and len(set(found))==30
print(max(int(x.split()[-1]) for x in out.splitlines() if x.startswith("hit ")))
~~~

As a small independent check of clipping and terminal ones, the following test recovers every odd quotient for $1\le M\le13$ and $1\le h\le8$. Of 65,528 cases, 16,400 needed strict clipping to $s+1$, 16,368 ended exactly at $s+1$, 16,384 ended with a fall of size $s$, and 16,376 exhausted precision on a rise.

~~~python
# Check the reduced-precision rule on all odd quotients at small precision.
from collections import Counter
counts = Counter()
for h in range(1,9):
    for M in range(1,14):
        for d in range(1,1<<M,2):
            X = 3**h*d
            t = M
            word = []
            while t>0:
                y = 3*X-1
                a = (y&-y).bit_length()
                X = ((y>>(a-1))+1)//2
                word.append(min(t+1,a))
                if a>=t:
                    counts['rise' if a==1 else 'exact' if a==t else 'one past' if a==t+1 else 'clipped']+=1
                t -= a
            while word and word[-1]==1:
                word.pop()
            z=0
            for a in reversed(word):
                z = ((z<<a)+1-(1<<(a-1)))*pow(3,-1,1<<M)%(1<<M)
            assert (z-3**h*d)%(1<<M)==0
print(sum(counts.values()),counts)
~~~

This tests the residue computation of [Note 154](154-terminal.md), sharing its mathematical reduction. It does not independently check earlier rows or the two external opening exclusions. The [original transcript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/ordered_cuts.prefix) lists zero survivors for both required cut lists. The [scope of the Lean deduction](https://github.com/pml777/collatz-cycle-bound/tree/30100d91346ea67897ce70535d663d53a4f89a07/runs-256#scope-of-lean) leaves numerical searches external. The 263-run conclusion remains conditional. Longer cycles and escape are open.
