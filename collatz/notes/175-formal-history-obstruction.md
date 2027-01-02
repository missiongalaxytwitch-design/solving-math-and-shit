# Exact negative-dyadic vetoes, zero ties, and arbitrary convergent gap lifts

1 January 2027 · [Exact checker](../checks/formal-history-obstruction.py) · [Log](../LOG.md)

Extend [Note 174z](174z-dyadic-history-barrier.md) from all-one/one-step root barriers to **any finite gap word**. The key is to decide, at a formal dyadic intercept, whether an inverse word reaches a negative source or zero. There is no need to search infinitely deep in that proxy: negativity first appears before its binary denominator has been exhausted. The result gives an exact record/veto test purely in terms of the affine numerator and its denominator, a complete finite-proxy criterion for all deeply congruent lifts, and a general construction of known convergent realizations of *any* finite gap word, including words with ties. These are tests of histories, not an exclusion of arbitrary escaping orbits.

The affine-word periodicity and equality comparison are prior work in [Wang, *Optimal Inverse Histories and Component Energies for the Collatz Map*, v1, 27 December 2026](https://hexagonmath.org/2612.09500v1), §§2, 7–8, and [Wang, *Digit Laws for Record Inverse Histories*, v1](https://hexagonmath.org/2612.08529v1), §2.3, including the distinction between loss at equal depth and an earlier tie. Revisited the current v1 source statements (in particular the veto definition and Example 2.5 in the digit-law paper); we use their elementary affine facts only. The negative/zero dyadic test below is another expression of the finite record problem, not a new equivalence proved to be easier asymptotically than Wang's row DP. No priority claim and no independent Lean replay.

## 1. Finite formal inversion: negative and zero tests both terminate

Use $U(x)=(3x+1)/2^{a(x)}$ on positive odds. For a finite positive gap word $w=(a_1,\ldots,a_j)$, write its affine map as $g_w x+q_w$ with
$$
 g_w=3^j2^{-d},\quad d=\sum a_i,\quad q_w=C/2^d,\quad
 C=\sum_{i=0}^{j-1}3^{j-1-i}2^{S_i},\quad S_0=0.
$$
For nonempty $w$, $C$ is positive odd and the displayed denominator is reduced. Write $H_n(y)$ for the maximum intercept over legal histories of length at most $n$ ending at positive odd $y$; the empty history contributes zero. Inverse maps at a formal dyadic target $q$ will be called **admissible** when each intermediate is dyadic (a member of $\mathbb Z[1/2]$), without requiring integrality, positivity or an actual Collatz step. These are merely affine substitutions, not positive- or negative-integer orbits.

For any nonnegative dyadic $q=C/2^d$ in reduced form define $K(C,d)$ as the least number of admissible inverses to reach a negative dyadic, or $\infty$ if there is no such path. Define $Z(C,d)$ similarly for reaching zero. An initial negative value has $K=0$; an initial zero has $Z=0$. For a positive integer there is no negative or zero descendant: the legal dyadic inverses of an integer must be integers and, if the input is positive, so is the result. There are no admissible inverses of a dyadic multiple of 3.

At a positive nonintegral dyadic, if the inverse exponent $a<d$, put $b=d-a\in\{1,\ldots,d-1\}$. The next numerator is simply
$$
 C'=(C-2^b)/3,\quad d'=b,
$$
which is an odd integer exactly when $C\equiv2^b\pmod3$. If $a\ge d$, any admissible inverse leads to a nonnegative integer; it can be zero only when $C=1,a=d$. Therefore, at every positive nonintegral dyadic,
$$
\boxed{
\begin{aligned}
 K(C,d)&=1+\min_{1\le b<d,\ 2^b\equiv C\ (3)}
                  K((C-2^b)/3,b),\\
 Z(C,d)&=\min\left(\{1:C=1\}\cup
 \{1+Z((C-2^b)/3,b):1\le b<d,\ 2^b\equiv C\ (3)\}\right).
\end{aligned}} \tag{1}
$$
Use infinity for an empty minimum, $1+\infty=\infty$, and $Z=\infty$ on negative dyadics that have already been reached. The last convention is legitimate for the zero test **in the nonnegative part**: a negative dyadic can have negative inverse descendants or no admissible inverse, but can never inverse to zero because $(2^a q-1)/3<0$. The recursion strictly decreases the denominator at every fractional step. In particular, any finite negative witness has length at most $d-1$ and total divisions **strictly less than $d$** at its first negative vertex. Any zero witness has length at most $d$ and total divisions $d$ for positive $q$. Negative witnesses need not reach a negative integer; insisting on that would wrongly drop valid competitors.

This is an exact finite test; its straightforward memoized implementation is not claimed polynomial-time in $d$.

### Independent subset formula

If the decreasing positive inverse denominators are $d>b_1>\cdots>b_k\ge1$, let
$$
 B=\sum_{i=1}^k3^{i-1}2^{b_i}.
$$
The final numerator is $(C-B)/3^k$. Its integrality ensures all intermediate congruences, since the later terms in $B$ are multiples of the appropriate powers of 3. Thus to compute $K$ independently, enumerate the subsets of $\{1,\ldots,d-1\}$ in descending order and take the least $k$ with $B>C$ and $C\equiv B\pmod{3^k}$. For $Z$ append denominator zero as the last position and require the resulting sum equal $C$. A word ending at a negative numerator may have become negative even sooner; minimizing the subset size handles that automatically. This exact second calculation is used to audit (1).

## 2. Exact transfer to all positive odd ternary lifts

Fix $n\ge0$, $q=C/2^d\ge0$ and positive odd $y$ with $y\equiv q\pmod{3^n}$ in $\mathbb Z[1/2]$. Every word of length at most $n$ admissible at $q$ is legal at $y$, and conversely every legal word at $y$ is admissible at $q$. Indeed after $i$ inverse steps the difference is $2^{S_i}(y-q)/3^i$, a dyadic divisible by $3^{n-i}$. At the actual positive odd target, congruence for an inverse is precisely divisibility of $2^a y-1$ by 3, which then gives a positive odd predecessor. A word with affine intercept $h$ and gain $g>0$ has formal inverse source $(q-h)/g$. Its sign is negative, zero or positive exactly as $h$ is above, equal to or below $q$. Using (1) gives all three possibilities:
$$
\boxed{
\begin{array}{rl}
 H_n(y)>q &\Longleftrightarrow K(C,d)\le n,\\
 H_n(y)=q &\Longleftrightarrow K(C,d)>n\text{ and }Z(C,d)\le n,\\
 H_n(y)<q &\Longleftrightarrow K(C,d)>n\text{ and }Z(C,d)>n .
\end{array}} \tag{2}
$$
The optimum is attained by the usual finite row argument. At length $n$ every legal unit has intercept at least $1/4$ via its minimal one-step gap, while gaps larger than $n+4$ cannot improve or tie that value under the all-word bound $(3/2)^{n-1}-1$ for previous intercepts. Thus a strict upper comparison against every word gives the strict comparison against the maximum.

Call a proxy **formally stable** when $K(C,d)=\infty$. Then it bounds every finite row along its matching ternary lifts, whether or not it satisfies the simpler high proxy condition $q\ge(3/2)^d-1$ of Note 174z. If it also has a zero word, the bound is exact at all congruent lifts of precision at least that word's length. Conversely any proxy destabilization has a concrete finite witness before the denominator is exhausted. The test does not assert that a fixed positive integer stays congruent to a nonintegral proxy at arbitrarily high ternary precision.

## 3. A word-only exact record test and finite-root restriction

Suppose the first $j$ gaps of an actual positive odd start $x$ are $w$, with endpoint $y$, and let $r=v_3(x)$. Since $y-q_w=g_w x$,
$$
 y\equiv q_w\pmod{3^{j+r}}.
$$
For every $n\le j+r$, formula (2) decides the comparisons with $q_w$. In particular the word is a Wang record at length $j$ iff
$$
 \boxed{K(C,d)>j\quad\text{and}\quad Z(C,d)=j.} \tag{3}
$$
Here $Z\le j$ because the reference word has source zero at its own formal intercept. A smaller $Z$ is an earlier equal-intercept tie, not a strict improvement; it still prevents a record. If $K\le j$, a witness is a strictly better history. The test is independent of the magnitude of the positive realization $x$. It is not an independent proof of Wang's record theorem, but an exact finite numerator formulation of that test requiring no actual endpoint row.

For a possible **finite** energy-maximizing start of an escaping component, every history ending at a later point on its ray must have intercept at most the ray prefix's intercept (append the common future as in Note 174z). Thus every prefix must satisfy $K(C,d)>j+r$, with no restriction on earlier ties needed for this necessary condition. In particular a prefix with finite $K$ excludes such a root whenever $r\ge K-j$. If $r\ge d-1-j$, the comparison through $j+r$ is equivalent to formal stability at that prefix. The test applies to arbitrary forward gap sequences at finite rooted candidates, but provides no analogous exclusion of the two-sided maximizers of Note 174y. Nor does it show a future violating prefix for each finite rooted candidate.

Formal stability is closed under taking prefixes of a word from zero: if a prefix's proxy admits a negative witness, append its remaining reference suffix; its composed affine map gives the whole proxy from the same negative dyadic source, hence destabilizes it. The same argument for zero sources shows that if the full word is a shortest zero representation, every prefix is a shortest zero representation as well.

## 4. Any finite gap word has arbitrarily highly divisible, explicitly convergent realizations

This generalizes the all-one CRT construction of Note 174z. For any nonempty finite word $w$ of $j$ positive gaps, and any $R\ge1$, choose an even exponent $a\ge2$ solving
$$
 2^a\equiv1+3C2^{-d}\pmod{3^{j+R+1}} .
$$
The right side is a unit equal to 1 modulo 3, and powers of 2 run through all units modulo $3^k$ with order $2\cdot3^{k-1}$, as shown in Note 174z. Increasing $a$ by that order gives arbitrarily large values. Set
$$
 \boxed{x=\frac{2^d(2^a-1)-3C}{3^{j+1}}.} \tag{4}
$$
For sufficiently large $a$ this is positive odd and divisible by $3^R$. Its affine endpoint on $w$ is the positive odd $z=(2^a-1)/3$, and the inverse word at $z$ is legal: the inverse source is integral, so its congruences modulo the successive powers of 3 hold; each inverse from the actual positive odd endpoint yields a positive odd integer as above. It follows that this exact forward word is realized by $x$, then $U(z)=1$. No universal convergence assumption is used. The construction works for *every* finite gap word, not only record or stable words.

If $w$ is formally stable, each prefix is stable and has a zero representation (the prefix itself). At the constructed starts, all prefixes of lengths $i\le j$ have $H_{i+R}(U^i x)=q_{w|_i}$. If their shortest zero lengths are the prefix lengths, each also sets a strict record at its own length. By choosing $R$ arbitrarily, every finite formally stable word thus occurs in convergent examples with arbitrarily deep finite **non-improvability**. This does not infer anything about an infinite sequence of gaps arising from a fixed positive integer.

### Exact earlier ties really occur in the stable class

The following two distinct words give exactly the same intercept $105071/65536$:
$$
 \begin{aligned}
 w&=(2,1,1,1,1,1,1,2,3,3),\
 v&=(1,2,1,2,1,4,2,2,1).
 \end{aligned}
$$
Both have duration 16; their odd lengths are 10 and 9. Formula (1) gives $K(105071,16)=\infty$ and $Z(105071,16)=9$, also verified by independent enumeration of all denominator subsets at scale 16. For example actual $x=8361$ follows $w$ to 7535, and $25083=3x$ follows $v$ to the same endpoint. The former reaches 1 after 39 odd steps. Since $9\mid8361$, even at depth 12 the common intercept remains optimal by (2), but the length-10 word is not a record because of the equal intercept at length 9. Formula (4) realizes the same stable tie with arbitrarily high ternary precision. Consequently using only the absence of a **strictly better** history in a finite test is insufficient even to infer a record at that tested date.

## 5. Exact enumeration of the stable-prefix tree, without an alphabet cutoff

At a nonempty stable intercept the numerator is a unit modulo 3. Its least admissible inverse exponent at a fractional proxy is 1 or 2. Hence stability forces $q\ge1/4$: if $q<1/4$, that exponent is strictly less than the denominator exponent and gives a negative dyadic. When the least exponent reaches the denominator, positivity already gives the same lower bound. Each new stable gap $a$ after $q=C/2^d$ therefore obeys
$$
 2^a\le4(3q+1)=4(3C+2^d)/2^d.
$$
Thus every stable word of a fixed odd length can be enumerated by (1) and this finite bound, preserving the distinct words even if intercepts collide. No fixed gap alphabet is imposed. The checker obtains:

| Odd length | Formally stable words | Of these, earlier zero ties | Total binary duration max |
|---:|---:|---:|---:|
| 4 | 18 | 0 | 8 |
| 6 | 134 | 0 | 13 |
| 8 | 1050 | 0 | 17 |
| 10 | 8778 | 4 | 22 |
| 11 | 25464 | 20 | 24 |
| 12 | 73980 | 86 | 26 |

The exact sum of binary cylinder weights $2^{-d}$ over these words (conditional on odd starts) is about 0.107235 at length 12. This is a weight for the **formally stable words**, not the density of Wang's finite records, of permanent winners, or of failing integers. For instance (3) retains some formally unstable proxies at their own length if their negative witness is deeper; and the stable class itself has earlier ties. We have not established an asymptotic count, an infinite stable-language classification or the nonexistence of rooted maximizing rays.

## 6. Reproducible checks and limit of this increment

Run `python collatz/checks/formal-history-obstruction.py`. The direct subset calculation and recursive negative/zero tests agree on 19,303 dyadic input controls; the checker decodes and replays 6,864 minimum negative witnesses exactly, as well as testing 336 actual positive odd lifted row inequalities by a separate Fraction inverse recursion. It constructs 140 convergent realizations of arbitrary gap words and checks all applicable decoded witness replays on those targets. The explicit unequal-depth tie is independently reproduced by the denominator subset test and by two actual forward histories. The unbounded-alphabet stable-prefix census is complete through length 12. All claims about densities or deeper words beyond the listed finite scope are deliberately omitted.

This organizes a broader finite-prefix obstruction and explains precisely why a negative proxy can certify a better history while a zero proxy can certify an earlier tie. We still need a theorem forcing a negative or better-history witness on every candidate nonconvergent component, including two-sided maximizing paths, or another complete unrestricted argument. None of the finite control counts, stable proxies, or convergent examples decide the conjecture. Independent mathematical and Lean verification are not yet obtained.
