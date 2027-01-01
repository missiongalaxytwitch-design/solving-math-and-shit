# A zero-density test for the tripling implication

1 January 2027 · Elementary reduction and counting bound · [Code](../checks/sieve.js) · [Certificate](060-tripling.md) · [Log](../LOG.md)

[Note 060](060-tripling.md) gives a finite list of tests for any proposed least counterexample coprime to three. Here we discard most of the tests by examining ordinary shortcut trajectories for a finite time. The resulting set of arguments has density zero, **even uniformly in long intervals**. This does not eliminate possible counterexamples in that set.

## 1. The test

Write $G(x)$ if the orbit from $x$ reaches 1, and $T$ for the shortcut. A unit is a positive integer coprime to three. For each odd unit $n>1$ take the first passing word from Note 060. Let $z$ be its endpoint, a unit smaller than $n$. Write $u_1,\ldots,u_l$ for its Q outputs in order. Thus $l\le5$ and the corresponding inputs are $3u_j$. Put
$$
 Y_j=T(3u_j)=(9u_j+1)/2,\qquad
 b=1+\lfloor\log_2 n\rfloor,\qquad H=b+\lfloor b^2/8\rfloor .
$$
All $Y_j$ are units since $u_j\equiv5\bmod6$. At index $j$ form two lists
$$
 A_j=\{n,Y_1,\ldots,Y_j,u_1,\ldots,u_{j-1}\},\qquad
 B_j=\{z,u_j\}.
$$
For each starting value in either list inspect its shortcut trajectory through time $H$, including time zero.

Keep the pair $(n,u_j)$ only if both conditions hold.

* All inspected values from $A_j$ are at least $n$.
* No inspected value from $A_j$ equals any inspected value from $B_j$. The two visit times can differ.

Let $S_*$ consist of the distinct second coordinates kept over all $n$. This set is decidable. For a proposed $u$, Note 060 gives $u/17\le n\le5u$. More directly, each of its 575 query formulas $u=Ck+D$ determines at most one possible nonnegative integer $k$ and hence one $n=3888k+r$. Ignore $n=1$. Membership uses no oracle for convergence.

**Theorem.** Collatz is equivalent to
$$
                 G(u)\ \Longrightarrow\ G(3u)
                  \quad\text{for every }u\in S_* . \tag{1}
$$

Indeed assume there is a least failing unit $N$. It is odd and greater than one. Its certificate starts at failure and ends at success. Take the **first** Q step whose output succeeds. Such a step exists because the intervening operations preserve success in both directions. Before this step every visited value fails. Thus all entries in $A_j$ fail and both entries in $B_j$ succeed. The units in $A_j$ remain units at every forward step. By minimality their forward orbits never go below $N$. A failure cannot share a forward state with a success. This pair passes both finite tests at every horizon and violates (1). Conversely universal convergence gives (1) immediately.

The finite tests do not identify the two labels. They are necessary conditions on a witness. Any longer finite deadline gives another valid reduction. The choice above keeps the demonstration small while eventually allowing any fixed multiple of the bit length.

## 2. A bound in every interval and many progressions

Let
$$
 p=1/\log_2 3,\qquad
 h=-p\log_2 p-(1-p)\log_2(1-p)=0.9499555271\ldots .
$$
For any progression $I$ of $D\ge2$ positive integers with positive step $q$ **not divisible by four**,
$$
               |S_*\cap I|\ll \frac{D^h}{(\log D)^{3/2}}. \tag{2}
$$
The implied constant is independent of the location and step. In particular this includes all intervals. We only need the high-path test on $Y_j$ for this estimate.

Put $r=\lceil\log_2 D\rceil$. At most $\sqrt D$ terms have $u<\sqrt D$. For any remaining retained $u$, the certificate has $n\ge u/17$ and $Y=(9u+1)/2\le77 n$. Therefore $H\ge r$ for sufficiently large $D$. Write $P_i$ for the odd count in the first $i$ steps from $Y$. For $i\le r$,
$$
 \frac1{77}\le\frac{T^i Y}{Y}
 =\frac{3^{P_i}}{2^i}
 \prod_{\substack{0\le k<i\\ T^kY\text{ odd}}}
 \left(1+\frac1{3T^kY}\right)
 \le\frac{3^{P_i}}{2^i}\exp(i/(3n)).
$$
Since $r/n\to0$ uniformly here, $P_i-p\,i\ge-8$ throughout the $r$ steps for all large $D$.

Restrict $I$ to $u\equiv5\bmod6$. If nonempty, the corresponding $Y$ values have step $27q/\gcd(q,6)$, odd by hypothesis. Thus at most $D$ consecutive terms in this progression give distinct residues modulo $2^r$. Their $r$-step parity words are distinct by odd-slope lifting as in [Note 059](059-signatures.md).

It remains to count length $r$ words staying above the floor $P_i-p\,i=-8$. Weight the symbols independently with odd probability $p$. Let $x=P_r-p\,r+8\ge0$. The probability of respecting the floor and ending at this **particular** $x$ is
$$
                        O((1+x)(r+1)^{-3/2}).
$$
For completeness split the word into three pieces of nearly equal lengths. On the first piece the centered walk stays above $-8$. Read the last piece backwards with negated centered increments. It must stay above $-x$. The two tests use disjoint symbols and cost respectively $O(1/\sqrt r)$ and $O((1+x)/\sqrt r)$ by the constant-barrier argument in [Note 059, §3](059-signatures.md). Given both outside pieces, the middle piece must have one exact sum, costing $O(1/\sqrt r)$ by the largest binomial atom. This is the three-piece counting method also used in [Weaver's barrier argument](https://rstation.ai/problems/collatz/papers/150).

Each such word has probability
$$
     2^{-hr+(x-8)\lambda},\qquad \lambda=\log_2(p/(1-p))>0.
$$
Divide by that probability and sum over possible $x$ spaced one apart. The series of $(1+x)2^{-\lambda x}$ is bounded uniformly in the fractional part. This gives $O(2^{hr}(r+1)^{-3/2})$ words. Absorb the $\sqrt D$ small terms and the bounded initial range of $D$ to obtain (2).

## 3. A stronger conditional estimate on ordinary intervals

The argument above is elementary. If we additionally take the moment estimate in [Plasma L15440](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index.md) as an input, there exists $s<0.905947$ with
$$
                  |S_*\cap I|\ll D^s
$$
for intervals of $D$ consecutive integers. This use is conditional on a manuscript result with ineffective constants. We have not independently verified its proof.

Indeed the corresponding $Y$ values lie in an interval of at most $5D$ consecutive integers. Enlarge it to length $2^m$ with $m=\lceil\log_2(5D)\rceil$. In that result use the ordinary shortcut parameter 1, zero translation and the one schedule of zero corrections. For all sufficiently large $D$ and $u\ge\sqrt D$, our horizon exceeds its fixed $Km$. The previous product estimate then gives
$$
 \mu=\min_{0\le i\le Km}3^{P_i}/2^i\ge1/154
$$
because $Km/(3n)\to0$. The bound on the sum of $\mu^{1-s_0}$ in L15440 therefore bounds the number of these starts by $O(2^{sm})$. The smaller terms are absorbed since $s>1/2$. This argument does not transfer that stronger exponent to arbitrary odd steps.

## 4. Reproducible finite experiment

The [script](../checks/sieve.js) uses the exact word order from Note 060. It examines all 349,524 odd units $1<n<2^{20}$. These bounds are on the possible **least failing unit** $n$, so a query value $u$ may lie outside this interval.

| Test stage | Through $b$ steps | Through $b+\lfloor b^2/8\rfloor$ steps |
| --- | ---: | ---: |
| Original Q occurrences | 155,079 | 155,079 |
| Starts with a Q and no drop from $n$ | 10,961 | 637 |
| Occurrences passing the high-path test | 20,268 | 975 |
| Occurrences passing both tests | 13,970 | 646 |
| Distinct retained $u$ values | 11,859 | 581 |

The 646 remaining occurrences come from 598 possible starts. Lengthening the test only removes candidates. In this sample, taking the larger of the original horizon and 174 clears them all. The last start is $667375$ with the second query $u=444917$. At time 173 it still passes. The first query's $Y_1=9009572$ falls from $848188$ to $424094$ at step 174, below the proposed minimum. No powers of three are divided out as ordinary trajectory steps in these tests.

The computation tests the sieve in a small range. It does not extend the known verification record. A single retained violation at an arbitrarily large argument would still matter. Neither the density bound nor the sample rules that out.
