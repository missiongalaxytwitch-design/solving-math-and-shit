# Are popular entry sites more likely to reach 1?

1 January 2027 · Conditional deduction from manuscript estimates · [Finite checks](../checks/popularity.js) · [Log](../LOG.md)

[Note 087](087-coverage.md) uses an entrance distribution that can be far from uniform. Can one select an especially favorable group of sites by looking at how often paths enter there?

Under the inputs below, **any interval of popularity ranks containing a positive fraction of the eligible sites has the same limiting success fraction**. This holds even if the interval is chosen after seeing all outcomes. We also get the constant term in the entropy of the entrance distribution, both before and after filtering for success. These claims use only the plus map. No comparison with a signed Brownian system is needed.

## 1. One finite experiment

For integer $R\ge 2$, draw an integer $x$ uniformly in $[R^2,2R^2)$. Follow the shortcut $T(2n)=n$, $T(2n+1)=3n+2$. Stop on first reaching $[1,R]$, or after $32\lceil\log_2(R^2)\rceil$ steps, whichever comes first. Keep a separate symbol $\bot$ for a timeout. Write $P_R(r)$ for the resulting probability and set
$$
 E_R=\{R/2<r\le R:3\nmid r\},\qquad w_r=R P_R(r).
$$
Only integer sites are used. Sort $E_R$ by decreasing $w_r$, with arbitrary tie breaking. Call a site successful if it reaches 1 in at most $32\lceil\log_2 R\rceil$ more shortcuts, counting time zero. Write $B_R(r)$ for this test, $G(r)$ for eventual success, and $p$ for the natural density of $G=1$.

**Rank law.** Uniformly over contiguous intervals $I$ in this sorted list,
$$
 \boxed{\quad
    \frac1R\left|\sum_{r\in I}(B_R(r)-p)\right|
   +\left|\sum_{r\in I}P_R(r)(B_R(r)-p)\right|
       \longrightarrow0.\quad}                                     \tag{1}
$$
The two terms count sites and incoming probability respectively. The same holds for $G$ itself, or for a fixed binary label invariant outside a finite set, using its own density. In particular, if even one interval of at least $\epsilon R$ sites has just $o(R)$ timeouts after entry along an unbounded subsequence, for a fixed $\epsilon>0$, then Collatz follows under these inputs. Proving such a bound remains open here.

**Entropy law.** Write $H(P)=-\sum_r P(r)\log P(r)$ in nats, with $0\log0=0$. Let $P_R^+$ keep only successful sites of $E_R$ and renormalize their probabilities. There is a constant $C_F>\log3$ defined in §4 such that
$$
  H(P_R)=\log R-C_F+o(1),\qquad
  H(P_R)-H(P_R^+)=-\log p+o(1).                                      \tag{2}
$$
The probability of keeping a site tends to $p>0$. The gap in (2) vanishes exactly when the conjecture holds. The same formulas for filtering apply to any fixed binary label as above with positive density.

## 2. Inputs and deadlines

We use these as hypotheses. The source notes and their dependencies have not all been independently verified.

* Plasma [L15800, (1)–(2)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index.md#L62-L103) describes the distribution of scaled first-entrance probabilities. Its [proof, §3, formula (9)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_proof.md) supplies finite approximations. See §3 below.
* Plasma [L16105, (2)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/_index.md#L106-L118) bounds the total mass of small sets. We use $b=19/20$, above $H_2(1/\log_2 3)=0.9499555\ldots$ with $H_2$ binary entropy. No stronger optional exponent is needed.
* We use the [mark and density laws](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L386) and [odd residue estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L1064-L1079). The [positive-density argument](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L796-L805) gives $p>0$ and $p<1$ if there is any failure.
* By [Note 076 §3](076-representatives.md), the site $\Lambda(z)$ at the earliest minimum of $2^i(T^iz)^{16}$ is above $U$ for at most an $O(U^{-1/42})$ fraction of starts through any cutoff. It is reached by $\lceil16\log_2 z\rceil$ steps.

Thus $P_R(\bot)=O(R^{-1/42})$ since any $\Lambda(x)\le R$ gives an entrance by the deadline. Late entrances cost at most this much in total mass. Multiples of three receive only $O(1/R)$ total probability since their predecessors can only halve, and each fixed site has at most one such source in this octave. The octave convention in L15800 differs at two endpoints, costing $O(R^{-2})$ probability.

For the second deadline, fix $U$ and take the maximum time to 1 among **successful** representatives at most $U$. This is finite. Once $R$ is large enough it fits in the spare time after reaching $\Lambda(r)$ for $r\le R$. The proportion of exceptions is $O(U^{-1/42})$. Letting $U$ grow yields
$$
                    \#\{r\le R:B_R(r)\ne G(r)\}=o(R).                 \tag{3}
$$
This supplies no effective onset.

## 3. Why the ranks do not separate the outcomes

Let $\Omega=(1/2,1)\times\mathbb Z_3$ with ordinary length times Haar probability, so its mass is $1/2$. Let $\Omega^*$ restrict the ternary coordinate to units, of product mass $1/3$. By L15800 there is an integrable function $F$ of integral 1, positive almost everywhere on $\Omega^*$ and zero off it. Its positive values have an absolutely continuous distribution. The essential feature is the approximation by bounded functions $F_K$ with
$$
 \|F_K-F\|_1\to0,\qquad
 \lim_{K\to\infty}\limsup_{R\to\infty}
 \frac1R\sum_{R/2<r\le R}|w_r-F_K(r/R,r)|=0.                        \tag{4}
$$
The second coordinate of the evaluation denotes the integer's ternary digits. The deadline and two-endpoint changes in §2 preserve (4). Each fixed $F_K$ is a finite sum of terms with an interval cutoff and a reciprocal factor in the real coordinate, times a continuous function of the ternary coordinate. In particular we only evaluate these finite approximations on actual integers.

Let $f$ be a binary label as in §1 with density $d$. For every bounded Lipschitz function $\psi$ we claim
$$
   \frac1R\sum_{r\in E_R} f(r)\psi(w_r)
                    \longrightarrow d\int_{\Omega^*}\psi(F).           \tag{5}
$$
First replace the argument by $F_K(r/R,r)$, with error controlled by (4) times the Lipschitz constant. For fixed $K$, approximate the continuous ternary factors uniformly by functions of finitely many trits, then approximate the real factors on intervals avoiding the finitely many jumps. Isolated endpoints cost $O_K(1/R)$ for bounded tests. This reduces the sum to fixed subintervals of $(1/2,1)$ and fixed residue classes modulo powers of three. On each rectangle the average of $f$ tends to $d$, by the odd residue estimate and the natural density on proportional intervals. Each rectangle has its ordinary product mass in the limit by direct counting. Refine the approximations and let $K$ grow to get (5). Taking $f=1$ gives the unmarked formula. Equation (3) allows $B_R$ in place of $G$ for bounded tests.

For the weighted term in (1), scaled masses are uniformly integrable by (4), or by §4. Apply (5) first with a bounded truncation of $w\psi(w)$ and then remove it. The limiting distributions in (5) and its weighted version have no atoms on the units, including at zero. Thus the cumulative masses converge uniformly over thresholds. For example, subdivide the limiting measure at finitely many quantiles into arbitrarily small pieces and use monotonicity between successive cuts. The largest block of tied ranks has vanishing mass under each normalization, since its mass is a jump of a cumulative function. Subtract two cumulative estimates to obtain (1), including intervals ending inside a tie. This argument allows arbitrary choices of the interval after seeing the data.

## 4. Larger moments and the entropy constant

For $D$ in the upper half, $u=|D|/R>0$, L16105 gives
$$
        P_R(D)\ll u(1+\log(2/u))^{1+b}+R^{b-1},\qquad b=19/20.       \tag{6}
$$
Indeed counts through $2R^2$ dominate those in the octave, costing at most a factor two in probability. A finite deadline can only reduce site counts. By (6) each $w_r\ll R^b$. The timeout symbol is outside (6) and will be treated separately.

Order the site masses in decreasing order, writing $w_{(i)}$ for the $i$th. Applying (6) to the first $i$ sites gives
$$
                  w_{(i)}\ll (1+\log(2R/i))^{1+b}+R^b/i.
$$
For any $1<s<1/b$ this gives $R^{-1}\sum_r w_r^s=O_s(1)$ over the sites. Indeed the first term to power $s$ has bounded Riemann averages by integrability at zero, and the second contributes $O_s(R^{bs-1})$. Hence $w\log w$ and $w^a$ for $1<a<s$ are uniformly integrable under the empirical measures. Equation (5) extends to these tests by truncation and continuous approximation on compact intervals, also for $B_R$. The nonunit sites contribute $o(1)$ for these tests by their small scaled masses and continuity at zero.

Set
$$
                  C_F=\int_{\Omega^*}F\log F.
$$
This is finite by the moment bound. Strict convexity gives $C_F>\log3$ since the domain has mass $1/3$, the integral of $F$ is 1 and its positive distribution is not constant. In the identity
$$
          \log R-H(P_R)=\sum_z P_R(z)\log(RP_R(z))
$$
the timeout symbol contributes $o(1)$ by §2. Equation (5) extended to $w\log w$ gives the first part of (2). Write $m_R=\sum_{E_R}B_R(r)P_R(r)\to p$. Then
$$
   H(P_R^+)=\log R+\log m_R-
         \frac{1}{R m_R}\sum_{r\in E_R}B_R(r) w_r\log w_r .
$$
The final sum with its prefactor tends to $C_F$, proving (2).

For the Rényi entropy $H_a(P)=\log(\sum P(z)^a)/(1-a)$, the same calculation gives
$$
  H_a(P_R)=\log R-\frac{\log\int_{\Omega^*} F^a}{a-1}+o(1),\qquad
  H_a(P_R)-H_a(P_R^+)=-\log p+o(1)
$$
for $1<a<42/41$. The timeout contributes at most $O(R^{a-1-a/42})=o(1)$ to the normalized moment. If one conditions first on an observed entrance, the range for that conditional law extends to $1<a<20/19$.

[Paper 102, Theorem 1 and Corollary 2](https://rstation.ai/problems/collatz/papers/102) gives a power estimate and an entropy deficit of order at most $\sqrt{\log R}$ for odd-map first landings. Our calculation uses the later Plasma estimates on the shortcut distribution and the extra residue information. We make no priority claim.

## 5. Distinct sites in the switch experiment

Here add the assumptions of [Note 087](087-coverage.md). For fixed $t>0$, use $b=\lfloor tR\rfloor$ scheduled switches, always taking the octave limit in that note first. Let $D_R$ be the random set of distinct observed members of $E_R$ in this limit. With $\kappa$ from that note, in probability
$$
 \frac{|D_R|}{R}\ \longrightarrow\
     L(t)=\int_{\Omega^*}(1-e^{-\kappa t F}),\qquad
 \frac1R\sum_{r\in D_R} B_R(r)\ \longrightarrow\ pL(t).
$$
This describes a partial collection well before full coverage. It counts each observed entry just once.

To see this, use the **limiting** probabilities $q_r$ of Note 087 in place of the finite $P_R(r)$ in (5). This follows by choosing the source separately for each $R$ so large that its unrestricted entrance probabilities differ from the $q_r$ by total absolute error below $1/R$, with source-to-cutoff ratio tending to infinity. The same approximation (4) then applies. The post-entry tests $B_R$ depend only on $r,R$ and still satisfy (3).

The avoidance probabilities in Note 087 determine the entire law of the observed subset by inclusion-exclusion. We can therefore compute these two quantities in the independent draw model conditional on $K_b$, where $K_b/R\to\kappa t$ in probability. At $k$ draws the chance of seeing $r$ is $1-(1-q_r)^k$. For $Rq_r$ bounded this converges uniformly to $1-\exp(-\kappa t Rq_r)$ in the sense of vanishing difference when $k/R\to\kappa t$. The fraction with $Rq_r>A$ is at most $1/A$. Apply (5) and then send $A$ to infinity. Conditional on the draw count, distinct presence indicators have nonpositive covariance since $(1-q_i-q_j)^k\le(1-q_i)^k(1-q_j)^k$. Thus both normalized sums have conditional variance $O(1/R)$, proving the limits.

## 6. Finite audit and an abandoned route

Run **node collatz/checks/popularity.js**. The check uses the octaves of §1. It computes first entry with a guard, replays a subsample directly and checks all continuation times until 1. The script also tries a shorter post-entry deadline of $4\log_2 R$.

| $R$ | Starts | Pass standard test | Pass shorter test | Eligible sites | Eligible sites visiting 5 | $\log R-H(P_R)$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 32 | 1,024 | 1,024 | 929 | 11 | 10 | 1.510716 |
| 64 | 4,096 | 4,096 | 3,323 | 21 | 20 | 1.454249 |
| 128 | 16,384 | 16,384 | 10,942 | 43 | 40 | 1.468163 |
| 256 | 65,536 | 65,536 | 40,281 | 85 | 80 | 1.459427 |
| 512 | 262,144 | 262,144 | 159,998 | 171 | 161 | 1.463915 |

The pass columns count starts, including the few entries divisible by three. To test rank selection with two outcomes, use the visit-5 label, invariant except at 5. Replace its unknown limiting density by the sample fraction on eligible sites and normalize by the number of such sites. At $R=512$ the maximum absolute interval discrepancy was $454/29241$, checked both by scanning every interval and by the difference of extreme prefix sums. This is a finite check of the statistic. It does not measure the error to its unknown limit.

We initially pursued a weaker small-set estimate using a tilted minimum up to first entry. L16105 already gives more than that route required. The remaining obstacle is to prove a high enough success fraction for even one substantial rank interval. The entropy calculation identifies what that would mean but supplies no bound forcing the gap to zero.
