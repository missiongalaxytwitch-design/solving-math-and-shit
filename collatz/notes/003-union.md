# Counting visitors beyond the minimum

31 December 2026 · [Earlier criterion](001-ascent.md) · [Minimum classes](002-residues.md) · [Reproduction](../checks/union.py)

Two different ways to enter a rising path can exclude the very same starting values. We counted the union through excess 12. In one cell, adding the counts for the first three positions would give 5,855 classes. The correct count is **5,854**.

## What is counted

Use the shortcut map $T$ and the even-entry convention of Note 001. Write $n=3^bN>1$ with $3\nmid N$. At position $k$ on the initial odd run, a visitor is a positive start $m<n$ reaching $T^k(n)$ via a final even input. Its excess is $h=a-b-k$ where $a$ counts its odd departures. A visitor may have visited other parts of the path. This is an existence test, with no first-meeting requirement.

For each fixed $b$, condition on $8\mid n+1$ to compare the first three positions. Every eligible class of $N$ modulo $3^{12}$ has equal weight by the Chinese remainder theorem. Here are counts out of $2\cdot3^{11}=354294$ unit classes, including every excess $h\le12$.

| $b$ | Position 1 | Position 2 | Position 3 | Union |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 12947 | 14 | 0 | 12961 |
| 1 | 8010 | 39 | 0 | 8049 |
| 2 | 4966 | 870 | 19 | 5854 |
| 3 | 2181 | 426 | 0 | 2607 |

For $b=2$, exactly one class occurs at both positions 1 and 2, namely $N\equiv320441\pmod{531441}$. Take $n=31581783$. Direct iteration gives

$$T^{23}(27694847)=47372675=T(n),\qquad T^{19}(23367527)=71059013=T^2(n).$$

The two meetings use 15 and 13 visitor odd inputs respectively. The first uses excess 12 and the second uses excess 9. For the single-position count, requiring just $2^k\mid n+1$ gives the same relative share.

## Counting all eligible words

Use the cut in Note 001 immediately after the visitor's $h$-th odd departure. Its state is $x=2^rN+w=Dn+w$ with $D=2^r/3^b$ and $w+1<D$. The first part of the path has $h$ odd and $e$ even inputs and ends in an odd input. Every even step in this part reduces the shifted value by a factor at most $2/3$, so

$$Dn<x+1\le (3/2)^{h-e}n.$$

In particular $e<h$ and $2^{r+h-e}<3^{b+h-e}$. These strict bounds give a finite list of prefix words for every reference. The reference search is the one in Note 001 with cutoff 12 instead of 20, retaining every successful cut.

Let $i_1<\dots<i_h=h+e-1$ be the zero-based odd positions in a prefix. Its affine numerator has offset $B=\sum_{j=1}^h 2^{i_j}3^{h-j}$. Consequently

$$3^h m=2^{h+e+r}N+2^{h+e}w-B.$$

The integrality test specifies a single ternary class of $N$ modulo $3^h$. The class is a unit because $w\not\equiv2\pmod3$ and $B\equiv2^{h+e-1}\pmod3$. Working backwards from the positive integer $x$, integrality at the end forces every intermediate inverse to be legal. An uncancelled factor of three in a denominator cannot disappear under doubling or under $(2x-1)/3$. Every legal inverse of a positive integer is positive.

### Checking the size inequality

Set $\Delta=2^{h+e+r}-3^{b+h}$. The visitor is smaller exactly when

$$\Delta N+2^{h+e}w-B<0.$$

If $\Delta<0$, every positive representative works. Indeed $m+1\le 2^{h+e}(x+1)/3^h$ by the shifted lower bound of Note 002, and $x+1<D(n+1)$. Equality $\Delta=0$ is impossible. If $\Delta>0$, the test might still work at small $N$. The program first discards impossible cases using $N\ge1$ and $B\le2^e(3^h-2^h)$, the latter obtained by putting all even inputs first. For the remaining cases it checks even the least positive ternary representative, before imposing the binary condition. No such exception survived through excess 12.

**A shortcut that fails in general.** For $n=111$, the visitor $m=109$ reaches $167=T(111)$ in 28 shortcut steps via 334 with 18 odd departures. Its inverse slope relative to $n$ is $2^{27}/3^{17}>1$. Nevertheless $109<111$. This visitor has excess 16 and is not minimal, since it has already visited 82 after two steps. A search that discards every positive $\Delta$ on sight can miss actual paths.

## How to reproduce the count

~~~sh
python collatz/checks/union.py
~~~

The [table](../data/union-12.csv) contains all 28 nonempty $(b,k)$ cells through this cutoff. Each row records the number of distinct classes at the given excess modulo $3^h$, then the accumulated count through that excess after lifting to modulus $3^{12}$. Missing costs add nothing. The program takes unions of the lifts, so repeated visits cost no extra mass. It makes 338,964 individual positive-$\Delta$ checks after the coarse rejection test.

The [second search](../checks/inverse_audit.py) starts directly at the physical meeting value. It requires a final even input and follows every eligible inverse word. At an inverse even step the shifted value grows by at least $3/2$, and an inverse odd step multiplies it by $2/3$. Thus $e_{\rm total}+k<a$ is necessary for $m<n$. This bounds the entire inverse search without using the reference cut. All 16 entries of the displayed table agree with the first search.

**Limit.** This is a finite-cost classification for an infinite set of starts. No estimate on the uncovered individual trajectories follows merely from the fraction covered. In particular, the count does not control a visitor that needs more odd steps than the cutoff.
