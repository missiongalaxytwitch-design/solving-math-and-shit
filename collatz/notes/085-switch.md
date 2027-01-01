# Changing the rule once along a descent

1 January 2027 · Conditional counting argument and finite test · [Checks](../checks/switch.js) · [Log](../LOG.md)

Start at $x$ and follow the minus rule. At a chosen step, take the current positive integer and follow the plus rule from there. Vary the step, keeping $x$ fixed. Do all these plus paths have the same outcome?

We give an explicit conditional correlation formula. One consequence is a test whose **iterated limiting fraction is 1 if Collatz holds and 0 if it fails**, regardless of how small a positive density of failures might be. The proof uses recent manuscript arguments, including the signed comparison in [Note 083](083-prediction.md). We have not bounded the limiting fraction in the direction needed to solve the problem.

## 1. A finite test

The shortcuts $T_\pm$ halve an even input and send an odd one to $(3x\pm1)/2$. For $M\ge1$ set
$$
      Y=2^M,\qquad d=\log_2(4/3),\qquad N=\lfloor M/d\rfloor.
$$
Compute $N$ exactly as the largest integer with $4^N\le Y3^N$. For a positive integer $b$ and each $Y\le x<2Y$:

1. Compute the minus trajectory at times $j_i=2\lfloor(1-2^{-i})N\rfloor$, for $i=0,\ldots,b-1$.
2. From each of these values run a separate plus trajectory for at most $32M$ shortcuts. Count a visit to 1 at time zero as success.
3. Accept $x$ if **all** $b$ plus trajectories succeed within their budgets. The first one starts at $x$ itself.

Let $A_{M,b}$ be the fraction accepted. This takes fewer than $5M+32Mb$ shortcuts per start, with integers of $O(M)$ bits since a shortcut at most doubles its input.

**Conditional conclusion.**
$$
 \boxed{\quad
 \lim_{b\to\infty}\liminf_{M\to\infty} A_{M,b}
   =\lim_{b\to\infty}\limsup_{M\to\infty} A_{M,b}
   =
 \begin{cases}
 1&\text{if every positive integer reaches 1 under }T_+,\\
 0&\text{otherwise.}
 \end{cases}\quad}                                                    \tag{1}
$$
Take large octaves **first**, with the number of checks fixed. We do not assert this for $b$ growing at a specified rate with $M$. A finite rejection shows a missed deadline and a finite pass covers only the specified paths.

## 2. The pair law behind the test

Let $f$ be any fixed binary label of natural density $p$ with $f(z)=f(T_+z)$ for all sufficiently large $z$. Choose uniform integer $x$ in the octave. For $0\le s<1$ write
$$
          F_s=f(T_-^{2\lfloor sN\rfloor}x).
$$
Under the assumptions below $\mathbb E F_s\to p$ and for $0\le s<t<1$,
$$
 \begin{aligned}
 \lim\Pr(F_s=1,F_t=0)
    &=p(1-p)\frac2\pi\arcsin\sqrt{\frac{t-s}{1-s}},\\
 \lim\operatorname{Cov}(F_s,F_t)
    &=p(1-p)\frac2\pi\arcsin\sqrt{\frac{1-t}{1-s}}.                 \tag{2}
 \end{aligned}
$$
For instance, sampling at 0 and halfway through the reference time $2N$ retains half the limiting variance as covariance. This is a comparison of **two different choices of switch time on the same integer**.

**Assumptions.** We use the signed conditional comparison with grids in [Note 083 §§3–5](083-prediction.md), based on [paper 375 §§4–5](https://rstation.ai/problems/collatz/papers/375), and the local comparisons and two-point law of [paper 355 §C1357](https://rstation.ai/problems/collatz/papers/355). We give the modifications for switching at prescribed dates. The step budget uses the strict-arrival bound and representative tail in [Note 076 §§2–3](076-representatives.md). For the reach-one label we use the [natural density and positivity input](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L796-L805). These underlying arguments have not all been independently verified. None is needed for the computations in §7.

## 3. What a switch does on the grid

Use the common real parameter and floors of Note 083. Thus $V$ is uniform on $[1,2)$, $x=\lfloor YV\rfloor$, $U=2^{M-dN}V$, and
$$
 X_n^\pm(k)=\pm\lfloor2^{dn}U(4/3)^{\{\theta k\}}\rfloor,\qquad
 \theta=\log_2(3)/d,\quad r_k=\lfloor\theta k\rfloor .
$$
The signed states both follow $T_+$, so a negative state represents the negative of the minus trajectory. Index $k$ at level $n$ has initial date $D_n(k)=2(n-r_k)$. Each step decreases the date by one, and each odd departure increases the position by $1/2$ while each even departure decreases it by $1/2$. At equal date and position, states in the same sign family have the same coefficient in the unread bits. Their difference is then an integer determined by the prefix.

A switch at fraction $s$ is scheduled at the **absolute date**
$$
                       2l_s=2(N-\lfloor sN\rfloor).
$$
For an intermediate negative node $(n,k)$ above that date the remaining number of steps to the switch is $D_n(k)-2l_s$. In particular it depends on $k$. When the date is reached, create a positive copy by negating the current negative value. The new path has the same position and the opposite coefficient sign. Keep the negative path as well if another observation is scheduled.

Here are the details needed to transport the observations.

* Put every switch at a level cut. Between consecutive cuts of positive limiting separation use a fixed number of transitions as in Note 083, each short enough for its reserve of binary bits and with a fixed positive limiting fraction of steps. On fixed bounded scaled windows all indices are $O(\sqrt N)$. Choose the extra time used to verify a merger small enough to end before the **next** scheduled switch and well above the finite defects of $f$. Truncate Gaussian tails first. Only finitely many transitions occur at fixed $s,t$.
* The incoming position from $(n,k)$ at date $2m$ uses $2(n-m)-2r_k$ steps. The difference in step count from the grid comparison is $O(\sqrt N)$. Marginal fair parities on this local window bound the centered position error by $o_P(\sqrt N)$, by the second moment bound or a walk tail. This allows the same conditional Gaussian comparison against lower observations, since an unconditional vanishing error has vanishing conditional probability in mean.
* **Branch before rounding.** At a switch cut make the positive copy at the exact state. Compare that copy to positive grid nodes and the continuing negative state to negative nodes. Allow $O(\sqrt N)$ steps to align dates after entry of the relevant nodes and after the switch. The propagated rounding and affine errors remain polynomially bounded outside negligible sets by the gain and addition estimates of Note 083, applied on each side of the switch. Reflection preserves absolute errors and makes the coefficient agree with the positive family at position equality. The future bits are still fresh. Only use positive-family order and fusion for the new path **after** reflection.
* The two copies use the same incoming scaled position. Round them to their respective nodes at that position. For each sign the selected adjacent-node failure is charged with its conditional interval probability as in Note 083. Add the two errors. A fixed extra fraction of time suffices when the mesh is then sent to zero. A negative merger before a future switch preserves the exact future state at that date by the remaining-time rule above. A positive merger preserves the eventual label. For a switch at zero the two top inputs are already the desired pair.

These replacements preserve the desired outcomes with probability tending to one in the grid limits. In particular a merger of two negative paths strictly after an observation date would not justify reading that observation from the substituted path. The branching order prevents that error.

## 4. Deriving the pair law

Work in position units of $\sqrt N$. Up to $s$ only the negative path is needed. From $s$ to $t$ there is one active path of each sign. Iterate the conditional comparisons of §3 down to level $l_t$. At each transition they replace the incoming positions by Gaussian increments independent of the lower data, with variance equal to half the elapsed fraction of levels. For the two signs these increments are independent on the shared interval. This is used against the lower **product** of the two labels, not just each marginal. On finite windows the errors are uniform over bounded scaled positions by the compactness argument in Note 083. Rounding the Gaussian indices at the finitely many cuts costs $o(1)$ in the scaled positions. One can sum over the rounded indices first and then remove the fixed window truncations.

Consequently at $l_t$ the two positive nodes whose labels must be read have a common random shift from before $s$, then two independent displacements of variance $(t-s)/2$. Their limiting difference is $Z\sim\mathcal N(0,t-s)$. The two labels now belong to the **same** positive field. In particular the last step of the argument must account for possible coalescence.

At positive nodes separated by $z\sqrt N+o(\sqrt N)$ the limiting probability of the ordered colors $(1,0)$ from paper 355 §C1357 (2) is
$$
               p(1-p)\big[2\Phi(|z|/\sqrt{1-t})-1\big],
$$
where $\Phi$ is the standard normal distribution function and $l_t/N\to1-t$. For either node alone, natural density on its scaled interval gives the marginal $p$, uniformly in the index. The two-point limit applies uniformly on bounded scaled windows by taking subsequences of the scaled positions. Average it over $Z$. With $A,B$ independent standard normals the multiplier of $p(1-p)$ becomes
$$
      \Pr(\sqrt{1-t}\,|A|\le\sqrt{t-s}\,|B|)
          =\frac2\pi\arctan\sqrt{\frac{t-s}{1-t}}
          =\frac2\pi\arcsin\sqrt{\frac{t-s}{1-s}}.
$$
The first equality uses the uniform angle of a circular Gaussian. This proves (2) including the covariance by subtraction.

## 5. Repeated changes and visits to prescribed targets

Set $s_i=1-2^{-i}$, $i=0,1,\ldots$. For a block of $b$ consecutive observations starting at any fixed $a\ge0$, (2) gives
$$
 \lim_{M\to\infty}
  \mathbb E\left(\frac1b\sum_{i=a}^{a+b-1}F_{s_i}-p\right)^2
 \le \frac{p(1-p)}b
       \left(1+2\sum_{j\ge1}2^{-j/2}\right)
 =\frac{(3+2\sqrt2)p(1-p)}b.                                         \tag{3}
$$
Indeed the limiting correlation at distance $j$ is $(2/\pi)\arcsin(2^{-j/2})$ when the variance is nonzero, at most $2^{-j/2}$ by convexity of arcsine on $[0,1]$.

If $0<p<1$, the probability that the block is constant has upper limit at most the right side of (3) divided by $\min(p,1-p)^2$. Fix any number $k$ of disjoint consecutive blocks. A change within each of them forces at least $k$ changes of $f$ along the actual minus trajectory by step $2N$. First take $M$ large at fixed $k,b$ and then take $b$ large. Thus the number of changes along that trajectory tends to infinity in probability. For $f=G$, the actual reach-one label, any hypothetical failure would therefore force arbitrarily many of the changes in [Note 084 §1](084-adjacent.md) along almost all sufficiently long sampled paths, in the sense of every fixed $k$. The increases and decreases alternate.

For a different application fix any finite list of positive integers prime to three. For a target $z$ use $f_z$ indicating a plus visit to $z$. This is invariant except possibly at $z$ and has positive density under the [landing and predecessor estimates](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L386) and [positive lower density input](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/). The latter is an ordinary-step result. Apply it to $2z$, which is also prime to three. An ordinary visit to $2z$ is followed by halving to $z$, which is retained in the shortcut sequence even if the visit to $2z$ itself was skipped. The cited formalization was not rebuilt here. By (3) the limiting upper probability of missing $z$ on all $b$ trials is at most $(3+2\sqrt2)(1-p_z)/(bp_z)$ where $p_z$ is its density. Take the finite union and let $b$ grow. We conclude
$$
 \Pr\{\text{for every listed }z,\ \exists j\le 2N,\ k\ge0:
                      T_+^k T_-^j x=z\}\longrightarrow1 .               \tag{4}
$$
Each target may use its own switch time. This is a statement about paths with a choice of rule. It does not imply a visit with $j=0$.

## 6. Why a finite deadline suffices in (1)

Take $f=G$. For a fixed $s<1$, compare true success from the switch value with reaching 1 in $32M$ further shortcuts.

For a positive level node of magnitude $z$, the representative $\Lambda(z)$ in [Note 076](076-representatives.md) is reached in at most $\lceil16\log_2 z\rceil$ shortcuts. Uniformly through any cutoff, the fraction of starts with representative above $R$ is $O(R^{-1/42})$ by that note. With $R$ fixed there is some finite $c_R$ bounding the remaining time for every **successful** representative at most $R$. This asserts no bound for when $c_R$ becomes small relative to $M$.

Read the switched path on the positive grid at $l_s$ in §3. The grid magnitudes for fixed indices are floors of bounded positive multiples of $2^{dl_s}V$, so $z\ll Y$ and the interval covers a fixed fraction of its upper cutoff. The preceding tail bound costs $O(R^{-1/42})$ uniformly per index. It also applies under grid selection: at a fixed mesh, each node's bad-site indicator is lower-cell measurable except at floor errors. The scalar conditional comparison weights it by the Gaussian mass selecting that node. Sum these masses before refining the grid. For $s=0$ simply use the original octave bound.

On successful merger of the switched copy with its positive grid node, neither has yet reached 1, since all comparison values are large. Their remaining times agree from the meeting. The difference in elapsed steps to that meeting is the difference in entry dates, $2r_k$ for grid index $k$ at $l_s$, of size $O(\sqrt N)$ after truncation to a bounded scaled window. Hence, except for the tail and grid errors, true success takes at most
$$
              16M+O(1)+c_R+O(\sqrt N)
$$
steps from the switch. First let $M$ grow with $R$ fixed, remove grid errors in the same order as before and then let $R$ grow. The probability of missing a true success at $32M$ tends to zero for each fixed switch date fraction. The factor 32 is a convenient choice with spare room.

For fixed $b$ take a union bound. If Collatz holds, the fraction accepted tends to 1. If it fails then $0<p<1$ by the density inputs. By (3), since acceptance requires every true label to be 1,
$$
                  \limsup_M A_{M,b}\le
                       \frac{(3+2\sqrt2)p}{b(1-p)}.
$$
Letting $b$ grow proves (1). The bound has no uniform onset or useful numerical separation when $p$ is unknown and very near 1.

## 7. Small samples and the open issue

Run **node collatz/checks/switch.js**. The script follows all tested plus paths to 1 even beyond the budget, with a guard for excessive length or loss of integer precision. It also checks the two visit indicators at each edge. When the current value is itself a target, its time-zero visit must be included before reading the successor. Omitting that exception made the first version of the edge test fail.

Use $b=5$. In every sampled octave all five trials succeeded for every start.

| $M$ | Starts | Minus observation dates | Longest plus path at those dates | Budget |
| ---: | ---: | --- | ---: | ---: |
| 8 | 256 | 0, 18, 28, 32, 34 | 91 | 256 |
| 12 | 4,096 | 0, 28, 42, 48, 52 | 165 | 384 |
| 16 | 65,536 | 0, 38, 56, 66, 70 | 223 | 512 |

For a different check allow **every** switch time from zero through the last displayed date. The targets 5 and 85 cannot occur on the same plus path. From 5 the path goes to 8 then 1 by halving. From 85 it goes to 128 then 1 by halving.

| $M$ | Visit 5 without switching first | Can visit 5 | Can visit 85 | Can visit both on separate paths | No change of visit-5 label |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 240 | 255 | 24 | 24 | 150 |
| 12 | 3,850 | 4,095 | 652 | 652 | 2,025 |
| 16 | 61,363 | 65,535 | 14,389 | 14,389 | 27,481 |

The large unchanged counts illustrate the finite-size issue in (3). The test would settle the conjecture under the stated assumptions if its acceptance fraction had a positive lower bound along unbounded octaves for arbitrarily many trials, with a bound independent of the number of trials. The uniform lower bound is missing.
