# How many first visits fit a time window?

1 January 2027 · Conditional theorem · [Finite checks](../checks/clock-windows.js) · [Log](../LOG.md)

Imagine testing one block of starting numbers at a time. Require at least a specified fraction to reach 1 before a deadline. Even when the required fraction tends to zero, under the inputs below the proportion of blocks that pass can stay strictly below one. There is a precise prediction for every deadline on the natural fluctuation scale. For one choice of deadline, a lower bound of **one half** on the limiting proportion would suffice to prove Collatz.

[Plasma L15498(b)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index.md) already gives the logarithmic law for a single fixed mark in a **sliding interval of consecutive integers**, including eventual passage through 1 when the density is strictly between zero and one. We derive a joint version for aligned blocks in growing arithmetic progressions, keeping the first visit time and odd count. It extends the fixed-exponent part of [Note 090](090-block-fractions.md). We make no priority claim.

## 1. Experiment

Write $T(2x)=x$, $T(2x+1)=3x+2$, and let $J_t$ count odd departures in the first $t$ steps. Fix a finite target set $F$ of positive integers. Write $\tau$ for the first visit to $F$ including time zero, allowing $\infty$, and $p$ for its natural visiting density. Take
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 d_B=\frac{\sqrt B}{2\sqrt\gamma},\qquad \sigma_B=\theta d_B/\gamma.
$$

Let $m\to\infty$, $\sqrt m=o(h)$ and $h=o(m)$, with $h$ integral. Divide the parameter interval $[X,2X)$, $X=2^m$, into complete blocks of $D=2^h$ consecutive integers aligned at multiples of $D$. Ignore the at most two partial blocks. We allow real $m$. Use the starts
$$
 x_t=qt+c,\qquad q\ge1,\qquad 0\le c<q,\qquad \log_2 q=o(h)
$$
for integral $q,c$. Choose a complete block uniformly. The stride and offset are common to the blocks and can vary with $m$.

The first $e=\nu_2(q)$ parities are fixed. Set $a=J_e(c)$, allowing $T(0)=0$. Then
$$
 T^e x_t=Qt+b,\qquad Q=3^a q/2^e\ \text{odd},\qquad b=T^e c,\qquad
 0\le b\le2Q,\qquad M=m+\log_2 Q .
$$
This follows from the affine formula as in [Note 090 §3](090-block-fractions.md). In particular $\log_2 Q=o(h)$. No start can hit $F$ this early since each step at worst halves it. On a hit measure the two clocks
$$
 \left(\frac{\tau-e-M/\gamma}{\sigma_M},
       \frac{\gamma(J_\tau-a)-M/2}{d_M}\right).                         \tag{1}
$$
The centering accounts for the shared first steps. Replacing $M$ by $m$ can change the test substantially for growing strides.

Fix finitely many tests, each with $A_i>0$ and a Borel set $E_i\subseteq\mathbb R^2$ whose boundary meets the diagonal in a set of one-dimensional measure zero. Let $S_i$ be the fraction of the block hitting $F$ with (1) in $E_i$. Misses never count. Let $r=m/h$.

**Conditional conclusion.** Start standard Brownian motions at a countable dense set of points of the union of
$$
 I_i=[-\sqrt{2A_i},\sqrt{2A_i}].
$$
Include the endpoints, zero and dense grids in each interval. Motions run independently until meeting, then move together. At time one, independently mark each distinct endpoint with probability $p$, independently of the paths. Use the **same** paths and marks for all tests. Write $U(z)$ for the endpoint from $z$. Then
$$
 \boxed{\displaystyle
 \lim\Pr_{\rm blocks}(\forall i,\ S_i\ge e^{-A_i r})
 =\Pr\big(\forall i,\ \exists z\in I_i:
        U(z)\ \text{marked},\ (U(z),U(z))\in E_i\big).}                 \tag{2}
$$
Here $z$ ranges over the chosen countable set. This also determines every pattern of passes and misses by inclusion-exclusion. The result holds along any allowed sequence of progressions.

## 2. What this says about Collatz

Take $F=\{1\}$, one $A>0$ and $E=(-\infty,u]\times\mathbb R$. This tests the deadline $e+M/\gamma+u\sigma_M$. Write $R=\sqrt{2A}$, $N_u$ for the number of distinct endpoints from $[-R,R]$ at or below $u$, and $\Phi$ for the standard normal distribution function. The limit is
$$
       B_p(u,R)=1-\mathbb E(1-p)^{N_u},\qquad 0^0=1.
$$
By order preservation, the leftmost endpoint is the motion from $-R$. Thus
$$
       p\Phi(u+R)\le B_p(u,R)\le\Phi(u+R).                              \tag{3}
$$
If $p=1$ there is equality on the right. For $p<1$, it is strict for every finite $u$, since the endpoint count is finite almost surely and there is positive probability of at least one endpoint below $u$. By the positive-density input in [Note 090 §2](090-block-fractions.md), **any** Collatz failure implies $p<1$. In particular for consecutive integers choose $A=1/2$ and $u=-1$. Then
$$
 \text{Collatz}\quad\Longleftrightarrow\quad
 \limsup\Pr_{\rm blocks}\left\{
 \frac{\#\{\tau\le m/\gamma-\sigma_m\}}{2^h}
                   \ge e^{-m/(2h)}\right\}\ \ge\ \tfrac12.             \tag{4}
$$
The clock is for the shortcut map. A lower bound strictly below one half, however close, does not reach this criterion.

With $E=\mathbb R^2$ the limiting fraction of poor blocks is
$$
        \mathbb E(1-p)^{N_\infty}
         =(1-p)P_{2\sqrt{2A}}(1-p),
$$
using the notation of [L16147 (3)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16147_critical_window_marks/_index.md). This same limit holds for the $32m$ deadline of Note 090 by squeezing between eventual hits and every fixed $u$, then letting $u\to\infty$. For $0<p<1$ the [additional tail inputs in L16153](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_index.md) give the asymptotic $(1-p)c(p)\exp(-2a(p)\sqrt{2A})$ in its notation as $A\to\infty$ **after** the arithmetic limit. No uniform error for growing $A$ is asserted.

## 3. Inputs and finite grids

The arithmetic conclusions are conditional on the linked Plasma manuscript and wiki claims, including their stated hypotheses such as the finite-place rational Subspace Theorem. We have not independently verified their full proof chains. Related results include [L16151](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_index.md) on sizes and dates of classes, on the scale $h$, and [L16152](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_index.md) on the multiplicity of the earliest visit. Here date fluctuations are of order $\sqrt m$ and logarithmic costs of order $m/h$.

* [L16146](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_index.md) gives joint first-hit clocks and marks of finitely many starts $3^j v+I$ where $v$ is uniform on integers in $[2^B,2^{B+1})$, $j\ge0$, $j/d_B$ has a finite limit and $\log(2+|I|)=o(B)$. The limit uses standard coalescing Brownian motions started at the limiting $j/d_B$, and one independent label per distinct endpoint. The label determines whether $F$ is hit, with probability $p$. The two clocks for such a hit are $(\tau-B/\gamma)/\sigma_B$ and $(\gamma(J_\tau+j)-B/2)/d_B$. Both converge jointly to the endpoint. The height $B$ can be real.
* We use the [simultaneous comparison](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/short_intervals.tex#L604-L652) with its [scales and counted blocks](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/short_intervals.tex#L90-L121), and the [finite grid lemma](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/short_intervals.tex#L675-L689). The comparison applies even to changing sets of states. We adapt the [upper estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/short_intervals.tex#L860-L914) directly to the progression.
* [T4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L71-L100) and its [small-modulus corollary](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L268-L280) supply many starts per target when the stride is too large for the counted blocks.

For a list as in L16146 restore an elapsed time $n$ and initial count $j+g$ after stripping the common $e$ steps. The initial count can be a signed adjustment. Take
$$
       B=M-\gamma n-\theta H,\qquad g=n/2-H,\qquad
       j=H+k,\quad H=O(\sqrt m),\quad n=o(m)
$$
with even $n$ and integral $H$. The restored clocks at scale $M$ equal the clocks at scale $B$ times $\sqrt{B/M}$, each shifted by $-H/d_M$. Indeed
$$
 n+B/\gamma-M/\gamma=-\theta H/\gamma,\qquad
               \gamma g+(B-M)/2=-H.
$$
By translation invariance of the motions, the limiting starting positions are now the limits of $k/d_M$ (taking $H/d_M$ convergent). A boundary as in §1 has probability zero for each Gaussian endpoint.

Below $v$ is a quotient or integer part. Given the remainder its interval differs at either end by a bounded number of integers from the octave of log height $B$. This costs $O(2^{-B})$ in total variation. The intercepts can depend on that remainder. Convergence is uniform for each fixed grid by applying L16146 along arbitrary deterministic sequences of remainders.

In an ordered finite grid the number of endpoints is one plus the number of adjacent pairs still separated. By reflection a pair at distance $l$ is still separated with probability $\operatorname{erf}(l/2)\le l/\sqrt\pi$. Restriction to a sublist preserves the law, since retained motions evolve independently up to contact and share all increments after contact. Refining nested grids in an interval of length $L$ therefore gives a finite endpoint count almost surely with mean $1+L/\sqrt\pi$. Adding any fixed point changes nothing almost surely by comparison with successively closer grid points. The same holds for countably many points. Enlarging an interval by total length $\epsilon$ adds a new endpoint with probability at most $\epsilon/\sqrt\pi$. This gives continuity in the positive thresholds in (2), also for finitely many tests by a union bound.

## 4. Upper estimate on the passing probability

We must avoid multiplying the discarded proportion by $Q$. That factor could exceed the inverse of the fraction we measure.

Pick a uniform real $V$ in $[X,2X)$ and use the block of $\lfloor V\rfloor$. Ignoring partial end blocks costs $O(D/X)$ in probability. Put $x=QV$. Each transformed start $y$ of the selected block has $|y-x|\le Q(D+2)$. Fix $K_i>\sqrt{A_i/(2\gamma)}$, choose $K_i'<K_i$ positive and a common $\epsilon>0$ with
$$
              2\gamma(K_i')^2/(1+\epsilon)>A_i .
$$
Take even $n=(1+\epsilon)h/\gamma+O(1)$, $s=\lfloor m/2\rfloor$ and $r+\ln m=o(v_*)$, $v_*=o(\sqrt m)$. For test $i$ discard sites with
$$
 |J_n(y)-n/2|>K_i'\sqrt m
 \quad\text{or}\quad U_n(y)>2^{v_*},\qquad
 U_n(y)=T^n y-3^{J_n(y)}2^{-n}y.
$$
The expected discarded fraction over complete blocks is at most
$$
  2e^{-2(K_i')^2m/n}+n2^{-v_*}/4+O(2^n/X)=o(e^{-A_i r}).
$$
The union of the complete blocks is an interval of parameters. Since $Q$ is odd, the low $n$ bits are uniform up to the indicated total variation error. On uniform bits the parities are fair by the parity bijection. Apply the binomial tail bound and use $\mathbb E U_n=n/4$, since each step adds $1/4$ to the conditional mean offset. By Markov, with probability tending to one every passing test has a retained witness.

For test $i$ put $H_i=\lfloor K_i\sqrt m\rfloor$ and write
$$
        3^{n/2-H_i}2^{-n}x=v_i+\zeta_i,\qquad 0\le\zeta_i<1
$$
with integral $v_i$. For a retained site let $j=J_n(y)-n/2+H_i$. Then $0\le j\le 2H_i$ and
$$
 T^n y=3^j(v_i+\zeta_i)+U_n(y)
          +O(2^{h+\log_2 Q-\gamma n+\theta K_i'\sqrt m}).
$$
The last error is $o(1)$. Thus the site lies in the family
$$
   3^j v_i+\lfloor3^j\zeta_i\rfloor+w,\qquad |w|\le2^{v_*}+2,
$$
with count $j+n/2-H_i$. Conditional on $\zeta_i$, the low $s-n$ bits of $v_i$ are fair up to exponentially small error by the interval length $2^{M-\gamma n-\theta H_i}$. The grid lemma applies to this **entire** family. Equality of site and adjusted count after $s-n$ steps is determined by those bits, since matching counts give identical slopes in the remaining quotient.

Take the grid of exponents
$$
       k=-H_i+\lfloor 2H_i l/L\rfloor,\qquad 0\le l\le L .
$$
Except with probability tending to zero in the order $m\to\infty$ then $L\to\infty$, every retained witness has the same state at $s$ as some grid path from
$$
        \lfloor 3^{n/2+k}2^{-n}x\rfloor
          \quad\text{at date }n\text{ with count } n/2+k .
$$
The comparison state includes the odd count. Neither path can have visited $F$ before the comparison, since the initial sizes on both sides exceed $2^{m-o(m)}$ and $s\le m/2$. Thus the grid witness has exactly the required first-hit clocks.

For the joint law put $H=\max_i H_i$ and use the **one** common source $v+\zeta=3^{n/2-H}2^{-n}x$. Every grid start is $3^{H+k}v+\lfloor3^{H+k}\zeta\rfloor$. Apply §3 with $B=M-\gamma n-\theta H$ and $g=n/2-H$. The intercepts have logarithmic size $O(\sqrt m)$. This gives the upper bound in (2) with radii $2\sqrt\gamma K_i$, first on fixed grids up to the grid lemma error and then on dense grids by taking $L$ through powers of two. Let $K_i$ decrease to $\sqrt{A_i/(2\gamma)}$.

## 5. Lower estimate for $\log_2 Q=o(\sqrt m)$

This argument gives a lower bound even for open $E_i$ with no boundary condition. Select a uniform parameter $t$ in the complete blocks and add independent uniform integer jitter $0\le l<Q$ to get $x=Qt+b+l$. This makes $x$ uniform on consecutive integers. Its law is within $O(D/X)$ in total variation of the integer octave $[2^M,2^{M+1})$. Take
$$
 w=\lfloor\sqrt r\rfloor,\qquad L=h+\lfloor\log_2 Q\rfloor-w,\qquad
 u=1+\lceil\log_2 Q\rceil .
$$
With probability $1-O(2^{-w}+1/D)$ all progression points in $[x,x+2^L)$ lie in the chosen block. Indeed the number of remaining parameters needed is at most $2^L/Q+2$. Each consecutive subblock of $2^u$ sites contains at least $2^u/(2Q)$ progression points.

Set $s=\lfloor m/2\rfloor$. Say a state $(y,j)$ at date $s$ passes test $i$ if the remaining hit time $t'=\tau(y)$ is finite and
$$
 \left(\frac{s+t'-M/\gamma}{\sigma_M},
       \frac{\gamma(j+J_{t'}(y))-M/2}{d_M}\right)\in E_i .
$$
All paths in use avoid $F$ through $s$ by size. Our state test accepts signed count adjustments.

Choose $0<K_i<\sqrt{A_i/(2\gamma)}$ and the grids in §4 with these smaller constants. Suppose the path from $\lfloor3^k x\rfloor$ with initial count $k$ passes at $s$ for some grid point of test $i$. By simultaneous comparison, the largest fraction $G_i$ of the $2^{L-u}$ subblocks counted in a **single** passing state satisfies, outside an event of probability $o(1)$,
$$
       -\frac L{b_x}\ln G_i\le 2\gamma K_i^2+\eta
$$
for any fixed $\eta>0$, where $b_x=\lfloor\log_2 x\rfloor$. Here a subblock counts if all its sites already agree in state at $\lfloor(L-1)/2\rfloor$. To see the bound, the minimum absolute representing exponent is at most $K_i\sqrt m$. Use a cap larger than the right hand side, $b_x\sim m$, $\alpha_0=1/4$, $L\sim h$ and $u=o(\sqrt m)$ in the comparison theorem. The integer octave of real log height $M$ meets at most two integer-height octaves. On each, the absolute number of exceptional anchors is $o(2^M)$, so no estimate on a short intersection is needed.

On the fit event this gives
$$
 S_i\ge\frac{2^L}{2QD}G_i\ge 2^{-w-2}G_i\ge e^{-A_i r}
$$
eventually, by taking $\eta$ small, since $w=o(r)$ and $b_x/L\sim r$. The same construction works for every test simultaneously.

For the grid law use $H=\max_i H_i$, $x=3^H v+l'$ with integer $0\le l'<3^H$. Then
$$
        \lfloor3^k x\rfloor=3^{H+k}v+\lfloor3^k l'\rfloor .
$$
Use §3 with $n=0$, $B=M-\theta H$ and $g=-H$. The logarithms of the intercept sizes are $O(\sqrt m)$. This gives the desired joint lower bound on each fixed grid, using the lower limit for open sets, or continuity for the sets in §1. Refine the grids and increase the radii as in §3.

## 6. Lower estimate for all $\log_2 Q=o(h)$

Take integral $w$ with $\sqrt m+\log_2 Q=o(w)$ and $w=o(h)$. Use all pairs of integers $H,N$ with
$$
 |H-2N|\le\sqrt w,\quad w\le H-\theta N\le w+1/64,\quad
 P=2^H/3^N .
$$
There are $\asymp\sqrt w$ pairs and $H,N\asymp w$. Indeed $N$ is within $O(\sqrt w)$ of $w/(2\gamma)$. In the central interval of radius $\sqrt w/(4\gamma)$, the balancing inequality is automatic once the narrow constraint on $H-\theta N$ holds, for large $w$. The latter selects an interval of length $1/64$ for the fractional part of $\theta N$ modulo one, up to endpoints. Irrational rotation gives this proportion plus $o(1)$ uniformly in the initial index, by the geometric sum bound at each fixed nonzero frequency.

At a given pair put
$$
 m'=M-\log_2(3P),\quad M'=M-\log_2 P,\quad h'=h-2w,\quad D'=2^{h'} .
$$
Use §5 for the targets $y=3v+1$ with $v$ in complete aligned cells of length $D'$ in $[2^{m'},2^{m'+1})$. This progression has clock height $M'$. Fix $0<A_i'<A_i$ and $\delta>0$. Call a cell good if it passes **all** tests with thresholds $e^{-A_i' m'/h'}$ using the open sets
$$
 E_i^\delta=\{z:\|z\|<1/\delta,\ 
                 \operatorname{dist}(z,\mathbb R^2\setminus E_i)>\delta\}.
$$
Write $f$ for the Brownian probability on the right of (2) with $A_i',E_i^\delta$. The proportion of good cells is at least $f-o(1)$ uniformly in the pairs, by §5 applied along arbitrary sequences. In particular $m'/h'\sim r$ uniformly.

For a parent block starting at $t_0$ put $W=Qt_0+b$. Retain cells with left endpoint $v_0$ satisfying
$$
        [3P v_0,3P(v_0+D'))\subseteq[W,W+QD).
$$
They are disjoint across parents for fixed pair. At each parent boundary this loses at most two straddling cells, a relative $O(PD'/(QD))=O(2^{-w}/Q)$ in aggregate. The cropped ends of the parameter octave and the shift $b$ cost a further $O(D/X)$ in relative length. Thus the weights
$$
 g_{t_0,H,N}=\frac{3PD'}{QD}
       \#\{\text{retained good cells of this parent and pair}\}
$$
lie in $[0,1]$ and their mean over parents is at least $f-o(1)$. Average each parent's weights over pairs, obtaining $g_{t_0}$. Then $\Pr(g_{t_0}\ge 1/r)\ge f-o(1)$ by boundedness.

**Recovering starts and clocks.** For every target $y$ in a retained cell, T4 with no binary prefix, width $1/4$, $\epsilon=1/2$ and the small-modulus corollary supplies at least $c_*P/(Q\sqrt w)$ transformed starts in our class modulo $Q$. The size conditions hold since $\log_2 Q=o(w)$, and $3\nmid y$. They lie in $((y-1/4)P,yP)$, inside the parent's interval by the retention rule. They reach $y$ at time $H$ with odd count $N$, and their site $l$ steps before arrival exceeds $2^{l/16}y$ for $1\le l\le H$. Hence they cannot visit $F$ earlier for large $m$.

If $C'$ is the clock vector at height $M'$ for a hit from $y$, the full vector (1) is exactly
$$
          \sqrt{M'/M}\ C'+\frac{N-H/2}{d_M}(1,1).
$$
This follows by adding $H,N$ to the two records and using $\log_2 P=H-\theta N$. The shift is $O(\sqrt{w/m})$, the multiplier tends to one, and the contracted sets are bounded. Thus a hit in $E_i^\delta$ gives one in $E_i$ eventually.

Within one parent, the ratio of any two targets is bounded above by $2^{1/64}(1+QD/W)<2^{1/16}$ eventually. Two distinct strict arrivals along the same transformed path would violate this bound. At a common time the site and odd count are determined. Thus contributions across cells and pairs are disjoint for each test.

Multiplying the good cell counts by $D'e^{-A_i'm'/h'}$ targets per cell and the supply per target, and summing over the $\asymp\sqrt w$ pairs, gives
$$
        S_i\gg g_{t_0}\exp(-(A_i'+o(1))r).
$$
For $g_{t_0}\ge1/r$ this exceeds $e^{-A_i r}$ for every test. This proves the lower bound $f$ with no independence assumption on the cells. Let $\delta\downarrow0$ to exhaust the interiors. The ambient boundary condition and the countable grid then give the desired sets almost surely. Let $A_i'\uparrow A_i$ and apply §3. This proves (2).

## 7. An exact equality that the limit cannot test

The boundary condition concerns the boundary in the **whole plane**. With $F=\{1\}$, $q=1$ and integral $m$, exact equality of the coordinates in (1) forces
$$
                       \tau-\theta J_\tau=m.
$$
Since $\theta$ is irrational, $J_\tau=0$ and $\tau=m$. Only $2^m$ qualifies in the octave. In particular the diagonal itself is an invalid choice of $E$. The two limiting coordinates agree almost surely on a hit even though the exact clocks agree for only one start.

Run **node collatz/checks/clock-windows.js**. The finite check compares 33,000 grid records under the signed exponent conversion and 524,288 progression records under splitting and rejoining the paths. It checks the two clock transformations and the diagonal example. Integer trajectories and grid floors use exact arithmetic. The scaled clocks in the check use floating point.

Here $m=16$, $A=1/2$, $F=\{1\}$. “Early” requires the first coordinate at most $-1$. “Late” requires the second at least $1$. The final column requires both block tests, allowing different starts.

| $h$ | $q$ | $c$ | Blocks | Hits needed per test | Early | Both |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 1 | 0 | 4,096 | 3 | 1,585 | 611 |
| 4 | 3 | 1 | 4,096 | 3 | 1,514 | 590 |
| 4 | 4 | 3 | 4,096 | 3 | 1,576 | 590 |
| 4 | 64 | 11 | 4,096 | 3 | 1,634 | 587 |
| 8 | 1 | 0 | 256 | 95 | 3 | 0 |
| 8 | 3 | 1 | 256 | 95 | 1 | 0 |
| 8 | 4 | 3 | 256 | 95 | 0 | 0 |
| 8 | 64 | 11 | 256 | 95 | 1 | 0 |

The samples illustrate the sensitivity to finite choices of $h$ and $m$. They cannot estimate a limiting deficit from one half. The script checks the algebra of the transfers. It does not verify the manuscript inputs.

**Open step.** The formula leaves the visiting density $p$ unknown. To use (4) one must supply a lower bound of one half by an independent argument. Next isolate how much passing before an even earlier deadline can come from more than one possible endpoint. That separates an effect of endpoint multiplicity from the unknown density.
