# Adjacent outcomes inside a specified minus basin

1 January 2027 · Exact identities and a conditional counting law · [Checks](../checks/adjacent.js) · [Log](../LOG.md)

For the two shortcuts $T_\pm$ of [Note 081](081-signs.md), an odd input $v=2t+1$ has consecutive outputs
$$
                   T_-v=3t+1=m,\qquad T_+v=m+1.
$$
This one-unit difference makes it possible to look for a particular type of boundary inside a known cycle basin. We give an elementary reduction and a conditional estimate for how many boundaries a counterexample would force.

## 1. An exact equivalence on one basin

Write $G(x)$ for the indicator that $T_+$ from $x$ reaches 1. Let $B$ be the set of positive starts reaching 5 under $T_-$, including the cycle $5\to7\to10\to5$.

**Every member of $B$ reaches 1 under $T_+$ if and only if there is no**
$$
          \boxed{\quad m\equiv1\bmod 3,\quad m\in B,\quad
                         G(m)=1,\quad G(m+1)=0.\quad}                \tag{1}
$$

Indeed, such an $m$ gives a failing $v=(2m+1)/3$ in $B$. Conversely follow any failing $v_0\in B$ on the minus path up to 5. The plus indicator starts at zero and ends at one, since $T_+5=8$. Its first increase must be across an odd departure, as the two rules agree on even inputs. The consecutive outputs of that departure give (1).

There is a finite version. Choose positive integers $H\ge5$ and $K\ge\max(8,H+1)$. Use any finite list of sources whose minus paths reach 5 inside $[1,H]$. Stop at the first 5. Let $W(m)$ count uses, across those paths, of the odd departure with minus output $m$. Let $G_K$ indicate reaching 1 under the plus rule without exceeding $K$. Then
$$
      \sum_{m\equiv1\bmod3} W(m)\big(G_K(m)-G_K(m+1)\big)
              =\#\{\text{listed sources rejected by }G_K\}.            \tag{2}
$$
At every odd departure $v$ the plus successor $m+1$ is within the cap, so $G_K(v)=G_K(m+1)$. At even departures there is no change, including at a visit to 1 since its minus self-loop contributes zero. Sum the changes up to 5. The weights count how many sources use each edge. In general an unweighted difference will not give the right side.

## 2. A conditional strengthening

In the remaining sections take $t$ uniform on integers in $[Y,2Y)$ and $m=3t+1$. For any fixed binary plus label $f$ with natural density $p$ and $f(z)=f(T_+z)$ for all sufficiently large $z$, put
$$
        E=\{f(m)=1,\ f(m+1)=0\},\qquad L=\log_2Y.
$$
Take $J$ to be the first minus entrance record from $m$ in [Note 083](083-prediction.md) with $\log_2 R_Y=o(L)$ and optional suffix length $o(L)$. It may include the exact entrance time and odd count. Use one special symbol for no entrance.

**Conditional claim.** Uniformly over all $[0,1]$-valued tests $g_Y$ of this record,
$$
   \sqrt L\,\mathbb E[1_E g_Y(J)]
       = C\,p(1-p)\,\mathbb E[g_Y(J)]+o(1),\qquad
   C=\sqrt{2(2-\log_2 3)/\pi}\ H(0,1)>0 .                           \tag{3}
$$
The reverse orientation has the same formula. Here $H(0,1)$ is the limiting expected absolute odd-count difference on uniform binary inputs for the consecutive starts in [paper 355 §C1358](https://rstation.ai/problems/collatz/papers/355). It is at least 1 since the first parities differ and the signed count gap is a martingale. When $0<p<1$, division by (3) with the constant test shows that even **conditional on the rare disagreement**, the record's distribution approaches its ordinary distribution in total variation. An $o(1)$ error before multiplying by $\sqrt L$ would not prove this.

Take $g_Y$ to indicate $B$, using $R_Y=5$, and $f=G$. If the minus basin has natural density $b$, then $\Pr(m\in B)\to b$. In fact $1_B(3t+1)=1_B(2t+1)$, and $1_B(2t)=1_B(t)$. Subtract the evens from the entire doubled octave. For $b>0$ we use [Sultanow, Theorem 1 and Corollary 5](https://www.preprints.org/manuscript/202610.2552/v4) on positive logarithmic density together with [Petojević and Tamura, Corollary 12.34](https://arxiv.org/pdf/2611.39424#page=59) for natural density. For the plus density and positivity of both outcomes if any failure exists we use the [Plasma density statements](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L796-L805).

Consequently, under these inputs and (3), **any plus counterexample forces**
$$
 \#\{Y\le t<2Y:3t+1\text{ satisfies (1)}\}
              \sim C b p(1-p)\,\frac{Y}{\sqrt{\log_2Y}}.              \tag{4}
$$
The absence of (1) would suffice for full Collatz convergence under the weaker conditional product law of Note 083 (3) alone, together with the density inputs. Formula (4) also permits an upper bound of smaller order along an unbounded sequence. Neither such an upper bound nor the absence of (1) is proved here.

## 3. Inputs for the rare-event argument

We adapt the weighted comparison in [paper 355, §C1358](https://rstation.ai/problems/collatz/papers/355). We assume its prefix estimates, translated-interval input in §C1355, common-date order and fusion estimates in §C1356, and spatial averaging and grid arguments in §C1357. We also assume the signed conditional flow and grid comparison in [Note 083 §§3–5](083-prediction.md), which uses [paper 375 §§4–5](https://rstation.ai/problems/collatz/papers/375). These recent manuscript proofs and dependencies have not been independently established here.

The rare event concerns a pair of plus paths that have not merged. The extra minus path uses the same bits. The weighted step uses only marginal laws of the incoming positions and the order of the plus pair. We use independence of the signs only on unweighted lower grids.

## 4. Two facts about the lower grid

Use the notation and adjusted entrance labels of Note 083. At large level $l$, for indices $k_i=O(\sqrt l)$ let a plus node carry its $f$ color and a minus node carry the adjusted record. Decode all record tests with the same top constants. Write $A$ for an oriented change of color between two plus nodes whose separation divided by $\sqrt l$ tends to $x\ge0$. Let $B_0^-$ be the test at minus index zero, and put $a(x)=p(1-p)(2\Phi(x)-1)$ with $\Phi$ the standard normal distribution function. We use
$$
 \begin{aligned}
 \mathbb E[1_A B_0^-]&=a(x)\,\mathbb E B_0^-+o(1),\\
 \limsup\Pr(\text{plus change and minus record change})
                     &\le (2\Phi(x)-1)(2\Phi(y)-1)\ll xy,               \tag{5}
 \end{aligned}
$$
where the second comparison uses a pair of minus nodes at scaled separation tending to $y$. It allows either orientation. These are absolute limits for fixed scaled positions.

For the second assertion, run the two pairs to level $\lfloor\epsilon l\rfloor$ in a fixed finite number of transitions, $0<\epsilon<1$. Any same-family contact strictly before the lower cut gives actual merger with probability tending to one on that event, by the common-date comparison. The record with its time and count corrections agrees at merger. No early entrance is possible at the scales used, since the threshold and suffix length are subpower and sublogarithmic respectively and the levels are fixed positive fractions of the starting level. The limiting flows are independent across signs. The probability for the plus pair to avoid contact is $2\Phi(x/\sqrt{1-\epsilon})-1$ by reflection of a Brownian difference of variance rate 1. Apply this to both pairs, then let $\epsilon$ decrease to zero.

For the first assertion use the grid replacements in Note 083 for two plus nodes and one minus node. Coalesced plus positions give no contribution. In units $\sqrt l$ the two surviving plus coordinates starting at $a_1<a_2$ have transition density at elapsed time $u=1-\epsilon$
$$
  1_{z_1<z_2}\big[
     \phi_u(z_1-a_1)\phi_u(z_2-a_2)
      -\phi_u(z_1-a_2)\phi_u(z_2-a_1)\big],
$$
where $\phi_u$ is the centered normal density of variance $u/2$. This is the reflection formula, with total mass $2\Phi(x/\sqrt u)-1$. Ties have zero surviving mass, and exchanging the starting order exchanges the colors to be read. The minus displacement is independent Gaussian. The transition comparison follows by iterating the finite grids using the within-sign coalescing kernels. Rounding intermediate indices has vanishing error since the killed kernels are continuous in integral norm in their starting positions on compact sets, also at zero gap by the mass formula. Truncate tails first and keep the final integer rounding in the labels.

Given the common real parameter, the resulting lower expression is a product of a plus average and a bounded minus average. The marginal comparison gives the same minus average in expectation as $\mathbb E B_0^-+o(1)$. In the successive limits $l\to\infty$, $\epsilon\downarrow0$, the plus average tends in mean absolute error to $a(x)$. Indeed replace the density at $1-\epsilon$ by the density at 1 in integral norm, then approximate the latter by finitely many bounded rectangles with constant weights. Each rectangle gives a product of plus color averages over index intervals of lengths comparable to $\sqrt l$. Relative to $\sqrt{\epsilon l}$ these lengths tend to infinity in the successive limits. Apply [paper 355 §C1357 (1)](https://rstation.ai/problems/collatz/papers/355) separately to each color average. Their boundedness permits multiplication by the arbitrary minus factor. This proves (5) without a spatial averaging input for the minus labels.

## 5. The rare weight and the extra path

Let $d=2-\log_2 3$, $N=\lfloor L/d\rfloor$. Fix $0<s<1/100$, put $Q=\lfloor sN\rfloor$, $r=\lfloor sN/10^6\rfloor$, $l=N-Q$. Use a uniform real $T_0\in[Y,2Y)$, $t=\lfloor T_0\rfloor$, and $U=3\cdot 2^{-dN}T_0$ in the lower grid. We take integer $Y$ for convenience. The three signed starts for $T_+$ are $m,m+1,-m$. Each differs from the corresponding signed $3T_0$ by a bounded amount.

Write $\tau_+$ for the first simultaneous equality of both state and count for the plus pair. Set
$$
  d\Lambda_N=\sqrt N\,1_{\{\tau_+>2r\}}\,d\Pr,\quad
  V_i=(q_{2r}(i)-r)/\sqrt N,\quad Z_i=(q_{2Q}(i)-Q)/\sqrt N,
$$
where $q_j(i)$ counts odd departures on arm $i$. All three arms are still above every fixed cutoff in magnitude during this prefix. Hence $E$ requires the indicated survival. The estimates of §C1358 give
$$
  \|\Lambda_N\|\ll s^{-1/2},\qquad
  \int|V_1-V_2|\,d\Lambda_N\longrightarrow H(0,1).
$$

For the additional path we will need a smaller tail than the second moment alone gives. For each arm, as $N\to\infty$ at fixed $s$,
$$
         \limsup\int (|V_i|^4+|Z_i|^4)\,d\Lambda_N\ll s^{3/2}.           \tag{6}
$$
Split the centered count up to $2r$ into the first step and dyadic intervals starting at $u$ of length at most $u$. Each interval's fourth moment restricted to survival through $2r$ is at most $O(u^2)\Pr(\tau_+>u)\ll u^{3/2}$, since survival to $u$ is known before that block and each marginal has fresh fair bits. Sum the fourth roots by Minkowski, then take the fourth power, obtaining $O(r^{3/2})$. The remaining increment through $2Q$ costs $O(Q^2/\sqrt r)$ by conditioning at $2r$. Multiply by $\sqrt N/N^2$. The binary replacement on $2Q$ bits has exponentially small error even with the weights and polynomial moment factors.

The weighted comparison of §C1358 now gives the following facts in subsequential limits.

* The prefix positions $V_i$ and plus ordering factor from any fixed list of lower observations measurable in $\mathcal D_l$, with the latter having their ordinary unweighted law.
* Conditional on these data, each $Z_i$ separately is normal with mean $V_i$ and variance $(s-s/10^6)/2$. The two plus positions retain their prefix order.

For the minus coordinate the same scalar comparison applies. After fixing $2r$ bits its interval has the same log width computation and the same type of odd progression stride $3^{1+q_{2r}}$ as the original plus arm. Translate negative intervals by a large multiple of the binary word period if needed. The translated ternary residue can change since the scalar input is uniform in that residue. The plus order statement is unchanged. This proves only marginal normality under the conditioning, which will suffice.

## 6. Freezing the minus record on the grid

Use the scaled positions in units of $\sqrt N$. Place a grid of mesh $\delta$ on $[-w,w]$ including 0 and both endpoints. The order of limits is large $N$ at fixed $s,w,\delta$, then mesh tending to zero, then $s$ tending to zero with $w=s^{1/3}$. Round an incoming position to the left node of its interval and clip at the ends.

By (6), discarding any incoming position outside the window costs $O(s^{3/2}/w^4)$ under the weight. Within the window the grid replacement of §C1358 works for all three paths with error tending to zero at fixed $s,w$ as the mesh is refined. Each marginal in §5 has a bounded density at fixed $s$. For a selected interval, charge failure of its adjacent same-sign nodes to fuse by weighting the unweighted failure probability with the conditional interval mass. The fusion test is a lower observation. The bound for adjacent nodes is $O(\delta/\sqrt{1-s})$ in the limit. As in §C1358, compare incoming paths on the common dates, dropping arbitrarily thin strips around grid boundaries first. The sign on the third arm just negates the starting floor and its real multiplier. Within that family the order argument is unchanged. Equality of the adjusted labels including a short common suffix follows from Note 083 §5. Entry times of the grid paths are after the initial $2r$ bits, so the survival weight is already known when testing the additional fusion allowance.

Now replace the selected minus test by the center test $B_0^-$. This can affect the product only if there is both a plus change somewhere on the grid and a minus record change somewhere on it. For each pair of edges the unweighted limiting cost is $O(\delta^2)$ by (5), since scaling to $\sqrt l$ multiplies each gap by $1/\sqrt{1-s}$. Sum over $O((w/\delta)^2)$ choices. The lower observations factor from the prefix, so the weighted cost is
$$
                               O(w^2/\sqrt s).                         \tag{7}
$$
This is why the fourth moment in (6) matters. A second-moment tail $O(\sqrt s/w^2)$ would not vanish together with (7).

For completeness, the unweighted mean of the center test differs from the original minus mean by $O(\sqrt s)+o_s(1)$, with the last term tending to zero as $N$ grows at fixed $s$. Use the same grid without the weight for the minus marginal alone. For a node at scaled position $z$, the failure of its path to fuse with the center costs $O(|z|)$ by the small-gap comparison, capped at one. The unweighted incoming coordinate has normal limit of variance $s/2$ independent of the lower observations by the scalar cell estimate of §C1356, here with the fixed initial stride 3. Summing the node errors against its interval probabilities and removing the window truncation gives the bound. The use of a fixed initial stride follows also by the §C1355 calculation in §C1358 with no prescribed prefix. This substitution will be made only **after** the weighted coefficient is bounded.

## 7. Counting the oriented changes

Let $C_0$ be the number of changes across all plus grid edges. For two selected nodes, the number of directed changes between them overcounts the corresponding directed disagreement by at most $C_0$ minus the indicator that the two outermost labels differ. This follows by alternation of the two colors. By the unweighted two-point law in §C1357 the limiting expected excess bound is
$$
    2\left[\frac{2w}{\delta}a\left(\frac{\delta}{\sqrt{1-s}}\right)
                 -a\left(\frac{2w}{\sqrt{1-s}}\right)\right]\ll w^3,
$$
by the Taylor expansion at zero for $w\le1$. With the prefix weight this costs $O(w^3/\sqrt s)$, still valid after multiplication by a test in $[0,1]$.

For an edge threshold the chance that the two incoming plus positions straddle it is the difference of their marginal distribution functions given in §5, since their order is known. This difference depends on the prefix but not the lower observations. The orientation to count is specified by that order. By the first part of (5) the mean of the required edge indicator times the center test is
$$
        a(\delta/\sqrt{1-s})\,\mathbb E B_0^-+o(1)
$$
in either orientation. The mesh is fixed when taking this limit. If needed take a subsequence on which the center mean converges.

Summing the crossing probabilities and sending $\delta$ to zero gives, in the notation of the limiting finite measure $\Lambda$,
$$
 \frac{\sqrt{2/\pi}\,p(1-p)}{\sqrt{1-s}}\,(\lim\mathbb E B_0^-)
       \int\big(\operatorname{clip}_w Z_{\rm hi}
                    -\operatorname{clip}_w Z_{\rm lo}\big)\,d\Lambda .
$$
Here the two $Z$'s are the ordered plus positions. Removing clipping costs $O(s^{3/2}/w^3)$ by (6). The integral without clips equals $H(0,1)$ by conditional marginal means, order and uniform integrability. We can now replace the center mean by the ordinary minus mean at cost $O(\sqrt s)$.

With $w=s^{1/3}$, the tail and simultaneous-change errors are both $O(s^{1/6})$, and the remaining errors vanish as well. Converting $\sqrt N$ to $\sqrt L$ gives (3). The subsequence argument works for an arbitrary sequence of bounded tests on the allowed records, giving the stated uniformity. No uniformity in the choice of the plus label $f$ is asserted.

## 8. Finite checks

Run **node collatz/checks/adjacent.js**. First take $f$ to mean visiting 5 under the plus rule. For each $m=3t+1$ the code follows both plus paths to 1 and the minus path to a verified cycle. It aborts on a guard failure. The last two columns give total variation distances between the distribution among forward disagreements and the distribution on the entire octave, using the minus cycle or the timed entrance at 17. Distances are rounded.

| $Y$ | Forward | Reverse | In $B$ | Forward in $B$ | Cycle TV | Timed TV |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 256 | 10 | 11 | 82 | 5 | 0.179688 | 0.875000 |
| 4,096 | 131 | 126 | 1,320 | 51 | 0.073091 | 0.608674 |
| 16,384 | 583 | 514 | 5,219 | 248 | 0.106843 | 0.368609 |
| 65,536 | 2,128 | 2,157 | 21,119 | 825 | 0.065438 | 0.268738 |

With the **capped reach-one** test at $K=12Y$ in the last row, there were 4,360 apparent instances of (1). Every one was temporary. The label changes with $Y$, outside the fixed-label statement.

For (2), take sources in $[Y,2Y)$ reaching 5 under the minus rule inside $H=6Y$, with $K=H+1$. The code checks telescoping on every selected path and aggregates separately by the minus output $m$ of each odd departure.

| $Y$ | Selected | Rejected | Distinct increases | Distinct decreases | Weighted increases | Weighted decreases |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 256 | 72 | 39 | 21 | 12 | 89 | 50 |
| 4,096 | 1,089 | 221 | 219 | 154 | 926 | 705 |
| 16,384 | 4,331 | 945 | 897 | 643 | 5,106 | 4,161 |
| 65,536 | 16,886 | 3,523 | 3,431 | 2,440 | 17,838 | 14,315 |

**Open step.** Can the specific adjacent implication in (1) be established on this minus basin using its predecessor structure? A bound that only uses the agreement of most nearby plus paths is compatible with (4).
