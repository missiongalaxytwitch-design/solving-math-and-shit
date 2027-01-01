# A sharper deadline and exact maxima for first counted mergers

1 January 2027 · Working proof and integer checks · [Python reproduction](../checks/pair-delay.py) · [Log](../LOG.md)

[Note 161a](161a-merger-census.md) gave a quadratic deadline for a first counted merger. [Note 164](164-slow-mergers.md) constructed delays of order $J\log J$. Here we reduce the upper bound, isolate the role of the largest difference in odd-step counts, and compute exact maxima through budget 18 without enumerating all starting residues.

For adjacent positive starts let $t$ be the first shortcut date at which both the sites and the odd-departure counts agree. Let their common count be $Q$, and let $M$ be the maximum absolute difference in their odd-departure counts through that date. Then
$$
 t\le 3Q+(\log_2 3)\frac{M(2Q-M-1)}2
 \le 3Q+(\log_2 3)\binom Q2.
 \tag{1}
$$
This also bounds the first counted merger of a consecutive block with at most $Q$ odd departures per start, by considering all its adjacent pairs. For a nonzero initial separation $\delta$ rather than adjacency, add $\log_2\delta$ to the pair bound. The bound is conditional on an actual first counted merger with the stated budget. It does not assert that arbitrary starts merge.

For context, [paper 287](https://rstation.ai/problems/collatz/papers/287) studies minimum synchronization horizons. [Paper 124](https://rstation.ai/problems/collatz/papers/124/v1) treats probability bounds for merging blocks. This note concerns deterministic upper and exact extremal bounds on the first merger among starts that do merge within a given odd budget. No result from either paper is needed.

## 1. An integer potential that records unequal counts

Orient the current sites $X,Y$ so their odd counts $i,j$ satisfy $i\ge j$. At a tie in counts orient them so $X\le Y$. Define
$$
 d=i-j,\qquad D=3^dY-X .
$$
Until the first counted merger, $D\ne0$: if $d=0$, this is the definition. If $d>0$, the higher-count site $X$ has already made an odd shortcut. It is therefore prime to three, even after any subsequent halvings, whereas $3^dY$ is a multiple of three.

The formulas from Note 164 give the following transitions when at least one site is odd. Reorientation at a tie may change the sign of the displayed new difference. The all-even step keeps the gap and divides the difference by two.

| Departures | Gap change | New difference before normalization |
|:--|--:|:--|
| Both odd | $0$ | $(3D+3^d-1)/2$ |
| Only $X$ odd | $+1$ | $(3D-1)/2$ |
| Only $Y$ odd, $d>0$ | $-1$ | $(D+3^{d-1})/2$ |
| Only $Y$ odd, $d=0$ | $+1$ | $(-3D-1)/2$ after swapping |

At a tie replace the resulting difference by its absolute value. Because every reachable difference is an integer, the last step of a first counted merger must be a down step from $d=1,D=-1$: all-even and both-odd steps cannot make a nonzero equal-gap difference zero, an up step cannot end at gap zero, and the down formula gives zero exactly in the indicated state.

## 2. Bounding the delay by the area under the gap

For each transition before the final step set $R=2|D'|/|D|$. The telescoping relation is
$$
 t-1=\log_2\delta+\sum_{\text{before the final step}}\log_2 R,
$$
since $|D|$ starts at $\delta$ and ends at 1 immediately before that step.

Use the following elementary bounds. All follow from the table and $|D|\ge1$.

- An all-even step has $R=1$.
- An up step has $R\le4$.
- A down step from gap $d$ has $R\le1+3^{d-1}\le2\cdot3^{d-1}$.
- A both-odd step at gap $d$ has $R\le3+(3^d-1)\le3^{d+1}$.

Let $u$ be the number of up steps, also the number of down steps including the final one, and $b$ the number of both-odd steps. The two total odd counts are equal to $Q=u+b$. Write
$$
 A=\sum_{\mathrm{down}}(d-1)+\sum_{\mathrm{both\ odd}}d.
$$
The final down step contributes zero to $A$. The transition bounds give
$$
 t\le \log_2\delta + 3u+(\log_2 3)b+(\log_2 3)A
 \le\log_2\delta+3Q+(\log_2 3)A.
$$

The gap walks from zero back to zero in increments $-1,0,1$. It must descend from each level $1,\ldots,M$ at least once. Their contribution is $M(M-1)/2$. The other $u-M$ down steps each contribute at most $M-1$, and the $b$ both-odd steps each contribute at most $M$. Consequently
$$
 A\le\frac{M(M-1)}2+(u-M)(M-1)+bM
 =MQ-\frac{M(M-1)}2-u
 \le \frac{M(2Q-M-1)}2.
$$
As $0\le M\le Q$, the last quantity is at most $\binom Q2$. This proves (1) and its arbitrary-separation extension.

**Consequence.** A family whose first merger dates have genuinely quadratic growth in their odd budgets must attain a gap linear in the budget. A bounded gap allows only linear delay, and a gap $o(Q)$ allows only $o(Q^2)$ delay. This restricts any attempt to close the gap between the new quadratic bound and Note 164's superlinear lower bound.

## 3. Exact search over differences

The same signed difference gives a complete state reduction for adjacent positive starts. At any fixed low-bit prefix of length $s$, adding $2^s v$ to both starts adds $3^i v$ and $3^j v$ to the respective sites. Thus $D$ is independent of the unread integer $v$. The next bit toggles both site parities. Their parities agree if and only if $D$ is even. For either parity choice allowed by that condition, the state transitions in §1 are exact. Conversely every finite path through these transitions is realized by some positive adjacent starts. This follows by choosing the successive low bits as above, then taking a sufficiently large positive lift.

At each state $(i,j,D)$ with $i\ge j$ and $D\ge0$ imposed only when $i=j$, assign a value $V_J$ as follows.

- At $(i,i,0)$ set $V_J=0$ and stop, because a first counted merger has occurred.
- Discard a move taking either count above $J$.
- Otherwise take one plus the maximum value among successors from which a merger is possible. Use $-\infty$ for states from which none is possible.

An all-even step strictly decreases the absolute nonzero difference. Every other step strictly decreases the remaining total count budget $2J-i-j$. The lexicographic pair of these nonnegative integers is a well-founded measure, so no recursion cycle is possible. Together with the realizability argument, this proves that $V_J(0,0,1)$ is exactly the latest first counted-merger time for adjacent starts with common odd count at most $J$.

For adjacent starts the search uses at most $O(J3^J)$ distinct states. In the standard affine parity expansion of each site divided by its own power of three, the initial term is its start divided by $2^s$. The correction is between zero and
$$
 \sum_{r=1}^{s}\frac{2^{-r}}3<\frac13 .
$$
Thus $|D|\le 3^i(2^{-s}+1/3)\le(4/3)3^i$. There are at most $i+1$ choices of $j$, and the sum of $(i+1)3^i$ through $J$ is $O(J3^J)$. This counts states and elementary arithmetic operations, ignoring the bit cost of the integers and dictionary access. The fixed dimension of the state description does not make the reachable state set finite when the count budget is removed.

## 4. Reproduction and exact values

Run **python3 collatz/checks/pair-delay.py** with assertions enabled. The program also reconstructs an actual positive starting pair at every maximum and verifies both clocks without using the recursion. A separate low-bit search on the two actual intercepts recomputes the maxima through budget 11 without compressing equivalent differences. The script can take a smaller budget or extend the uncompressed check using its arguments.

| Budget $J$ | Latest first merger $L(J)$ | States visited |
|--:|--:|--:|
|1|3|6|
|2|5|15|
|3|9|31|
|4|15|64|
|5|18|124|
|6|27|247|
|7|32|499|
|8|37|996|
|9|42|1976|
|10|47|3943|
|11|52|7956|
|12|57|16222|
|13|69|33076|
|14|72|67534|
|15|89|138655|
|16|92|285713|
|17|109|590334|
|18|112|1223039|

Every maximizing construction printed by this run uses exactly its budget. For $J=18$ one witness starts at
$$
 9986613973048967157623597070286848
$$
and the next larger integer. Their counted shortcut meeting is at date 112, at common site $745145930$, after 18 odd departures each. Their first counted ordinary meeting is at date 129. Their maximum count gap is 10. The script checks the exact integer form of (1) on every witness.

The maxima are valid for the fixed-budget problem by the transition argument, not by extrapolating these finite computations. In particular the values through 18 do not establish an asymptotic growth rate for $L(J)$ and give no test for unbounded stopping times. The upper and lower bounds still differ by a factor of order $J/\log J$. This proof has not been machine-checked in Lean.
