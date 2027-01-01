# Equal sums force a low point

1 January 2027 · Working proof · [Exact search](../checks/sidon.py) · [Span totals](../data/sidon.csv) · [Log](../LOG.md)

How large can four values from one Collatz path be if two of them add up to the other two? Starting at 589,760 gives

$$589760+46655=104975+531440=636415.$$

These are the values at shortcut dates 0, 10, 12 and 16. The path drops to 9,215 at date 6. This is the largest start in a search through span 16 with **no cutoff on starting integers**.

Over long spans an equality forces a visit to a number whose binary digit count is sublinear in the span. When the terms are exponentially large, the drop must separate two terms of maximal exponential size. This answers part of the question about exact zeros in [Note 021](021-four.md).

## 1. Statements

Use the shortcut $T(x)=x/2$ at even inputs and $(3x+1)/2$ at odd inputs. Write $x_i=T^i(x_0)$ for positive states. A **simple** segment has distinct states.

Consider $x_a+x_b=x_c+x_e$ with different unordered pairs of dates, repetitions within a pair allowed. On a simple path a common date would cancel, leaving an impossible equality of distinct states. This leaves four distinct dates or three dates whose **values** form an arithmetic progression. The dates need not be equally spaced. Let $L$ be the latest date minus the earliest and $m$ the minimum value throughout that span. Write $H$ for the largest binary logarithm of a participating value. Put

$$\lambda=\log_2 3,\qquad \beta=\lambda-1,\qquad \delta=\frac{\beta}{1+\beta}=1-\log_3 2=0.369070\ldots.$$

**Shortcut bound.** Uniformly over all such simple segments as $L\to\infty$,

$$\log_2 m=o(L),\qquad H\le\delta L+o(L).\tag{1}$$

Thus for any $\epsilon>0$, every sufficiently long such span visits a state below $2^{\epsilon L}$. For example, the span-16 example above exceeds the leading term in the height bound. We have no effective threshold and do not know if the coefficient of $L$ in the second bound is optimal.

**Counting consequence.** On any one simple path, finite or infinite, at most $2^{o(L)}$ nontrivial pair-sum equalities have span at most $L$. This is uniform in the length and starting value of the path. In particular, for any fixed $C>0$, at most $N^{o(1)}$ equalities among $N$ consecutive distinct states have span at most $C\log_2 N$. The notation gives upper bounds and allows zero equalities.

**Growth consequence.** On an escape with $\liminf_{t\to\infty}\log_2(x_t)/t>0$, there are only finitely many nontrivial pair-sum equalities anywhere. In particular a tail is a Sidon set, meaning its unordered pair sums, including doubles, are distinct.

**Odd states.** For the odd-only map $U(y)=(3y+1)/2^{v_2(3y+1)}$, take a window of $L$ steps throughout which every state is at least $2^{\epsilon L}$ for fixed $\epsilon>0$. For all sufficiently large $L$, sums of four states with repetition are unique up to permutation of dates. This is the indexed $B_4$ property. The division exponents need no upper bound. See §5 for the argument and the role of [rStation 346](https://rstation.ai/problems/collatz/papers/346).

## 2. The arithmetic ingredient

A unit here means a positive rational $2^a3^b$ for integers $a,b$. The height of a rational in lowest terms is the larger of the absolute numerator and denominator. We use the following sequence version of the argument in [Plasma L15351, proof §2](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/_proof.md#2-fixed-forms-and-sequences).

Take a fixed number of units $u_i$ with heights at most $2^{O(L)}$ along a sequence with $L\to\infty$. By subsequences we may assume every ratio is constant or tends to infinity in **height**, and every fixed rational linear relation among the units eventually holds or eventually fails. For the first assertion use finiteness at bounded height. For the second take a diagonal subsequence over the countably many relations.

Group units with constant ratios, choosing one representative in each class. The representatives are linearly independent over the rationals as sequences. For any combination of some of the representatives with fixed nonzero rational coefficients,

$$\left|\sum_i c_i u_i\right|\ge 2^{-o(L)}\max_i |u_i|.\tag{2}$$

The maximum here only uses participating representatives.

**Proof.** Use the rational finite-place [Subspace Theorem, Corvaja and Zannier, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5). For independence, assume a shortest relation among representatives. Absorb the fixed nonzero coefficients into the terms $v_1,\ldots,v_k$, adding their prime divisors to the places at infinity, 2 and 3, so the terms remain units outside this finite set. A two-term relation would give a constant ratio. For $k\ge3$ take the first $k-1$ terms as coordinates, with $v_k$ equal to minus their sum.

At each place omit one of the largest terms in that absolute value, fixing the choices on a subsequence. The remaining $k-1$ forms are independent. Their joint product is the reciprocal of the projective height $\prod_v\max_i|v_i|_v$ by the product formula. This height tends to infinity since it dominates the height of each ratio. It also dominates the projective height of the coordinate sublist. Clearing denominators and making those coordinates primitive uses only the chosen primes and preserves the product. The Subspace Theorem puts infinitely many coordinate vectors in a proper rational subspace, contradicting minimality and stabilization.

For (2), keep the coordinate forms at 2 and 3. At infinity replace a largest participating coordinate by the sum, fixing the index on a subsequence. The joint product is the absolute sum divided by the largest magnitude. A loss of a fixed positive multiple of $L$ in its binary logarithm would contradict independence by the same theorem, since the heights are $2^{O(L)}$. One term is immediate.

We use the following consequence. When all original terms are comparable up to factors $2^{o(L)}$, a sum exponentially small relative to their maximum must eventually cancel **exactly within each constant-ratio class**. Otherwise collect each class into one representative and apply (2) to the nonzero coefficients left over.

## 3. Why two large terms must straddle a drop

Restart the shortcut path at the earliest participating date 0. Put $P_i$ equal to the odd count before step $i$, and $G_i=3^{P_i}/2^i$. Then

$$x_i=G_i x_0+B_i/2^i,\qquad 0\le B_i<3^i.$$

Collect like dates in the proposed equality so that $\sum c_i x_i=0$. With four distinct dates the coefficients are two $+1$ and two $-1$. With three they are $1,1,-2$ up to sign and ordering.

**The one exceptional slope identity.** No nonempty subsum of slopes with coefficients $\pm1$ vanishes. The latest date has uniquely smallest 2-adic valuation. A vanishing two-term sum involving a double requires $G_i=2G_j$. Then $j=i+1$ and the intervening departure is even. The corresponding states also satisfy $x_i=2x_j$, so the third term could not cancel.

For a three-term slope identity $G_i+G_j=2G_k$ with $i<j$, valuations give $k=j+1$. The step there must be odd at $j$ since an even departure would give $2G_k=G_j$. Thus $G_i=2G_j$, giving $j=i+1$ after an even step at $i$. This is precisely EO. On the actual path,

$$x_i+x_j-2x_k=-1.$$

Consequently a nontrivial equality never has a vanishing total slope. After multiplying the equality by $2^L$, the coefficient of $x_0$ is a nonzero integer, and the constant term is bounded in magnitude by $4\cdot 3^L$. Hence $x_0\le 4\cdot3^L$ and all heights in the span are $O(L)$ on the binary log scale.

**Pass to the top terms.** On an arbitrary sequence of equalities with $L\to\infty$, take a subsequence with fixed coefficient pattern and limits of each participating $\log_2(x_i)/L$. Write $h$ for the largest limit. If $h=0$, (1) follows at once. Otherwise call the dates attaining this limit the top dates. There are at least two, since one leading term alone cannot cancel. All other terms together have magnitude at most $2^{(h-\kappa)L}$ for some fixed $\kappa>0$.

Let $u,v$ be the first and last top dates. Suppose along a further subsequence the entire interval $[u,v]$ has states at least $2^{\epsilon L}$ for some fixed $\epsilon>0$. For every top date $i$,

$$x_i=x_u\frac{G_i}{G_u}
\prod_{\substack{u\le j<i\\x_j\ \mathrm{odd}}}
\left(1+\frac{1}{3x_j}\right)
=x_u\frac{G_i}{G_u}\bigl(1+O(L2^{-\epsilon L})\bigr).$$

The units $G_i/G_u$ have heights $2^{O(L)}$ and magnitudes within $2^{o(L)}$ of one another. Dividing the equality by $x_u$ gives an exponentially small signed sum of these top slopes. By §2 they must sum to zero exactly along a further subsequence. The preceding slope analysis excludes every possibility, including a two-term top set in a three-date equality.

Thus some site between $u$ and $v$ has log height $o(L)$. Both endpoint log heights are $hL+o(L)$. A shortcut step loses at most one binary digit in $\log_2(x+1)$, or gains at most $\beta$. Changing from $\log_2 x$ to $\log_2(x+1)$ costs at most one. It follows that

$$L\ge v-u\ge hL+hL/\beta-o(L).$$

Therefore $h\le\delta$, proving both parts of (1). A fixed proportional violation would persist on the subsequences just used, which proves uniformity.

## 4. How often can equalities occur?

**All spans through $L$.** Fix $\epsilon>0$. By (1) there is a constant $C_\epsilon$ such that every collision of span at most $L$ visits a value at most $C_\epsilon 2^{\epsilon L}$. For the finitely many short lengths before the asymptotic estimate starts, use the bound $x_0\le4\cdot3^{\rm span}$ from §3. On a simple path there are at most $C_\epsilon 2^{\epsilon L}$ such low sites since their values are distinct positive integers. Each lies within $L$ steps of each of the four dates, giving at most $(2L+1)^4$ choices. Letting $\epsilon$ decrease proves the counting assertion.

**Positive lower rate.** Suppose infinitely many equalities occur on one escaping path and $\log_2(x_t)\ge c t$ eventually for some $c>0$. The spans must be unbounded by the count just proved. For an equality of span $L$ whose earliest absolute date is $a$, the last participating value has log height at least $c(a+L)$ for large $L$. Thus $h$ in §3 is positive. The first top date in the original clock is at least $(h/\beta-o(1))L$, since $\log_2(x_t+1)\le\log_2(x_0+1)+\beta t$ from the fixed seed. The interval between top dates therefore has an exponential floor, a contradiction.

This argument used a lower growth rate of the **states**. A lower growth rate for their running maximum alone does not suffice for the proof.

**Consecutive zeros in Note 021.** Take four distinct offsets $0<b<c<L$, and compare two pair sums of the four states at those offsets, translating all dates one step at a time. Suppose equality holds on $r+1$ consecutive translations of a simple path. Then

$$r\le \delta\max(c,L-b)+o(L).\tag{3}$$

To see this, two consecutive equalities imply that the departure parities at all four offsets agree. Indeed $2T(x)=x+\mathbf1_{x\ \mathrm{odd}}(2x+1)$. The total number of odds must be even by the first equality. With two odds on one side the added terms cannot cancel. With one on each side they would force identical states.

Consequently the four initial states share the same $r$ departure parities. Subtract their affine maps to see that all are congruent modulo $2^r$. All but at most one are at least $2^r$. If $r/L$ stays positive on a subsequence, §3 supplies a low site of log height $o(L)$ strictly between two top dates. Take the nearest sampled dates on each side of this site whose states are at least $2^r$, allowing also a top date of log height $r-o(L)$ if necessary. Both top dates have log height at least $r-o(L)$, and at most one date has to be skipped. The two chosen dates are therefore at most $\max(c,L-b)$ apart. The fall and recovery take at least $r+r/\beta-o(L)$ steps, proving (3). When $r=o(L)$ the bound is automatic.

This controls consecutive zeros. The aligned boundaries in Note 021 can skip steps. For those, the subexponential count still applies to their total number for any fixed pattern of four offsets of span $L$, since each translation gives a different collision.

## 5. Four summands on the odd clock

Here $y_{i+1}=(3y_i+1)/2^{e_i}$ with $e_i=v_2(3y_i+1)\ge1$, and the window has $L$ odd steps. The criterion in §1 differs from the explicit endpoint criterion in [rStation 346, Theorem 2](https://rstation.ai/problems/collatz/papers/346). We require a floor throughout the interval, with an arbitrarily small fixed positive exponential rate and no effective onset. The proof uses the affine obstruction of Theorem 1 there. We include the part needed here.

Suppose a nonzero integer vector $c$ gives a collision $\sum c_i y_i=0$ between two sums of at most four terms each, after cancelling common dates. Its positive and negative masses are equal and at most four. Pass to a sequence with the number, order and coefficients of its participating dates fixed.

**Large and small terms.** After a subsequence all pairwise log-size differences divided by $L$ have limits in the extended real line. Group dates when the difference of their log values divided by $L$ tends to zero. The groups are ordered by magnitude, and the next group below each is exponentially smaller. Put $S_i=\sum_{j<i}e_j$ and $G_i=3^i/2^{S_i}$.

Within one group, restart at its earliest date $u$. The floor gives

$$y_i=y_u(G_i/G_u)\bigl(1+O(L2^{-\epsilon L})\bigr).$$

Although one division exponent could in principle be very large, $S_i-S_u=\lambda(i-u)+o(L)$ within the group by taking logs. Thus the ratios used in this group have heights $2^{O(L)}$, as needed in §2.

Begin with the largest group. Its signed slope sum after normalization by $G_u$ must be exponentially small because all lower groups are exponentially smaller. By §2 it cancels exactly within each constant-ratio class. A constant slope ratio fixes both $i-j$ and $S_i-S_j$ by factorization at 3 and 2. Thus dates in a class lie a bounded number of odd steps apart. Restarting at the first of them, the homogeneous terms cancel and the remaining contribution is bounded, since each step has multiplier at most $3/2$ and additive term at most $1/2$.

Repeat down the finitely many groups. All the previously processed groups now contribute only $O(1)$, which is exponentially small relative even to the last group by the floor. Every group has vanishing slope sum. Hence $\sum c_i G_i=0$ over the whole window, and the actual equality forces the affine constant to vanish too. The relation is an identity in the starting value for the prescribed branch sequence.

**Why that identity is impossible.** Let $R_i$ be a row with entries $3,-2^{e_i}$ at dates $i,i+1$ and zero elsewhere. It annihilates the slope vector and evaluates to $-1$ on the trajectory. The $L$ rows are independent by their leftmost entries and span the rational kernel of the slope pairing. Write $c=\sum_i \alpha_i R_i$. Then $\sum_i\alpha_i=0$.

The $\alpha_i$ are integers. Otherwise for a prime other than 3 take the first coefficient with negative valuation there and inspect its date in $c$. For the prime 3 take the last such coefficient and inspect the following date. Each would force a nonintegral entry of $c$.

Change sign if needed so the last nonzero coefficient $\alpha_j$ is positive. Then $c_{j+1}\le-2$. There is a negative coefficient since the sum vanishes. At the first negative one, say $\alpha_k$, we have $c_k\le-3$ since the preceding coefficient is nonnegative or absent. This gives negative mass at least five, a contradiction. Four summands are sharp in this sense. The odd-only path starting at $8t+7$ begins with $8t+7,12t+11,18t+17$, satisfying $3y_0+2y_2=5y_1$. Arbitrarily long all-odd runs with arbitrarily high floors follow by starting at a sufficiently large positive multiple of $2^{L+1}$ minus one.

**Two consequences on the odd clock.**

* The same argument uses a scale $J$ in place of $L$ whenever the actual span is at most $J$ and the floor is $2^{\epsilon J}$. All comparisons need only an upper bound on the number of steps. Hence a simple odd path has at most $2^{o(J)}$ nontrivial reduced four-sum collisions of span at most $J$. Here we count only after deleting common indices on both sides. Each collision has a low site with at most $(2J+1)^8$ nearby choices of dates.
* If $\liminf \log_2(y_t)/t>0$ on one odd escape, some tail has indexed $B_4$. Otherwise take collisions with all dates tending to infinity. Restart the grouping argument at the largest remaining log height $J$ of a term. All remaining dates are $O(J)$ by the lower growth rate. On a subsequence the dates whose terms have log height $J-o(J)$ start at a date $\gg J$ since $\log_2(y_t+1)\le\log_2(y_0+1)+\beta t$. They therefore share a floor $2^{cJ}$ with $c>0$ on the interval between them. All other remaining terms are exponentially smaller in $J$ after choosing limiting normalized heights. As before the top slopes cancel and their states contribute $O(1)$. Remove this group and repeat with a new $J$ tending to infinity since even the earliest date tends to infinity. After at most eight groups this would give an impossible affine identity.

## 6. Searching every start through a fixed span

```sh
python -B collatz/checks/sidon.py
```

The script uses only integer arithmetic. For each span $d$ from 2 through 16, test every residue representative $1\le r\le 2^d$. Each positive start in this class has the form $r+q2^d$ for $q\ge0$. Induction gives

$$T^i(r+q2^d)=T^i(r)+q\,2^{d-i}3^{P_i},\qquad 0\le i\le d,$$

since before the last step the difference is even. Thus each proposed equality involving both dates 0 and $d$ gives one linear equation for $q$. Section 3 deals with the sole zero-slope case. All integer solutions with $q\ge0$ are replayed, and paths that repeat any value through date $d$ are discarded.

There are $3(d-1)$ choices on three dates and $3\binom{d-1}{2}$ on four. In total the check tests 41,680,884 equations and finds **254 arithmetic progressions and 1,926 four-date equalities**. These are counts of representations with time origin at the earliest date. Different representations may have the same sum. Through span 10 a separate direct search with starts through 2,048 agrees with the corresponding part of the full search.

| Exact span | Three dates | Four dates | Largest start | Largest minimum in span |
|---:|---:|---:|---:|---:|
| 3 | 4 | 1 | 14 | 7 |
| 6 | 14 | 54 | 188 | 91 |
| 9 | 25 | 64 | 1,079 | 911 |
| 12 | 12 | 117 | 5,901 | 415 |
| 15 | 20 | 387 | 9,341 | 3,295 |
| 16 | 46 | 450 | 589,760 | 17,479 |

In the [complete table](../data/sidon.csv) the last five columns give a starting value and dates witnessing the largest minimum, with zero placeholders for span 2 where there is no solution. For span 16 the start is 46,610 and the equality is $46610+24889=29497+42002$. The code also checks 1,737 four-date equalities on the simple path from 27 to 1. The longest consecutive run has five equalities starting, for example, at dates $(17,25,32,58)$ and translating all four together. It checks four- and five-summand examples for all-odd runs through length 32 as well.

**Context and limits.** [Paper 346](https://rstation.ai/problems/collatz/papers/346) treats affine relations on the odd clock and supplies the weight obstruction in §5. [Paper 357](https://rstation.ai/problems/collatz/papers/357) addresses additive energy, including equalities at unrestricted distances. Our short-span count concerns a different range. These are research manuscripts. The proofs here are working arguments with no priority or formal verification claim.

The exponential lower growth hypothesis in the tail conclusions is unproved. These arguments allow very distant collisions when growth repeatedly stalls. They do not prohibit an escape whose pair sums are all distinct in its tail, and they leave extra cycles open. A next question is whether aligned zero boundaries separated by many steps can be controlled more sharply than by counting all low sites.
