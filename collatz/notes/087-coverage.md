# How many different entries do the switch tests see?

1 January 2027 · Conditional coverage theorem · [Exact checks](../checks/coverage.js) · [Log](../LOG.md)

Suppose we stop a Collatz path the first time it drops to $R$ or lower. Repeating the test from different points on one minus trajectory gives a collection of such entries. How many repetitions would it take to see every entry with positive density?

Under the assumptions below the transition takes place around a specific count of order $R\log R$, within a window of order $R$. Merging paths affect the center by a constant factor. We do **not** assume all entry sites are equally likely.

## 1. Statement

Use the shortcut $T_\pm$ that halves even inputs and takes odd inputs to $(3x\pm1)/2$. Fix an integer $R\ge8$. Write $J_R(y)$ for the first value at most $R$ on the plus path from $y$, including time zero, or $\infty$ if it never enters. Put
$$
  E_R=\{r:R/2<r\le R,\ 3\nmid r\},\quad
  n_R=|E_R|=R/3+O(1),\quad
  q_r=d\{y:J_R(y)=r\},
$$
where $d$ denotes natural density. Define $\tau_R$ as the unique positive solution of
$$
               \sum_{r\in E_R}\exp(-\tau_R q_r)=1.                   \tag{1}
$$

Choose a uniform integer $2^M\le x<2^{M+1}$. Let $N=\lfloor M/\log_2(4/3)\rfloor$. For $0\le i<b$ start a plus path from $T_-^{j_i}x$ at $j_i=2\lfloor(1-2^{-i})N\rfloor$. Record its first entry within $32M$ plus steps, disregarding missing entries. Let $C_R(b)$ be the limiting probability as $M\to\infty$ that **every** member of $E_R$ occurs among these records.

**Claim under §2.** There is an absolute constant $\kappa\in[1/(3+2\sqrt2),1/2]$, independent of the entrance probabilities, such that for bounded real $s$,
$$
 \boxed{\displaystyle
 C_R\left(\left\lfloor\frac{\tau_R+sR}{\kappa}\right\rfloor\right)
     =\exp\left(-\sum_{r\in E_R} e^{-(\tau_R+sR)q_r}\right)+o(1)
 }\qquad(R\to\infty).                                                \tag{2}
$$
At the center this tends to $e^{-1}$. For any sequence of positive trial counts $b=b_R$, coverage tends to 0 if $(\kappa b-\tau_R)/R\to-\infty$ and to 1 if this quotient tends to $+\infty$. Here and below $\log$ without a subscript is natural.

The limit in $M$ always comes first at fixed $R,b$. There is no effective estimate here for a sufficient $M$. The calculation of $\tau_R$ itself requires the limiting entrance probabilities.

## 2. From paths to draws

We use the following inputs as hypotheses. We have not independently verified all the manuscript arguments involved.

* The [Plasma landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L386) gives the densities since $J_R$ is invariant above $R$. An entry from above must be a halving, so it lands above $R/2$. A multiple of three has only halving predecessors under $T_+$, hence has density zero as a fixed entry site.
* The [strict predecessor count, part (b)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L633-L677) gives an absolute $a>0$ with $q_r\ge a/R$ on $E_R$. Indeed use target $2r$. All earlier sites on the selected paths exceed $2r>R$, and the next step is halving to $r$. Dividing the count through $X$ by $X$ and passing to density gives the bound. In particular (1) is well defined, and Jensen's inequality together with $\sum q_r\le1$ gives
$$
              n_R\log n_R\le\tau_R\le (R/a)\log n_R .                \tag{3}
$$
* Use the conditional switch comparison [Note 086 §2](086-persistence.md) for each binary label $1_{\{J_R\notin D\}}$, $D\subseteq E_R$. Its only possible defects are at most $R$. The deadline replacement of [Note 085 §6](085-switch.md) still works. If the representative is at most a fixed $L$, an eventual entrance either occurs by the representative time or takes at most a further constant depending on $L,R$, by taking a maximum over the finitely many representatives that enter. The comparison and the representative tail have the same errors. First take $M$ large and then $L$ large.

Let $K_b$ be the number of distinct Brownian endpoints in Note 086. The limiting probability of missing all members of $D$ is $\mathbb E(1-\sum_{r\in D}q_r)^{K_b}$. Inclusion-exclusion gives
$$
          C_R(b)=\sum_{D\subseteq E_R}(-1)^{|D|}
                          \mathbb E\left(1-\sum_{r\in D}q_r\right)^{K_b}.
$$
Thus the coverage probability is exactly that for $K_b$ independent draws, sampled independently of the count, with probabilities $q_r$ and an extra unused outcome of mass $1-\sum q_r$. Only binary comparisons are needed. We never condition the original integer paths on a Brownian partition.

## 3. The effective number of draws

This section concerns only the Brownian model. Use a Brownian source path and emit particles from its current position at times $1-2^{-i}$ for $0\le i<b$. The particles move independently of the source and one another until meeting, then coalesce with one another. All variance rates are $1/2$, and the end time is 1. By deletion consistency and reflection as in [Note 085 §4](085-switch.md), two particles born $j$ indices apart have the same endpoint with probability
$$
            c_j=\frac2\pi\arcsin(2^{-j/2})\le2^{-j/2}.
$$
Indeed the earlier particle's displacement from the source at the second birth has variance equal to the time between births. Its difference from the second particle subsequently has variance rate 1 until contact. Reflection gives the comparison between two scaled absolute normal variables used in that note.

Let $I_i$ indicate that endpoint $i$ differs from **all later** endpoints. Then $K_b=\sum_{i<b}I_i$. Let $a_h$ be the probability of differing from just the next $h$ endpoints, with $a_0=1$. This does not depend on $i$ by Brownian scaling and translation. By consistency the $a_h$ decrease to a limit $\kappa$, with
$$
    0\le a_h-\kappa\le\sum_{j>h}c_j,\qquad
    \mathbb E K_b=\sum_{h=0}^{b-1}a_h=\kappa b+O(1).
$$
We have $\kappa\le a_1=1/2$. If the endpoint classes have sizes $m_j$, Cauchy–Schwarz gives $K_b\sum_jm_j^2\ge b^2$. The second factor counts ordered pairs with equal endpoints, including the diagonal. Applying Jensen to its reciprocal yields
$$
  \frac{\mathbb E K_b}{b}
    \ge\left(1+2\sum_{j=1}^{b-1}(1-j/b)c_j\right)^{-1}
    \ge (3+2\sqrt2)^{-1}.
$$

In fact $\operatorname{Var}K_b=O(b)$. For $i<j$ put $h=\lfloor(j-i)/2\rfloor$. Truncating the test for $I_i$ after $h$ later indices costs at most $\sum_{v>h}c_v$ in error probability. By consistency it now suffices to retain the groups $[i,i+h]$ and $[j,b-1]$. Simulate them separately with independent drivers conditional on the source. Their internal endpoint partitions are independent even after averaging over the source, since they depend only on disjoint source increments within their respective groups and the independent drivers.

Couple this experiment to the combined one up to the first contact between groups, using [Note 086 §3](086-persistence.md). Any such contact in the combined experiment creates an equal cross-pair at time 1. Its probability is bounded by
$$
    \sum_{u=i}^{i+h}\sum_{v=j}^{b-1}c_{v-u}
                   = O(2^{-(j-i)/4}).
$$
This follows by summing the two geometric series starting at the closest pair. Thus the covariance of $I_i,I_j$ is of the same order, including the truncation error. Summing gives the variance bound.

## 4. The coverage window

Let $t=\kappa b$ with $b$ as in (2). Sandwich the number of draws between Poisson counts of means $t-R^{3/4}$ and $t+R^{3/4}$, all using the same independent list of draws. The ordering holds except with probability $o(1)$ by §3, (3), and Chebyshev applied separately to the three counts. More draws preserve coverage. At a Poisson count of mean $u$ the category counts are independent Poisson variables of means $u q_r$. The coverage probability is
$$
                       \prod_{r\in E_R}(1-e^{-u q_r}).
$$
For either choice of $u$ we have $u/R\ge(\log R)/4$ for sufficiently large $R$ by (3). The terms $Rq_r>8$ contribute $O(R^{-1})$ to the sum of missing probabilities, also at $u=\tau_R+sR$. For $Rq_r\le8$, replacing $u$ by $\tau_R+sR$ changes each missing probability by a relative $o(1)$ uniformly. Their total is bounded by $e^{8|s|}$ at that date by (1), and the maximum is $o(1)$ since $Rq_r\ge a$. Expanding the logarithm of the product now gives (2) at both ends of the sandwich.

For fixed $s>0$, the sum in (2) is at most $e^{-as}$. For fixed $s<0$ it is at least $e^{a|s|}$. Monotonicity in $b$ gives the two claims outside the window. For bounded $s$ it stays bounded above and away from zero by the same split at 8 and (1). No single limiting shape for that sum is assumed.

## 5. What this tests

A complete set of entries, each followed to 1, certifies **every** integer $y\le R$ prime to three. Double $y$ until it lies in $(R/2,R]$. Its doubled value was certified and the initial halvings bring it back to $y$ before reaching 1, unless $y=1$ which is already settled. It also certifies all integers through $\lfloor R/2\rfloor$, since after removing powers of two the odd shortcut reaches a number prime to three at most $R$.

Conversely, a single failure at $m$ gives a failing unit $u\le 2m$ by the same odd shortcut. Every $R\ge2m$ has the failing entry obtained by doubling $u$ into the band. On complete coverage at least one of the plus paths then fails, even with unlimited time. The hard part is proving **success after entry**. Coverage alone works in either case.

Run **node collatz/checks/coverage.js**. An integer dynamic program agrees with inclusion-exclusion for 0 through 60 draws from a weighted six-outcome distribution, including one unused outcome. The trajectory test uses nine scheduled dates and separately permits every integer date through $2N$.

| $M$ | $R$ | Sites required | Scheduled dates after deduplication | Starts covering all on schedule | Starts covering all using any dates |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 12 | 4 | 6 | 10 | 388 |
| 14 | 12 | 4 | 7 | 714 | 8,688 |
| 17 | 12 | 4 | 7 | 6,133 | 75,976 |
| 17 | 16 | 5 | 7 | 923 | 37,117 |
| 17 | 24 | 8 | 7 | 0 | 393 |

Each row uses all $2^M$ starts in the octave. At $R=24$ the schedule cannot cover eight sites with seven distinct trials. The final column allows more choices and is outside the theorem. Neither column estimates a limiting constant at these small sizes.
