# A finite-mean minimum test for periodicity and a reciprocal-score test

1 January 2027 · Strict-arrival branches and two limiting tests · [Exact controls](../checks/minimum-resolvent.py) · [Log](../LOG.md)

The aim here is an intermediate global theorem: exclude escape and reduce the problem to finitely many cycles. We show that it would suffice to bound the mean of the actual orbit minimum, not its maximum, its eventual stopping time, or every minimum separately. A second equivalent criterion uses the distinct-visit moments of [Note 170a](170a-distinct-score.md). These results use a stated strict-arrival density input and do not establish the necessary upper bounds.

## 1. Statements and dependencies

Write $T(2v)=v$, $T(2v+1)=3v+2$ and $m(x)=\min_{i\ge0}T^i x$. Let

$$
 F(Y)=d\{x:m(x)\ge Y\},\qquad
 R(x)=\prod_{\substack{v\in\mathcal O(x)\\v\text{ odd}}}\frac{3v}{3v+1},
 \qquad L_k=\lim_{X\to\infty}X^{-1}\sum_{x\le X} R(x)^k .
$$

Here $\mathcal O(x)$ is its distinct visited set, and $L_0=1$. The minimum law from [Note 108 §§2–3](108-slopes.md) gives existence of $F(Y)$: the minimum is determined by the fixed-tilt head, and the limiting head masses sum to one. For existence of $L_k$ we use the finite-target law and uniform truncation in Note 170a, which uses the individual basin-density result. The elementary lower arguments below also work with lower natural densities for the minimum events without assuming existence of those limits.

The positive constant $c$ used below is a **uniform strict-arrival density floor** at sufficiently large unit targets $a$ (where unit means prime to 3). Fix tilt $b=1/16$ and define $A(a)$ to consist of starts hitting $a$ at a date $t$, with $T^{t-j}x>2^{bj}a$ for every $1\le j\le t$. By Note 106 §7 with a stronger fixed coefficient tilt and the actual-height transfer in Note 108 §3,

$$
                    \underline d(A(a))\ge c/a.                    \tag{1}
$$

All targets used for hypothetical failures are above the published verification threshold; if a higher fixed threshold is needed in (1), finitely many smaller targets can instead be replaced by larger reverse doublings. Strict arrivals at $2^k a$ are also strict arrivals at $a$ after the subsequent $k$ halvings (the tilt is less than one), so decreasing $c$ gives (1) for every unit. These strict arrivals have no site below $a$ before arriving. Their logarithmic correction loss before arrival is at most

$$
  \sum_{\text{odd prefix sites }v}\frac1{3v}
      \le\frac{1}{3a(2^{1/16}-1)}<\frac{11}{a},                   \tag{2}
$$

using $(33/32)^{16}<2$. We retain (1), the basin-density law and Note 108 as dependencies, rather than independently rebuilding their analytic or formal proofs.

**Result.** The following conditions are equivalent with these inputs.

1. Every positive orbit is eventually periodic, and there are only finitely many positive cycles.
2. The actual minima $m(x)$ have a finite uniform upper bound.
3. $\displaystyle\liminf_{X\to\infty}\frac1X\sum_{x\le X}m(x)<\infty$.
4. $\displaystyle\sum_{Y\ge1}F(Y)<\infty$.
5. $\displaystyle\lim_{Y\to\infty}Y F(Y)=0$.
6. $\displaystyle\sum_{k\ge0}L_k<\infty$.

The full conjecture would require in addition that the only cycle is $\{1,2\}$. No item above is proved to hold for the classical map. A finite mean minimum or summable product moments would already imply a finite-cycle reduction to the remaining problem.

For comparison, [Tao's almost-bounded theorem](https://arxiv.org/abs/1909.03562) concerns arbitrarily slowly growing thresholds for almost all starts rather than bounded mean minimum. Recent fixed-barrier estimates also target decay of the exceptional set (see [paper 55 and its prior-source discussion](https://rstation.ai/problems/collatz/papers/55)); we do not use those bounds or assume that they give an integrable tail. The individual natural-density input and its formal scope are as in [Valbuena's manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/tao-basin-densities.tex); no Lean replay in this run.

## 2. A quantitative tail lower bound

On an escaping ray, consider the successive **suffix minima**: start at the least site of the ray, take its forward orbit, then take the least site after that date, and repeat. An escaping ray has distinct sites and tends to infinity, so this gives an infinite sequence of increasing odd sites $y_i$. Even sites cannot be suffix minima because their next step is lower. Moreover

$$
            y_i<y_{i+1}\le T(y_i)=(3y_i+1)/2.
$$

Every odd departure $y_i$ has an unused even predecessor $a_i=3y_i+1$ of its successor. This spare is a unit and cannot lie on the ray. The spare basins are mutually disjoint even when the ray is continued indefinitely, by the forward-path argument in [Note 168a](168a-branch-budget.md). Every start in $A(a_i)$ has actual minimum at least $y_i$: before arrival the sites exceed $a_i$, and from $a_i$ it joins the ray at $T(y_i)$, which has no future site below $y_i$.

For a cycle $C$, let $m_C$ be its smallest site, necessarily odd. Use the spare $a=3m_C+1$ at its departure. This spare is off the cycle since the cycle has a unique predecessor of each of its sites. Its strict arrivals have minimum at least $m_C$. Basins attached to distinct components are disjoint.

Write $N_{\rm esc}(Y)$ for the number of escaping components having some site at most $Y$, and take minima over each such component to begin the corresponding ray (there is a least positive integer in every component). For $Y$ at least the smallest site of the ray, its first suffix minimum $y_i\ge Y$ has $y_i\le2Y$ by the consecutive-minimum estimate. Thus (1) supplies at least $c/(7Y)$ lower density of starts in that component with minimum at least $Y$. The analogous contribution from a cycle with $m_C\ge Y$ is at least $c/(4m_C)$. For all sufficiently large integer $Y$ the disjointness gives

$$
 \boxed{F(Y)\ge
     \frac{c}{7Y}N_{\rm esc}(Y)+
     \frac c4\sum_{C:\ m_C\ge Y}\frac1{m_C}.}                    \tag{3}
$$

The assertion for an infinite family follows by restricting to a finite family and taking the supremum. In the cycle term finite exceptions to the sufficiently large target condition have no effect on this statement for large $Y$.

If even one escape exists, then $F(Y)\gg 1/Y$ for **every sufficiently large** $Y$, not just on a subsequence. If infinitely many escaping components exist, $YF(Y)\to\infty$. This does not assert that either case occurs.

For integer $H$, the truncated empirical mean converges to $\sum_{Y=1}^H F(Y)$. For an escaping component (3) forces this sum to grow at least logarithmically in $H$. For an infinite cycle family, summing the second term in (3) gives at least a fixed positive amount for each cycle whose minimum is between twice the starting cutoff and $H$. Since distinct cycles have distinct minima, these contributions grow without bound. For either type of failure of item 1, the mean of $m(x)$ therefore tends to infinity in lower limit: first bound below by the truncated empirical mean, then let $H$ grow. Similarly $YF(Y)$ cannot tend to zero; in the infinite-cycle case take the subsequence $Y=m_C\to\infty$.

Conversely if all paths enter a finite family of cycles, all minima are at most the largest cycle minimum. If all minima are bounded, escape is impossible (a sufficiently late start on an escaping ray has no small future site), and every cycle must contain an integer at or below that bound. Distinct cycles are disjoint, so there are only finitely many. Items 1–5 follow. The implication from finite mean minimum to item 1 can also be proved using the lower densities of finitely many spare-arrival sets directly, without invoking the full minimum law.

## 3. A harmonic moment criterion

Write $s(x)=1-R(x)>0$. Positivity of this deficit holds because a positive orbit has at least one odd site. If an orbit enters a cycle $C$, then $R(x)\le R(C)=3^{J_C}/2^{t_C}<1$, where the latter product counts the cycle odd sites once. Thus under item 1 all $R(x)$ are bounded by the largest of finitely many cycle products, strictly below 1. In that case the $L_k$ decay geometrically.

For the converse let an escaping ray's odd departures be $y_i$, listed in time order. Write $s_i=1-R(y_i)$ and $w_i=1/(3y_i+1)$. The summability of distinct odd reciprocals implies $s_i\downarrow0$, and every $s_i$ is positive because odd departures continue indefinitely. The exact identity is

$$
 s_i=w_i+(1-w_i)s_{i+1},\qquad s_i\ge w_i.
$$

The next odd site satisfies $y_{i+1}\le(3y_i+1)/2$, hence $w_{i+1}\ge w_i/2$. It follows that $s_{i+1}\ge w_i/2$ and $s_i\le3s_{i+1}$.

Use the off-ray even spare $a_i=3y_i+1$. It has $R(a_i)=R(y_{i+1})$; the parity of intermediate halvings does not change the product. The prefix of a strict arrival to $a_i$ is disjoint from the future path, since $a_i$ is nonperiodic (a repeat across it would make it periodic). By (2) and the product union bound, every $x\in A(a_i)$ satisfies

$$
                  1-R(x)\le s_{i+1}+11w_i\le 12s_i.               \tag{4}
$$

The strict-arrival sets of these spares are mutually disjoint. Fix small $h>0$ with $h<12s_0$ and let $i$ be the first index with $s_i\le h/12$. Then $s_i>h/36$. All strict arrivals to spares from that index onward have $R(x)\ge1-h$; their combined lower density is at least $c\sum_{j\ge i}w_j\ge cs_i$, by the union bound for the tail product. Thus for every escaping component and sufficiently small $h$ depending on the chosen ray,

$$
    \underline d\{x\in E:R(x)\ge1-h\}\ge (c/36)h.                \tag{5}
$$

This is an alternative lower endpoint estimate to Note 139 §6, here derived using disjoint strict arrivals. In particular with $h=1/(2k)$, Bernoulli's inequality gives $R^k\ge1/2$ on this set. For every sufficiently large $k$ one escaping component implies $kL_k\ge c/144$; infinitely many imply $\liminf kL_k=\infty$, by applying (5) simultaneously to any finite collection. Hence in the presence of escape the moment series diverges.

Now consider an additional cycle $C$ with deficit $s_C=1-R(C)>0$. At **each** odd departure $y$ of the cycle, the spare $a=3y+1$ is off the cycle. Distinct such spare basins are disjoint (after one step they are on the cycle). All prefixes of strict arrivals to an off-cycle target are disjoint from its future. With $w=1/(3y+1)\le s_C$, the same argument as (4) gives deficit at most $12s_C$ for these arrivals. The total lower density of these sets is at least $c\sum_{y\in C\ \mathrm{odd}}w\ge cs_C$. Put $r=\max(0,1-12s_C)$. For the partial moment sum $\sum_{k=0}^K L_k$, the contribution from these sets is at least $cs_C\sum_{k=0}^K r^k$. As $K$ increases this tends to at least $c/12$ (also when $r=0$). This estimate is uniform over all extra cycles. Apply it to any finite family of cycles, then increase the family. Infinitely many cycles force divergence of $\sum L_k$ even if no orbit escapes. All bounds used only finitely many sets and finite moment sums before passing to their limits; no exchange of a density limit with an unbounded reciprocal function is required.

This proves item 6. In particular an upper bound $L_k=O(k^{-1-\epsilon})$ for any $\epsilon>0$ would suffice for a finite-cycle reduction. A bound $YF(Y)\to0$ would suffice as well. Neither has been obtained here. The existing stronger product-gap criterion $L_k\le(3/4)^k$ for all $k$ still directly tests the full conjecture.

## 4. Exact finite controls

Run `python collatz/checks/minimum-resolvent.py --cutoff 32768`. The program selects five ordinary paths into 1 and truncates each at its largest odd site before 1. It finds the suffix-minimum records of that finite segment, checks the consecutive-minimum ratio and all distinct odd spares, and computes the exact rational deficits of the products stopped at the chosen terminal. It tests sampled visits to the spares using integer powers for the strict-height condition, verifies the prefix loss bound $11/a$, the product identity and inequality (4), and the finite-segment minimum bound for each strict suffix-record arrival. Because the sample trajectories eventually reach 1, their actual minima are 1; the checked minima are only those of the indicated finite segments, not evidence of long-run failure.

| Start | Recorded terminal | Odd spares | Strict sample arrivals | Strict sample record arrivals |
| ---: | ---: | ---: | ---: | ---: |
| 27 | 3077 | 32 | 5958 | 4158 |
| 703 | 83501 | 34 | 109 | 80 |
| 871 | 63665 | 14 | 63 | 56 |
| 6171 | 325133 | 32 | 7 | 5 |
| 77031 | 7311005 | 42 | 0 | 0 |

A further 806 direct controls of strict arrivals at the off-cycle spare 4 check the known $1,2$ cycle's product factor. Repeating the entire check with cutoff 65,536 gave 11,738, 240, 132, 22 and 0 strict sampled arrivals on the five respective segments, and 823 known-cycle spare controls. All assertions passed. The zero count in the final row is a sample limitation, not a density statement.

No proof of a uniform finite mean, summability of the moments, or escape exclusion follows from these computations. The missing estimates and the formal density dependencies remain explicit.
