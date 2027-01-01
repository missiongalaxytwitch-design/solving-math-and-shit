# Four parity windows can cancel without matching in pairs

1 January 2027 · Working proof · [Exact checks](../checks/four.py) · [Log](../LOG.md)

Take four positive starting values and follow the shortcut map $T$ for four steps. Write E for an even departure and O for an odd one. The four words below are distinct. Each has two odd steps, so its affine map has the form $(9x+B)/16$.

| Start | Word | $B$ | End |
|---:|:---:|---:|---:|
| 18 | EOEO | 14 | 11 |
| 13 | OEEO | 11 | 8 |
| 12 | EEOO | 20 | 8 |
| 3 | OOEE | 5 | 2 |

The two sums of offsets agree, $14+11=20+5$. Even the numbers of O's **per column** need not agree across the two sides. The sum of the first two states minus the last two starts at 16 and ends at 9. All four additive terms have disappeared from this calculation.

We study how long this cancellation can persist with occasional exceptions. The estimates include very low intermediate states. They also apply to four windows of the **same** trajectory. There is a real obstruction when two pair sums agree exactly, and the proof keeps track of it.

**Prior work.** [rStation 276 v2, Theorems 1 and 3](https://rstation.ai/problems/collatz/papers/276) already studies two windows with equal odd counts on boundedly many changed intervals and identical letters between them. [Plasma L16099(a)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16099_repetitions_with_local_permutations/_proof.md) also uses the two-window difference and ordered bases. We use a rank argument for a signed sum of any fixed number of trajectories. This makes it possible to study offset cancellation even when every word differs, to retain divisibility at both ends and to quantify what is lost at zero intermediate sums. The sources are research manuscripts. No priority or formal verification is claimed.

## 1. A bound for several windows

Take a fixed number $s$ of positive integer trajectories $x^{(i)}_t$ of length $n\to\infty$, and fixed integer coefficients $c_i$, not all zero. Put

$$Z_t=\sum_{i=1}^s c_i x^{(i)}_t.$$

Choose common block boundaries between 0 and $n$. Within any one block, all $s$ words must have the same number $p$ of odd departures. The number may change between blocks. With block length $d$, let $B_i$ be the offset for word $i$,

$$2^d T_{W_i}(x)=3^p x+B_i,\qquad
B_i=\sum_{r=1}^p2^{a_r}3^{p-r},$$

where the odd positions $a_r$ of this word start at zero. Write $D=\sum_i c_i B_i$. For a block starting at $t$,

$$2^d Z_{t+d}=3^p Z_t+D.\tag{1}$$

Call a block exceptional if $D\ne0$. Assume their number is bounded independently of $n$. There is no bound on the number of other blocks. A whole run of zero offsets gives just one multiplication by a power of 3 divided by a power of 2.

Write $v_p$ for the prime exponent and $\lambda=\log_2 3$, $\beta=\lambda-1$. For $D\ne0$ define

$$w(D,d)=\log_2\operatorname{core}_6(|D|)+\max(0,v_2(D)-d),$$

where the core removes all factors of 2 and 3. The second term accounts for a power of 2 extending past the end of the block. It can occur with four words. We have

$$0\le w(D,d)\le d+\beta p+\log_2\sum_i|c_i|\le\lambda d+O(1).\tag{2}$$

Indeed $0\le B_i\le2^{d-p}(3^p-2^p)$ by moving all E's to the front, and $w\le\log_2|D|$.

Assume $Z_0 Z_n\ne0$ and $\log_2|Z_0|=O(n)$. The individual starts need no upper bound. If $Z_t\ne0$ at every block boundary, then

$$n+v_2(Z_n)+\lambda v_3(Z_0)
\ \le\ \log_2|Z_0|+\sum_{\rm exceptional} w(D,d)+o(n).\tag{3}$$

For example, with coefficients $(1,1,-1,-1)$, if the initial pair sums differ by $2^{o(n)}$ in absolute value and never coincide at a boundary, the exceptional blocks must occupy at least $(1/\lambda-o(1))n$ steps. No assumptions about the sizes of the four individual trajectories enter this conclusion.

For the two-window difference $(1,-1)$, different words of equal weight have $v_2(D)$ equal to the first differing position. At that position the coefficient of its power of two is odd and all preceding terms cancel. Thus the extra term in $w$ vanishes. Distinct endpoints exclude any prior meeting by determinism, giving the setting of paper 276 with the two valuation terms retained.

## 2. Proof and the case of zero intermediate sums

Number the exceptional blocks from 1 to $k$, with starts $t_j$, lengths $d_j$ and signed offsets $D_j$. At any boundary $t$, write $P_t$ for the common number of odd departures before $t$. Let $M_t=2^t/3^{P_t}$. Telescoping (1) gives the ordered columns

$$C_0=Z_0,\qquad C_j=\frac{2^{t_j}D_j}{3^{P_{t_j+d_j}}}\quad (1\le j\le k),\qquad
C_{k+1}=M_n Z_n=\sum_{j=0}^k C_j.$$

Give them nondecreasing weights

$$b_0=0,\qquad b_j=t_j+\min(v_2(D_j),d_j),\qquad
b_{k+1}=n+v_2(Z_n).$$

These are lower bounds for the actual valuations at 2. Cutting off the valuation at the block length keeps the weights in chronological order. At a cut after column $j\le k$ put $S_j=\sum_{i=0}^j C_i$. This is $M_t Z_t$ at the next exceptional start, or at $t=n$ for the final cut.

**More general version.** If boundary sums can vanish but $Z_0 Z_n\ne0$, add to the right side of (3) the quantity

$$L=\sum_{\substack{0\le j\le k\\ S_j=0}}(b_{j+1}-b_j).\tag{4}$$

No charge is needed just because a pair sum vanishes inside a block. Only the indicated cuts enter the proof.

**Two bases.** On a proposed sequence violating the bound by a fixed positive multiple of $n$, take a subsequence with fixed $k$ and stabilized rational linear relations among the columns. To do so, enumerate all fixed rational coefficient lists and thin successively, then take a diagonal. Each relation eventually holds or eventually fails. Work in the rational span of the column sequences up to eventual equality. Any basis stays independent under further infinite restriction.

Select a basis $E$ scanning left to right and another $F$ scanning right to left, in each case keeping a column precisely when it increases the dimension. Write $b(B)$ for a basis weight sum. For each cut let $r_j$ be the dimension of the intersection of the spans on its two sides. Then

$$b(F)-b(E)=\sum_{j=0}^k(b_{j+1}-b_j)r_j.\tag{5}$$

Indeed $E$ uses the full rank of the left side there and $F$ the full rank of the right side. The difference in numbers of selected columns to the right is the sum of those ranks minus the total dimension, hence $r_j$. Sum this difference against successive weight increments.

Since $S_j=C_{k+1}-\sum_{i=j+1}^k C_i$ belongs to both spans, $r_j\ge1$ whenever $S_j\ne0$. Thus (5) is at least $n+v_2(Z_n)-L$ for all sufficiently late indices. This includes the case $k=0$.

**Arithmetic estimate.** Use the $E$ basis as coordinates. At infinity and 3 take the $E$ forms, and at 2 the forms giving $F$. They are fixed independent rational forms at each place. The initial column contributes $|Z_0|3^{-v_3(Z_0)}$ across infinity and 3. For any exceptional column the corresponding product is

$$|C_j|_\infty |C_j|_3=2^{b_j+w(D_j,d_j)}.$$

The final column is absent from $E$. Every term in the initial and exceptional cost sums is nonnegative on the log scale. The logarithm of the product of all the forms over the three places is consequently at most

$$\log_2|Z_0|-\lambda v_3(Z_0)+\sum_j w(D_j,d_j)+b(E)-b(F).$$

By (5) a violation would make this negative by a fixed positive multiple of $n$. All the coordinates have denominators supported on 2 and 3 and numerators and denominators of size $2^{O(n)}$ by (1), (2) and the starting bound. Multiply through by a common power of 3 to obtain integers without changing the product. The finite-place [Subspace Theorem, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5) then puts infinitely many of these vectors in a proper rational subspace, contradicting stabilization. In dimension one the product formula gives the contradiction directly. This proves (3) and (4).

**When only the cores are needed.** If there is an inclusion-minimal representation of $C_{k+1}$ as a subset sum of $C_0,\ldots,C_k$ that contains $C_0$, then (3) holds with the bare log cores and no $L$. For example, this applies if no subset of the exceptional columns alone gives the endpoint. Here minimal means no strict subset of the chosen list gives that sum.

To see this, fix such a subset along a subsequence. Order its columns **and the endpoint** together by actual valuation at 2, fixing this order too. In the resulting signed identity with the endpoint moved to the left, every proper nonempty subsum is nonzero by minimality. Thus every cut has rank at least one and the weight difference in (5) is at least the largest weight minus the smallest.

If the early basis contains the endpoint, exchange it for one unselected column to keep a basis. This is possible since the other columns span the endpoint. The increase in early weight is at most the largest weight minus $v_2(C_{k+1})$. So the difference remaining is at least $v_2(C_{k+1})-v_2(C_0)$, also when no exchange was needed. The initial log core is $\log_2|Z_0|-\lambda v_3(Z_0)-v_2(C_0)$. Repeating the product estimate gives the assertion. This argument separates the issue of exact subset cancellation from the possibility of high divisibility inside a block.

## 3. Four windows on one path

Take a fixed starting integer and four length-$n$ windows starting at dates $a_1,\ldots,a_4$ with $s_*=\max_i a_i=O(n)$. Use $(1,1,-1,-1)$ and the partitions of §1. Suppose the exceptional blocks have total length $e$ and bounded count, and the pair sums are unequal at every boundary.

The shifted value $x_t+1$ can grow by a factor at most $3/2$ per step. Consequently $\log_2|Z_0|\le\beta s_*+O(1)$. Equations (2) and (3) give

$$n\le\beta s_*+\lambda e+o(n),\qquad
n-e\le\frac{\beta}{\lambda}(n+s_*)+o(n).\tag{6}$$

Thus the total duration of the blocks with cancelling offsets is at most about **36.91% of the elapsed time through the latest window end**, up to a sublinear error. Count each block once on the common local clock, even when some windows overlap. For $s_*=o(n)$ the same percentage applies to window length. The estimate can be vacuous for distant starts.

A violation by a fixed fraction along a sequence would force an exact equality of the two pair sums at a boundary for all sufficiently large members of that sequence. If a sum vanishes at a boundary, (1) propagates that zero over every following block with cancelling offsets until an exception. If both endpoint sums are nonzero, (4) quantifies how much time can be lost to intermediate zeros.

This application needs no growth or record-frequency hypothesis. It still requires equal odd counts in each block, a bounded number of exceptions, and control of exact pair-sum equalities. We do not know how to force configurations violating (6) on an arbitrary escape. For a single pair of windows, the same calculation applies to matches under the assumptions in paper 276.

**A finite example on one orbit.** Start at 27 and use the following four disjoint windows. The words are those of the opening example, in the same order.

| Date | Value | Value four shortcut steps later |
|---:|---:|---:|
| 8 | 242 | 137 |
| 23 | 445 | 251 |
| 39 | 3,644 | 2,051 |
| 60 | 35 | 20 |

Here $Z_0=-2992$ and $Z_4=-1683$, so $16Z_4=9Z_0$. This is a check of the cancellation. The window length is far too short relative to the starting dates to constrain the path by (6).

## 4. Checks and edge cases

```sh
python -B collatz/checks/four.py
```

The program enumerates unordered pairs of disjoint unordered word pairs with all four words of the same length and odd count. It compares sums of affine offsets. The last column counts the equalities for which the number of O's on the two sides differs at some position. Those equalities cannot be explained by simply swapping the two letters between the rows at each position.

| Length | Equal sums | With a column mismatch |
|---:|---:|---:|
| 1–3 | 0 | 0 |
| 4 | 2 | 1 |
| 5 | 23 | 13 |
| 6 | 184 | 116 |
| 7 | 1,281 | 889 |
| 8 | 8,429 | 6,362 |
| 9 | 54,229 | 43,903 |
| 10 | 347,510 | 297,706 |

Three additional checks probe the hypotheses.

* **Zero sum.** Replace 18 in the opening table by 2. The four starting values now give $Z_0=0$ and the four final values give $Z_4=0$. Each word is unchanged. Distinct starts alone cannot exclude exact equality of pair sums.
* **Extra power of two.** The five-letter words EOOOE, OOEOE, EEOOO and OEEOO, starting at 14, 11, 28 and 29, give $D=-64$. Hence $v_2(D)=6>5$ and the chronological cost is one bit. This tests the weight convention, without claiming optimality of that cost.
* **Repeated cancellation.** For each of $k=1,2,16,128,1024$, realize $k$ copies of each opening word using its required parity residue modulo $2^{4k}$ and lift the first start by that modulus. The checks give $2^{4k}Z_{4k}=9^kZ_0$ with $Z_0\ne0$. The 4,096-step example needs at least 4,097 binary digits in the initial absolute difference, and attains that digit count. This is exact divisibility.

The script also checks (1), the weight bounds and the telescoping sums on all 4,096 six-block strings from a four-block list. These computations verify finite identities. The asymptotic assertion uses the Subspace Theorem and has no effective onset here.

**Next question.** In the four-window setting, can one bound the number or duration of stretches with exactly equal pair sums on a single escaping path? On the record side, [Note 020](020-hybrid.md) still leaves open the general problem of charging a repeated piece only once across arbitrarily low troughs.
