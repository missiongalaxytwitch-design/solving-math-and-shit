# 176f — Actual stationary occupation as a signed drift renewal

**2027-01-02.** A direct Green equation for the actual stationary inverse path (not the unweighted inverse word law) reduces its fixed-root occupation expectation to a *signed*, height-cumulative branch imbalance. No first moment in total stopping time and no a priori $O(\log R)$ occupation bound are needed. The equation identifies the missing cancellation but does not establish it. Even control at each fixed root would not on its own exclude escaping forward spines or extra cycles.

**Inputs.** Main through 176e (7208e17). Valbuena [a7275d5 basin density and actual inverse kernel](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), fixed-basin boundary and almost-sure inverse clock, plus [positive arithmetic envelope](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex). Use 175u distinct-path critical packing and 175z/176d actual inverse clock; 176e positive-drift auxiliary renewal estimate. For a local potential limit use the classical nonarithmetic Blackwell renewal theorem for positive ladder-height increments ([statement](https://encyclopediaofmath.org/wiki/Blackwell_renewal_theorem)). No independently verified new proof or local Lean replay.

## 1. The actual binary reverse chain and its proxy height

Fix a positive **nonperiodic unit odd** root $N$. On unit positive integers use the actual shortcut inverse transition
$$Q^{\rm bin}_y(2y)=\frac{g(2y)}{2g(y)},\qquad
Q^{\rm bin}_y((2y-1)/3)=\frac{3\mathbf1_{y\equiv2\ (3)}g((2y-1)/3)}{2g(y)}.$$
These nonnegative probabilities sum to one by the arithmetic harmonic identity; a nonunit predecessor has zero trace and probability. At each odd state the next odd predecessor is reached almost surely: the probability of a sequence of $h$ consecutive doublings from $y$ is $2^{-h}g(2^h y)/g(y)\to0$ by the fixed-basin boundary theorem. The odd subsequence is precisely the $Q_N$ of 175z. A nonperiodic root makes all inverse paths distinct; a repeated vertex would give a positive forward return at the root.

For a source $x\in\mathcal B_N$ define first-hit shortcut and odd clocks $p,q$ and the correction $W_N(x)$ as before. The probability of its unique inverse path is
$$m(x)=\frac{g(x)W_N(x)/x}{g(N)/N}.$$
The height proxy $H(x)=\log_2 N+p-\kappa q=\log_2(x/W_N(x))$ is within $C_0=\log_2 P_0$ of $\log_2 x$; $\kappa=\log_2 3$, $b=\kappa-1$, $\nu=(2-\kappa)/2$, so $2\nu\log2=\lambda=\log(4/3)$. The inverse binary step adds $1$ or $-b$ to $H$, exactly. Put
$$d(x)=1-g(2x)/g(x)\in[-1,1]$$
on unit sources with positive $g$. The even/odd predecessor probabilities are $(1-d(x))/2,(1+d(x))/2$. Thus the branch drift at $x$ is $\nu-\kappa d(x)/2$.

Let $M(t)=\sum_{H(x)\le t}m(x)$, $O(t)=\sum_{H(x)\le t,\ x\text{ odd}}m(x)$, $C(t)=\sum_{H(x)\le t}d(x)m(x)$. These are expected total binary occupation, odd occupation, and cumulative signed drift imbalance. All are finite at fixed $t$. More quantitatively, the distinct-path reciprocal packing of 175u bounds the number of odd points below height $2^t$ by $O(2^{\theta t}(1+t)^{-3/2})$ with $\theta=H_2(\log_3 2)<1$. Each even point on an inverse path from an odd root has its odd part earlier on that path. For odd part in $(2^{j-1},2^j]$ there are at most $t-j+2$ such dyadic lifts below $2^t$. Sum the dyadic bounds (geometric decay away from the top) to obtain
$$M(t)\ll_N 2^{\theta t}(1+t)^{-3/2}\quad(t\ge1),\qquad
|dC|\le dM.\tag{1}$$
Here $dM,dC$ are the atomic occupation and signed-occupation measures. The same bounds hold at proxy height since $H\ge\log_2 x$. No integrability of the entire binary row at a fixed odd count is assumed.

## 2. Exact signed renewal at real height

The root contributes one visit at $h_0=\log_2 N$. Every other visit is exactly one of the two reverse arrivals. At proxy cutoff $t$ the arrival kernels give
$$M(t)=\mathbf1_{t\ge h_0}+\frac12 M(t-1)+\frac12 M(t+b)
      +\frac12[C(t+b)-C(t-1)],\tag{2}$$
$$O(t)=\mathbf1_{t\ge h_0}+\frac12[M(t+b)+C(t+b)].\tag{3}$$
This is for the actual $g$-tilted path, not the killed first-hit unweighted weights.

Let $S_r$ be the auxiliary iid walk with increments $1,-b$ each with probability $1/2$, $V(t)=\sum_{r\ge0}\Pr(S_r\le t)$. By 176e, $V(t)=t_+/\nu+O(1)$. If $0<\eta<\log2$, the negative exponential moment $\rho_\eta=(e^{-\eta}+e^{\eta b})/2<1$: the convex exponential moment is one at zero and at $\log2$. Choose $\theta\log2<\eta<\log2$. Bound (1) implies $\mathbb E M(t-S_r)\ll_N e^{\eta t}\rho_\eta^r$, since $M(u)\le C_N e^{\eta u}$ for all real $u$ (it vanishes below zero). Thus the remainder vanishes upon iteration of (2). The discrepancy term of (2) is precisely the difference of two translations of $dC$. We obtain
$$\boxed{M(t)=V(t-h_0)+\int_{\mathbb R} K(t-h)\,dC(h),\qquad
K(v)=\tfrac12[V(v+b)-V(v-1)].}\tag{4}$$
In particular $0\le K\le C_1$ by the uniform interval bound for the auxiliary walk and $K(v)\ll e^{\eta v}$ for negative $v$ by Chernoff. This exponential tail and (1) justify the absolute exchange of the measure sum and the kernel sums, including signed $dC$ contributions at arbitrarily high height. The key is that $\theta<1$; a trivial bound of order $2^t$ would not suffice.

## 3. The local kernel limit and an exact occupation equivalence

For clarity, $K(v)$ has an ordinary limit, not just a Cesaro mean. Define the first strict ascending ladder time of the auxiliary walk, $\tau=\min\{r\ge1:S_r>0\}$. It has finite mean by the Chernoff argument of 176e. Its height $L=S_\tau\in(0,1]$ has finite positive mean $\nu\mathbb E\tau$ by Wald. It is nonarithmetic: possible first-crossing heights include $1$, $1-b$, and $2-2b$ from a positive first step, one negative then positive, and two negatives then two positives. Since $b=\log_2(3/2)$ is irrational and $1/2<b<1$, these heights have no common lattice (also no affine common lattice). Decompose the walk at successive strict ascending ladder times. The occupation measure of its pre-ladder segment, of mass $\mathbb E\tau$, is supported on nonpositive heights. The full walk potential is the convolution of this finite measure with the ordinary renewal measure of the ladder heights, by independent increments. Blackwell's theorem applied to the latter yields the interval limit equal to interval length divided by $\mathbb E L$. The finite convolution preserves the limit by domination: the ladder renewal interval count is uniformly bounded by its full walk counterpart, which is uniformly bounded on intervals of fixed width by $V=t_+/\nu+O(1)$. Hence
$$V(v+h)-V(v)\to h/\nu\quad(h>0),\qquad
K(v)\longrightarrow K_\infty=\frac{\kappa}{2\nu}.\tag{5}$$

Integrate (4) in real height from $-\infty$ to $t$ and integrate by parts in the discrepancy measure (or directly use Fubini with $C(h)=\int_{(-\infty,h]}dC$). Absolute integrability follows from (1), the exponential tail, and the absence of any source at negative heights. This gives
$$\boxed{\int_{-\infty}^t M(u)du
=\int_{-\infty}^t V(u-h_0)du+\int_{\mathbb R} K(t-h) C(h)dh.}\tag{6}$$
A crucial difference from a full time-moment estimate is that the signed *cumulative* $C(h)$ occurs here.

If $C(t)/t\to c$ finite, (5), boundedness and exponential tail of $K$ show that the last integral in (6) is $K_\infty c t^2/2+o(t^2)$. Split at $t-A$, then $[t-A,t+A]$, then above; use $C(h)=O(1+h)$, $K(v)\to K_\infty$ uniformly beyond a fixed large $A$, and the negative exponential tail. The first integral in (6) is $t^2/(2\nu)+O(t)$. Nondecreasing $M$ and difference quotients over $[(1-\epsilon)t,t]$, $[t,(1+\epsilon)t]$ yield
$$\frac{M(t)}t\to m_*=1/\nu+K_\infty c,\qquad
\frac{O(t)}t\to o_*=\frac{1+c}{2\nu},\tag{7}$$
the second by (3) and $1+K_\infty=1/\nu$. No upper bound on $M$ was assumed.

Conversely suppose $O(t)/t\to o_*$ finite. From (3), $C(t)=2 O(t-b)-M(t)-2\mathbf1_{t-b\ge h_0}$. Substitute its measure identity in (4). Since $K\ge0$ and $dM\ge0$,
$$M(t)\le V(t-h_0)+2\int K(t-h-b)\,dO(h).$$
If $O(t)=O(1+t)$, the last convolution is $O(1+t)$ by the same bounded-kernel/exponential-tail estimate. Hence $M(t)=O(1+t)$ without any prior binary occupation control. Now substitute the cumulative relation in (6) instead; using (5) and the $O(1+t)$ bounds,
$$(1+K_\infty)\int_{-\infty}^t M(u)du
=\frac{t^2}{2\nu}+K_\infty o_* t^2+o(t^2).$$
The same monotone difference-quotient argument proves existence of the finite slope of $M$, hence of $C$. In particular
$$\boxed{\lim_{t\to\infty} O(t)/t=1/(2\nu)
\quad\Longleftrightarrow\quad C(t)/t\longrightarrow0.}\tag{8}$$
Since actual log height differs from $H$ by a bounded constant, the left side is precisely the desired fixed-root expected odd occupation coefficient $1/\lambda$ per natural log cutoff. Relation (7) also describes any finite nonzero signed linear excess.

There is an even weaker sufficient condition: $\limsup C(t)/t\le0$. The kernel in (6) is positive; this upper bound implies $\limsup t^{-2}\int_{-\infty}^t M\le1/(2\nu)$. The source almost-sure inverse odd height clock and total valuation clock imply also the binary clock $H_i/i\to\nu$ almost surely. Between consecutive odd indices the binary clock gap is $o(i)$ since the cumulative valuation clock divided by odd index tends to two. Hence the number of visits below height $t$ on almost every path has linear coefficient $1/\nu$ for all binary steps and $1/(2\nu)$ for odd steps, by elementary inversion of the positive speed. Fatou gives $\liminf M(t)/t\ge1/\nu$ and $\liminf O(t)/t\ge1/(2\nu)$. Integrating the first inequality and combining the upper bound forces $\int M\sim t^2/(2\nu)$ and then $M(t)/t\to1/\nu$ by monotonicity. The relation (3) and the odd lower bound imply $\liminf C(t)/t\ge0$; thus the one-sided bound implies (8).

## 4. Discounted form and the actual gap

For $\theta\log2<s<\log2$ the positive series $Z_s=\int e^{-s h}dM(h)$ and signed $D_s=\int e^{-s h}dC(h)$ converge absolutely by (1). More generally whenever $Z_s<\infty$, (2) in this range or at smaller positive $s$ gives
$$(1-\rho_s) Z_s=e^{-s h_0}+\tfrac12(e^{s b}-e^{-s})D_s,\qquad
\rho_s=\tfrac12(e^{-s}+e^{s b}).$$
This is the discounted form of (4), not an analytic continuation to zero. If $s\downarrow0$ through convergence values, obtaining $sD_s\to0$ would force $s Z_s\to1/\nu$, the corresponding Abel target. Existence of those convergence values and the necessary bound are not shown.

The actual signed term is
$$C(t)=\frac N{g(N)}\sum_{\substack{x\in\mathcal B_N,\H(x)\le t}}
\frac{(g(x)-g(2x))W_N(x)}x.$$
It is a drift discrepancy in occupation, rather than an assertion of control on the absolute oscillation of $g$. The fixed-modulus marked limits yield cancellation at individual large odd depths for bounded periodic trace approximants, but do not establish a bound on the sum over all binary depths here. The unbounded trace tilt is exactly why the signed forcing estimate of 176e cannot be reused without a new argument. Even fixed-root inverse expectation control must still be related to the global forward-spine excess before one can exclude escape.

**Finite controls.** Run `python stationary-drift-check.py > stationary-drift-check.out`. Tests finite *synthetic* rational binary reverse laws on actual eligible predecessors of roots 5,7,11 (not the unknown actual $g$ probabilities), with three rational proxy values of $\kappa$. There are 819 exact two-clock recurrence/direct Green cells, 243 exact truncated-potential cutoff identities and nine exact discounted identities with the finite horizon terminal term retained. These verify the algebra, not the infinite occupation bound. No proof/disproof or independent verification.
