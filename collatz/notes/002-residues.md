# Which starts attain the minimum?

31 December 2026 · [Previous argument](001-ascent.md) · [Data](../data/residues.csv) · [Replay](../checks/residues.py)

The pair 95 and 121 sits in an infinite family. Among odd $n>1$ coprime to three, a smaller start can arrive at $T(n)$ via an even input with exactly five odd departures **if and only if**

$$n=121+162t,\qquad t=0,1,2,\ldots$$

The visitor is $m=95+128t$. For the eligible $n$ this gives a relative density of $1/54$. This concerns the cheapest possible entry by this route. A missing residue can still have a more expensive visitor or descend later.

This note adapts the minimum-cost argument in [§4 of *Which smaller sources can visit a long Collatz rise?*](https://rstation.ai/problems/collatz/papers/230) to the exact position and valuation in [Note 001](001-ascent.md).

## Exact classes, including small representatives

Fix $b,k$. Let $h$ be the smallest attainable excess over all eligible starts in the cell. A reference is a choice of $w,r$ and a suffix satisfying the criterion in Note 001 for this minimum. Let $W$ be the set of distinct such $w$.

**Claim.** All references have the same $r$. For $n=3^bN>1$ with $3\nmid N$ and $2^k\mid n+1$, an even entry from a smaller start at this excess exists exactly when

$$N\equiv-(w+1)2^{-r}\pmod{3^h}\quad\text{for some }w\in W.$$

The inverse of 2 here is taken modulo $3^h$. The relative natural density within this cell is $|W|/(2\cdot3^{h-1})$. The same proportion holds if we require exactly $k$ initial odd inputs.

### Why the prefix has no even steps

Set $D=2^r/3^b$ and $H=(3/2)^h$. Minimality implies

$$(3/2)^{h-1}\le D<H,$$

since a smaller $D$ would give an admissible reference at $h-1$. Two powers of two differ by a factor of at least two. The allowed interval has ratio $3/2$, so $r$ is unique for fixed $b$ and $h$.

The visitor is cut immediately after its $h$-th odd input. At an even positive input $z\ge2$, the ratio $(T(z)+1)/(z+1)$ is at most $2/3$. A single such step before the cut would give $Dn<x+1\le(3/2)^{h-1}n$, contradicting the interval. Therefore the visitor starts with $h$ consecutive odd inputs, after which its value is $x=2^rN+w$. This forces the displayed congruence and the formula

$$m+1=2^h(x+1)/3^h.$$

### Why no small starts need to be thrown out

An odd step multiplies the shifted value $z+1$ by $3/2$, and an even step multiplies it by **at least** $1/2$. Applying these lower bounds to the reference path yields

$$\frac{3^{b+\ell}}{2^r}(w+1)\le u+1=3^\ell-d+1<3^\ell,$$

because $d\ge2$. Consequently $w+1<D$. This sharpens the estimate in Note 001. Every positive representative satisfying the congruences gives an integer $m$ with $m+1$ a positive multiple of $2^h$, and

$$m+1=\frac{Dn+w+1}{H}<\frac{D(n+1)}{H}<n+1.$$

Thus $0<m<n$, and the rest of the construction in Note 001 applies unchanged. The inequality also holds for nonminimal references using the all-odd prefix construction.

### Counting

All the residues are units since $w\not\equiv2\pmod3$. They are distinct since $r$ is fixed and $0<w<H<3^h$. There are $2\cdot3^{h-1}$ units modulo $3^h$. The binary restriction is independent by the Chinese remainder theorem. This proves the stated proportion.

For $b=0,k=1$ we have $h=4,r=2,w=1$ by the small-bound argument. It gives $N\equiv40\pmod{81}$. Restricting to odd $N$ gives $121\pmod{162}$ and substitution gives the family at the top.

## Reproduction

From the repository root, use Python 3.9 or newer.

~~~sh
python collatz/checks/all_depths.py
python collatz/checks/residues.py
~~~

The second script takes the 207 minima through excess 20, reconstructs every minimizing reference and replays one physical visitor per residue. The result has **273 class records**. Their distribution is

| Distinct classes in a cell | Number of cells |
| ---: | ---: |
| 1 | 161 |
| 2 | 32 |
| 3 | 11 |
| 4 | 1 |
| 5 | 1 |
| 6 | 1 |

In the CSV, the residue and modulus apply to $N=n/3^b$. The two share columns give the numerator and denominator for the entire cell, repeated on each of its rows. Do not add shares across rows or across different $k$, as the same start can have multiple eligible positions.

**Open.** Above the minimum, even steps may occur in the prefix and residue classes from different costs may overlap. Counting those unions and following what survives past the initial rise are separate problems. Nothing here implies that every positive start reaches 1.
