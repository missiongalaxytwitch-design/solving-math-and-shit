# One inverse layer captures the accumulated record weight

1 January 2027 · Comparisons and a failed exponential test · [Exact rational checks](../checks/layer.js) · [Log](../LOG.md)

[Note 105](105-residues.md) asks whether a weighted sum over many path lengths can grow faster than linearly at a single target. We prove that it suffices to look at **one fixed number of odd steps**, allowing arbitrarily many even steps. The comparison holds target by target. We also supply an elementary argument for the two transfers used in Note 105, removing the need to assume those manuscript estimates for that comparison.

The linear bound remains open. It concerns the cost of counting first visits at a record. Even a proof of it would leave the decay and cycle issues in [Note 103](103-window.md).

## 1. Statement

Write $\theta=\log_2 3$ and $a=1/64$. Starting from $z$, reverse the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$. The moves are
$$
 y\mapsto 2y,\qquad y\mapsto(2y-1)/3\quad(y\equiv2\bmod3).
$$
Use ternary integers, or lift any finite calculation to a sufficiently large positive integer in the prescribed class. At reverse date $t$ with $j$ odd inverses so far set
$$
 W_t=2^t/3^j,\qquad L_t^b=\log_2 W_t-bt,\qquad w_t=1/W_t .
$$
A path passes the $b$ test if $L_i^b>0$ at every positive date through its end. The ordinary test has $b=0$. At final date $t$ give the path weight $w_t$. Define

* $Q_p^b(z)$ by summing over paths passing the $b$ test, stopped immediately at the $p$th odd inverse. Set $Q_0^b=1$.
* $V_t^b(z)$ by stopping instead at date $t$, allowing either last move. Set $V_0^b=1$.
* $K_q(z)$ by summing over ordinary paths ending at their $q$th odd inverse **at a new minimum of $L^a$**, including comparison with date zero. Take $K_0=1$ for the empty path and set $B_p=\sum_{q=0}^p K_q$.

Here a unit is a target prime to 3. The sums $Q_p^b$ use only $z\bmod 3^p$ and are finite since the unrestricted sum is at most $3^p$ by summing the weights of all positive gap lengths.

For every unit, uniformly in $p,t$,
$$
 \boxed{Q_p^0(z)\asymp B_p(z),\qquad V_t^0(z)\asymp 1+G_t(z).}       \tag{1}
$$
Here $G_t$ is exactly the sum in Note 105. A reverse prefix of length $h$ corresponds to forward scores $A_i=W_h/W_{h-i}$. The ordinary test gives the forward record, and the terminal minimum gives the forward tilt condition. There are no ties by unique factorization. A new minimum requires an odd inverse. Its date satisfies
$$
             \theta q<h<\theta q/(1-a)<2q.
$$
Consequently $1+G_p\le B_p\le 1+G_{2p}$. At nonunits $Q_p^0=0$ for $p>0$, $V_t^0=2^{-t}$ and $G=0$.

In particular the following are equivalent.

1. $\sup_z Q_p^0(z)=O(p+1)$.
2. $\sup_z V_t^0(z)=O(t+1)$.
3. $G$ has some positive exponential moment on uniform ternary digits.
4. The uniform linear first-visit bound (4) in Note 105 holds. Its restricted test (5), even with starts in the upper half alone, is also equivalent.

**Sources and scope.** We adapt the entropy and digit argument of [Plasma L15379 §§2–3](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof.md), the record estimates of [L16028 §1](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof.md), the arrival method of [L16020](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index.md) and the cut in [L13779](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof.md). The latter studies a density without our ordinary barrier. Below we use a fixed binomial spacer in the digit estimate, keep track of error on clipped intervals, and work with coefficient weights throughout. We give details so the comparison can be checked without taking the wider manuscript as a premise. No novelty or formal verification claim is intended.

## 2. Why one layer suffices

Sections 4–6 prove the following facts for either $b=a$ or $b=1/16$. Both $Q_p^b$ and $V_t^b$ are bounded above by an absolute constant, bounded below by a positive constant on units, and converge uniformly to the same continuous function $r_b(z)$ as their indices tend to infinity.

For the upper half of (1), cut the ordinary path at the minimum of $L^a$ including zero. The rest passes the $a$ test in its own coordinates. Conversely concatenation there preserves the ordinary test and has that minimum. With $u$ a prefix and $y_u$ its endpoint,
$$
 Q_p^0(z)=\sum_{q=0}^p\ \sum_{u\ \mathrm{in}\ K_q(z)}
                 w(u)\,Q_{p-q}^a(y_u).                              \tag{2}
$$
For $V_t^0$ the same sum uses prefix lengths $h\le t$ and factor $V_{t-h}^a(y_u)$. Uniform upper bounds prove the claim.

For the lower bound, $y_u$ might be a multiple of three. Delete the last odd inverse of each nonempty minimum prefix. Its predecessor is $2\bmod3$, its weight is $2w(u)/3$, and the resulting path still passes the ordinary test. Append paths passing the stronger $b=1/16$ test to reach exactly the required odd count or date. Their total weight before scaling is bounded below. Include the empty prefix separately using the unit root.

To check overlap, let $i$ be the retained date of a nonempty cut after deletion. Its $L_i^a$ is less than the value at any earlier date plus $\theta-1+a$, since the deleted move would set a new minimum. After any cut the stronger test increases $L^a$ relative to the cut by more than $(b-a)l$ at distance $l>0$. Two cuts on the same completed path therefore have distance
$$
                  l<(\theta-1+a)/(b-a)<13.
$$
At a fixed cut date the omitted move is unique. A one-step minimum prefix cannot pass the ordinary test, so the empty cut causes no ambiguity at zero. This proves (1).

It follows also that $Q_p^0$ and $V_t^0$ converge at every target, allowing infinity, to the same sum obtained by replacing the final factor in (2) by $r_a(y_u)$ and summing over all $q$. For finite $G$ use domination. For infinite $G$, apply the lower construction only to cuts with $q\le m$ and let the final odd depth tend to infinity. The global minimum of $L^a$ on every constructed path is at or before its retained cut, so the part of (2) with $q\le m$ already dominates $cB_m$. Pass to the limit in that finite sum, then let $m$ increase. By Note 105 the common limit is finite almost everywhere and the convergence also holds in every finite $L^r$, $r\ge1$.

## 3. What a martingale argument would have to handle

Let $\mathcal F_p$ reveal $p$ ternary digits of the target. At odd depth $p$ let $D_p$ denote the portion of $Q_p^0$ with $W\le3/2$. Include the empty path at zero. Then
$$
  \mathbb E[Q_{p+1}^0\mid\mathcal F_p]=Q_p^0-\tfrac12 D_p .          \tag{3}
$$
For each compatible prefix the next digit makes its endpoint uniform modulo 3, since changing the target by $3^p$ changes that endpoint by a power of two. A gap $g\ge1$ costs $3/2^g$ in relative weight and is integral with probability $1/3$. Only $g=1$ can fail the ordinary test, precisely for the displayed portion. No independence among different paths is used.

Thus $Q_p^0$ is a nonnegative supermartingale. A sufficient and necessary condition in §1 is $\sup_p\mathbb E\exp(cQ_p^0)<\infty$ for some $c>0$. The forward implication follows from (1) and Note 105. In the other direction any maximizing class has measure $3^{-p}$.

Simply exponentiating (3) fails. At $z=1\bmod9$ the depth-two weight is $8/7$. All surviving depth-two paths have $W\ge16/9$, hence no loss. The three depth-three weights for $z=1,10,19\bmod27$ are
$$
                 1376/1387,\qquad17264/9709,\qquad6392/9709.
$$
Their average is $8/7$, but they differ. Strict convexity gives an increase of the conditional exponential mean for every $c>0$. A bound on how such increases accumulate across depths is missing.

## 4. A digit estimate with a fixed spacer

Here is the elementary estimate used in the proof. For an interval $I$ of $D$ integers, a residue $c\bmod3$, and an event $E$ determined by $(T^n x,J_n(x))$ with $J_n$ the number of odd departures, for every fixed $N>0$ we have
$$
 \left|\sum_{x\in I\cap E}(3\mathbf1_{x\equiv c\bmod3}-1)\right|
             \ll_N D(1+n)^{-N}+2^n.                                  \tag{4}
$$

**Entropy budget.** On a fair word of length $d$ and count $K$, write $T^d x=(3^K x+P)/2^d$ and $U=P/2^d$. Here $P$ is the sum of $2^i3^{\#\text{ later ones}}$ over positions $i$ with a one, starting at zero. Fixing $K$ and $P$ determines the parity word, since it determines $x\bmod 2^d$. The parity bijection follows by lifting one bit at a time, as changing $x$ by $2^i$ changes $T^i x$ by the odd integer $3^{J_i}$. Appending a fair bit replaces $U$ by $U/2$ or $(3U+1)/2$, so $\mathbb E U=d/4$.

Read ternary digits from the low end with powers of two inverted. Write $[U]_k$ for its first $k$ digits and $u_j$ for digit $j$ numbered from 1. Put $\omega=\exp(2\pi i/3)$ and
$$
 I(d,s)=\mathbb E\left|\mathbb E(\omega^{u_{K+s}}\mid K,[U]_{K+s-1})\right|^2 .
$$
At $\ell=\lceil d/\theta\rceil$ the data $K,[U]_\ell,\lfloor P/3^\ell\rfloor$ recover the word. The last integer has mean at most $d/4$, hence entropy $O(\log(d+2))$ by comparison with a geometric distribution of that mean. The count has entropy at most $\log_2(d+1)$. Thus $\ell\theta-H([U]_\ell\mid K)=O(\log(d+2))$ in bits. For a ternary probability vector $\pi$ the squared character is $(3/2)\sum_i(\pi_i-1/3)^2$, bounded by a constant times $\theta-H(\pi)$ by convexity of $x\ln x$ with second derivative at least 1. Apply the entropy chain rule to all $\ell$ positions.

Take $d=64v$. We have $\ell\ge40v$, and $K>36v$ has probability $O(1/v)$ by variance. For each other count the digits $K+1$ through $K+2v+1$ lie inside these $\ell$ positions. Thus
$$
                  \sum_{s=1}^{2v+1}I(64v,s)\ll\log(v+2).              \tag{5}
$$

**Fixed split.** For $66v\le d$, use consecutive blocks of lengths $v,v,64v,d-66v$. Let $p_i,k_i,l_i$ denote preceding count, own count and following length for block $i$, with offset $U_i$. Then
$$
                    U=\sum_i 3^{K-p_i-k_i}2^{-l_i}U_i .
$$
Reveal the counts and $[U_i]_{p_i+k_i}$. These data include $K,[U]_K$. Given them, blocks are independent and the next output digit is a known translate of a sum of their next digits with unit coefficients. The conditional squared character factors. Revealing more information increases its mean square by Jensen. Drop factors two and four, each at most one. Conditional on the first block with count $k$, the second count $h$ has maximum atom $O(v^{-1/2})$ by the central binomial bound. The third factor averaged at those counts is $I(64v,1+k+h)$. Therefore
$$
          I(d,1)\ll v^{-1/2}\log(v+2)\, I(v,1).
$$
With $v=\lfloor d/66\rfloor$, iteration any fixed number of times gives $\sqrt{I(d,1)}\ll_N(1+d)^{-N}$ for every $N$.

**Prediction.** On a complete block of $2^n$ starts beginning at $s$, the word is fair. Predict the output by the unique integer congruent to $U$ modulo $3^K$ in
$$
       [3^K s/2^n,\ 3^K s/2^n+3^K).
$$
The true output is $3^K x/2^n+U$. Outside $K<n/3$, $U>3^{n/6}$ and the last fraction $3^{-n/6}$ of starts, the prediction is correct up to a possible endpoint, included in the error. The three exceptional proportions decay exponentially by a binomial bound, Markov's inequality and counting. Given $K,[U]_K$ the predicted output $y$ is fixed and $(2^ny-P)/3^K\bmod3$ is a permutation of the next digit. The character identity above and Cauchy–Schwarz bound the normalized predicted discrepancy by $O(\sqrt{I(n,1)})$. The exceptional starts cost exponentially little. Partition into complete blocks and one remainder to obtain (4).

## 5. Strict paths have small total extension error

Fix $b=a$ or $1/16$. At target $z$, let $M_t(j)$ be the portion of $V_t^b$ with $j$ odd moves. Write $R=2^t/3^j$. For a path with reverse site $x$ at date $t$, the affine identity gives
$$
 x/R=z-\tfrac13\sum_{i\le t,\ \mathrm{odd\ inverse}}1/W_i,\qquad
 C_b=1/(3(2^b-1)),\qquad R(z-C_b)\le x\le Rz.                           \tag{6}
$$
Use integer representatives when discussing intervals. Endpoint values in one cell $(t,j)$ are distinct because the forward path from each is determined. For arbitrary ternary targets, conclusions depending on finitely many digits follow by a lift.

For any interval clipping of the parent endpoints in a cell, the sum over retained parents of
$$
           \text{total weight of allowed children} - w_t
$$
is $O_{b,N}((1+t)^{-N})$ in absolute value. Here both single inverse moves are considered. The same estimate holds with no clipping.

To prove this, the even extension always contributes $w_t/2$. If the odd move passes the coefficient test it contributes $(3w_t/2)\mathbf1_{x\equiv2\bmod3}$. It suffices to bound the residue discrepancy divided by $R$. For large $t$ put $n=\lfloor bt/4\rfloor$, so $R>2^{bt}\ge2^{4n}$. In forward coordinates set $D_i=(1-b)i-\theta J_i(x)$. The cell imposes the final target, count, and $D_t>D_i$ for $i<t$. Inside the clipped interval from (6), drop just the comparisons for $i<n$. The remaining event is determined by $(T^n x,J_n(x))$ and (4) applies.

Each extra start has $D_i\ge D_t>D_{2n}$ for some $i<n$, requiring more than the fraction $(1-b)/\theta>1/2$ of ones between $i$ and $2n$. On a block of $2^{2n}$ starts, the parity bijection and a union bound give an exponentially small proportion. One remaining partial block costs at most $2^{2n}/R$ after normalization.

If instead the coefficient test forbids the odd move, then at positive $t$ we have $0<D_t\le\theta-1+b$. Every parent satisfies
$$
           J_n(x)>((1-b)n-(\theta-1+b))/\theta .
$$
Use the same fair-word count on blocks of $2^n$ to bound the entire normalized parent mass exponentially. Bounded dates, including zero, can be absorbed by changing constants. This proves the clipped estimate.

## 6. Two stopping rules, one limit

For the full cells set $e_0(0)=1$ and
$$
        e_{t+1}(j)=M_{t+1}(j)-\tfrac12 M_t(j)-\tfrac12 M_t(j-1)
$$
with zero outside the possible ranges. This is precisely the extension error from cell $(t,j-1)$ since the even extension is exact. Thus $\sum_j |e_t(j)|\ll_{b,N}(1+t)^{-N}$ for every $N$, uniformly in the target. With $P_t(j)=2^{-t}\binom tj$ we have $M=e*P$ by convolution in time and count. Summing gives
$$
       V_t^b=\sum_{s\le t,j} e_s(j),\qquad
       Q_p^b=\tfrac12\sum_{t\ge0} M_t(p)=\sum_{s\ge0,j\le p} e_s(j).
$$
Indeed a path stopped just after odd move $p$ can have any number of trailing doublings at total relative weight 2, also for the empty path. The second formula uses $\sum_{t\ge0}P_t(j)=2$ by the binomial series. Absolute summability justifies the sums.

Both converge uniformly to $r_b=\sum_{s,j}e_s(j)$, with error smaller than any inverse power of their indices. This is continuous since each finite-date function depends on finitely many digits. Its mean is positive. Averaging $V_t^b$ over targets cancels the factor $3^j$ against the probability $3^{-j}$ of the word. The resulting fair walk for $L^b$ has positive drift $1-b-\theta/2$. It has positive probability of always being positive after date zero. For example first force enough even moves, then the remaining independent walk has an almost surely finite lower infimum by the strong law.

Thus $r_b$ is bounded below by a positive constant on some class $y\bmod 3^k$. For any unit $z$, choose a bounded positive $g$ with $(1-b)g>\theta$ and
$$
                   2^g z\equiv1+3y\pmod{3^{k+1}} .
$$
This uses the fact that 2 generates the units modulo powers of 3. Indeed $4^{3^m}-1$ has exactly $m+1$ factors of three by induction on cubing. The order of 2 modulo $3^{k+1}$ is therefore $2\cdot3^k$. Prepending that gap and then using strict paths from its endpoint proves $r_b(z)\ge(3/2^g)r_b((2^g z-1)/3)$, uniformly positive. Uniform convergence gives lower bounds for large indices. For bounded dates use doublings, and for bounded odd counts repeat sufficiently large bounded gaps leading to units. This proves the facts used in §2.

## 7. Back to first visits

Here are replacements for the two inputs of [Note 105 §4](105-residues.md).

**Upper bound.** The total mass of strict $b$ paths over all $(t,j)$ with $u\le t-\theta j<u+1$ is bounded uniformly in $u,z$. Indeed the fair array $P$ has this property. After the first visit to the interval, the chance of being in it again $l$ steps later is at most the chance of a fair score increment at most 1, exponentially small for large $l$ by positive drift and a binomial bound. Convolution with the absolutely summable errors preserves the estimate. If $z\ge2C_b$, starts $x\le X$ have $R\le2X/z$ by (6). Multiply each weight by $R$ and sum these strips geometrically to obtain $O(X/z)$ pairs of starts and dates.

**Lower bound in the upper half.** Let $z\ge2C_b$ be a positive unit and $X\ge z$. The strict tree has at least $c_b X/z$ starts in $(X/2,X]$ with dates at most $b^{-1}\log_2(2X/z)$, all at first visits. For bounded $X/z$ one doubling chain suffices. Otherwise take all nodes with site $x\le X/2$ as the inside set. This is finite by (6) and $R>2^{bt}$ at positive dates. The total weight of edges exiting, measured at the child, is
$$
  1+\sum_{\mathrm{inside\ parents}}
       (\text{weight of children}-\text{weight of parent})
        +\text{weight entering from outside}.
$$
The root is inside. Re-entry only helps this lower bound. Through $t\le\log_2(X/(2z))$ all parents are inside. The full sum of the first two terms with all parents would telescope by dates to $r_b(z)$. The remaining dates have uniformly small total error as $X/z$ grows by §5, with or without clipping. Thus the exit weight is bounded below.

An exit is a doubling to a site $x\in(X/2,X]$, so its weight is at most $2z/X$ by (6). Every nonempty strict prefix ends above $z$, since retaining the finite geometric sum in (6) gives
$$
       x\ge R\big(z-C_b(1-2^{-bt})\big)>2^{bt}(z-C_b)+C_b>z .
$$
Thus each exit gives a distinct first visit. The deadline follows from (6).

**Applying the bounds.** For the upper direction of Note 105 we may assume $z\ge2(S+1)$ and $z\ge4C_a$, since otherwise the desired first-visit bound follows from at most $X$ starts. Its suffix site then satisfies $y\ge Az/2$ by the affine identity. Apply the upper bound with $b=a$ to its incoming prefixes. For the lower direction in the restricted test, use the lower bound with $b=1/16$ at the unit $w$ obtained by deleting the initial odd step in forward order. It gives exactly the strict coefficient inequality required for the cut multiplicity argument. The deadline gains at most 16 steps over the one used there, still within $2S$ for large $S$. The argument excluding short cycles at the lifted target and the rest of the proof in Note 105 apply unchanged. This proves item 4 of the equivalence without the two additional hypotheses. It does not establish the linear estimate itself.

## 8. Reproduction

Run **node collatz/checks/layer.js**. It computes the unrestricted mass $U_p$ by
$$
   2U_p(z)=U_p(2z)+3\mathbf1_{z\equiv2\bmod3}U_{p-1}((2z-1)/3),
   \qquad U_0=1,
$$
where the second term is evaluated only for eligible $z$. Iterating around the doubling cycle sums the infinite geometric tail exactly. On multiples of three $U_p=0$ for $p>0$. For the guarded sum, once $t>\theta p/(1-b)$ no further step at count at most $p$ can violate the test. Work back from unrestricted sums beyond that time. The script compares the ordinary result at every residue with a separate enumeration of the cuts in (2) using the strict table, and checks (3) by enumerating all possible lost parents. It uses exact rational arithmetic for the checks.

| $p$ | Classes | Mean $Q_p^0$ | Peak rounded down to six places | First maximizing residue |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 3 | $1/2$ | 1.000000 | 1 |
| 2 | 9 | $3/8$ | 1.142857 | 1 |
| 3 | 27 | $3/8$ | 1.778143 | 10 |
| 4 | 81 | $11/32$ | 1.547181 | 37 |
| 5 | 243 | $11/32$ | 2.265312 | 118 |
| 6 | 729 | $169/512$ | 1.971361 | 658 |
| 7 | 2,187 | $323/1024$ | 2.063086 | 604 |

The mean is nonincreasing, while the peak can move either way. The question is now whether the ordinary mass at one odd depth is always $O(p+1)$, including at the most exceptional target.
