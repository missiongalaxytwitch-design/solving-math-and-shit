# A 352-block minimum for the three unequal tiles

1 January 2027 · Exact finite computation · [Script](../checks/unequal.js) · [Boundary proof](036-tiles.md) · [Log](../LOG.md)

At the $H=10$ density boundary of [Note 036](036-tiles.md), every mixture of the three tiles
$$
S=1\,0^4,\qquad D=11\,0^{14},\qquad E=11\,0^{13}1\,0^5
$$
meets the strict real inequalities. The integer test is much more selective.

**Result.** Consider the first 352 labels beginning at a tile boundary. We allow a partial last tile. For each of the 173,219,534,102,866 distinct possible prefixes, require a positive integer $m_0$ and integral successors
$$
8m_{i+1}=9m_i+\epsilon_i \qquad(0\le i<352).
$$
The least possible $m_0$ is the 305-digit integer below.

```text
11876680827427107126638729823221470250613220183937482216783113522099129788271904524498581053182241019886937081427813921117080031353579596397393397223761719767531564366162069909815147099521670345777900202566620911238250111494441824616657137290444947542475579681017377159038143082947722625805363442196148679
```

It lies strictly between $2^{1010}$ and $2^{1011}$. The actual shortcut start is $3m_0-7$. Its trajectory reproduces the 352 labels, each representing three shortcut steps. At the next position $-9m_{352}\bmod 8=3$, so **neither** allowed label works. A positive infinite trajectory tiled from this boundary would have to use a larger coordinate.

This says nothing about an orbit's height before the boundary. It also leaves the unbounded-deficit case of Note 036 open.

## 1. What is counted?

Let $p(n)$ count length-$n$ prefixes of infinite concatenations. Set $p(0)=p(1)=1$. At lengths $2\le n\le15$, the long tiles still look identical, so
$$
p(n)=p(\max(0,n-5))+1 .
$$
For $n\ge16$ the three first tiles are distinguishable and
$$
p(n)=p(n-5)+p(n-16)+p(\max(0,n-21)).
$$
This gives the count above. In particular there is no multiplicity from continuing a final partial tile in different ways.

For $N=352$, set $M=8^N$, $u=9^{-1}\bmod M$ and
$$
z_i=-u(8u)^i\bmod M,\qquad 0\le z_i<M.
$$
Iteration backwards gives
$$
m_0\equiv\sum_{i=0}^{N-1}\epsilon_i z_i\bmod M.
$$
The residue is sufficient as well. Multiplying by 9 and adding the first bit gives an integer divisible by 8. Dividing out the 8 leaves the same condition on the shorter suffix modulo $8^{N-1}$. Induct to recover the entire path. We always take the representative in $[1,M]$, including $M$ for residue zero. Each path stays positive since the multiplier is greater than one and digits are nonnegative.

## 2. Splitting without losing words

Choose a cut $d$ with $1\le d\le N-20$. Split at the **first tile boundary at or after** $d$, say $e$. Necessarily $d\le e\le d+20$. For each of these 21 choices, take every last complete tile of length $l$ with $0\le e-l<d$ and every complete tile list of length $e-l$ preceding it. The right side is any length-$(N-e)$ prefix, generated with the shared long-tile prefix counted once as in §1.

For this cut, the first boundary in question is determined from the digits. Even the longest possible tile crossing the cut ends at or before $N$ and can be read completely. Thus each full prefix appears in exactly one of the products of left and right lists. The program sums the sizes of all these products and compares with $p(N)$.

## 3. An exact test using only the leading bits for pruning

Let $U=2^{52}$ and $a_i=\lfloor U z_i/M\rfloor$. For a tested pair of halves put
$$
s=\left(\sum_i\epsilon_i a_i\right)\bmod U,\qquad 0\le s<U.
$$
Then $Um_0/M$ is congruent modulo $U$ to $s+\delta$ with $0\le\delta<N$. This is a one-sided error bound obtained by adding the discarded fractions. Thus every candidate with $m_0<Mh/U$ must satisfy
$$
s<h\quad\text{or}\quad s\ge U-N. \tag{1}
$$
The second interval protects against wraparound.

Bucket the right-side sums modulo $U$ by their leading $b$ bits, so the width is $w=U/2^b$. The parameters obey $N<w$ and $1\le h\le w$. For a left sum $x$, look in the bucket containing $-x\bmod U$ and its two cyclic neighbors. These cover every right sum satisfying (1). Apply (1) exactly to each such pair. Reconstruct a surviving right prefix from its enumeration index using the counts in §1, then calculate the full residue with arbitrary-precision integers.

All leading-bit additions are of two nonnegative integers below $2^{52}$, so the unreduced result is an exactly representable integer below $2^{53}$. Bucket widths are powers of two. Counts also stay below $2^{53}$ in these runs. The program checks that the best exact candidate is strictly below $Mh/U$. Without that check the pruning would not certify optimality.

## 4. Cross-checks

Run **node collatz/checks/unequal.js** in Node.js 18 or newer. The full search allocates large typed arrays. The alternate run uses **node collatz/checks/unequal.js --alternate**. For a quick audit, **node collatz/checks/unequal.js --small** checks the 352 choices from the reported minimum and compares 96 smaller searches against a separate enumeration.

| Run | Cut $d$ | Bucket bits $b$ | Threshold $h$ | Full comparisons |
|---|---:|---:|---:|---:|
| Main | 186 | 22 | $2^{18}$ | 10,025 |
| Alternate | 184 | 23 | $2^{14}$ | 658 |

Both partitions gave the same word and minimum. The direct small tests use lengths 44 through 75 with three different cuts per length. They generate all words without splitting, build the affine numerator forward, and find the residue from its low bits upwards. The final check on the large answer runs the shortcut map on $3m_0-7$ for 1,056 steps, reconstructing labels from the actual parity words $OEO$ and $EOO$.

The only inputs here are the tiles and the integer recurrence. The argument needs no hypothesis about the current global computational verification range for Collatz.
