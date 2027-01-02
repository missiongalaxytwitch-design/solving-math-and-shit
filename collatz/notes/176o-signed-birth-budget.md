# 176o — Relative signed birth budgets and fixed-width ternary cancellation

**2027-01-02.** Audit whether the critical valuation-two birth test of 176n can be settled by signed cancellation. Extend the elementary digit estimate of Note 106 to any fixed ternary width, then apply the relative head transport of 174d–e. The signed birth sum on valuation two converges at the critical weight (indeed even without the logarithmic weight), with a uniform relative bound on any high-minimum tail. Thus, under the earlier directed-divergence inputs, the two critical divergent positive masses of a hypothetical nonconstant component label must cancel up to a convergent signed correction. This explains precisely why proving signed cancellation alone is insufficient. No one-sided absolute birth budget or universal convergence is proved.

**Inputs.** Main through 176n (af50bb9). Read 106 §§4–7, 174d–e, 175x (related fixed-mask inverse-shell cancellation), 176m–n. Retain the strict actual-height arrival estimates, relative head transport, and the minimum law of Notes 108,174d–e as working analytic inputs; they are not independently rebuilt here. Rechecked Valbuena main at [a7275d5](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex) and Shaik [January 1 v1, Lemma 4(6)](https://hexagonmath.org/pdf/2701.00789v1) for fixed excess-conductor Fourier decay. The new fixed-*physical-clock* mask proof below follows the elementary entropy-spacer mechanism of Note 106 rather than importing the odd-clock Fourier theorem. No claim of priority for fixed-conductor mixing or independent Lean verification.

## 1. A fixed-width extension of the source digit estimate

Let $q=3^b$, $b\ge1$ fixed, and let $\sigma$ be a real bounded periodic mask modulo $q$ of mean zero. For an interval $I$ of $D$ integers and an event $E$ determined by $(T^d x,J_d(x))$, the extension needed is
$$\boxed{\left|\sum_{x\in I\cap E}\sigma(x)\right|\ll_{b,N,\sigma}D(1+d)^{-N}+2^d\quad(N>0).}\tag{1}$$
The remainder constant may depend on the mask. Here $T$ is the ordinary shortcut, $J_d$ the number of odd departures. We give the block argument to avoid trying to infer mod-nine cancellation just from mod-three cancellation.

For a fair parity word of length $d$ and odd count $K$, put $T^d x=(3^K x+P)/2^d$, $U=P/2^d$. Work with ternary digits of dyadic rationals using modular inverses. Define $M_b(d,s)$ to be the expected maximum, over all nonzero frequencies $h$ modulo $q$, of the squared conditional character of the $b$-digit block starting at digit $K+s$ of $U$, given $K$ and the first $K+s-1$ digits. Digits are indexed starting at 1. All quantities lie in $[0,1]$. The conditional entropy deficit of a $b$-digit block dominates this maximum up to a constant depending only on $b$: for its probability vector $\pi$ the squared nontrivial character is bounded by $q\sum_j(\pi_j-1/q)^2$, and the entropy deficit dominates that sum by convexity.

As in 106, $(K,P)$ determines the parity word, and $E U=d/4$. With $L=\lceil d/\log_2 3\rceil$, the count and first $L$ ternary digits of $U$ together with $\lfloor P/3^L\rfloor$ determine $P$ and the word. The last integer has mean $\le d/4$, entropy $O(\log(d+2))$ by the geometric entropy bound; the count also costs $O(\log(d+2))$. Thus the sum of conditional single-digit entropy deficits through $L$ is $O(\log(d+2))$. For $d=64v$, the probability $K>36v$ is $O(1/v)$, and for the other counts all the blocks at offsets $1\le s\le2v+1$ fit by $L\ge40v$ for large $v$ at fixed $b$. Sum their block entropy deficits using the conditional chain rule; each individual digit appears at most $b$ times, even after conditioning on $K$. The exceptional counts cost $O(v\cdot1/v)$. Therefore
$$\sum_{s=1}^{2v+1}M_b(64v,s)\ll_b\log(v+2).$$

Split a longer fair word into blocks of lengths $v,v,64v,d-66v$ with counts $k_i$, preceding counts $p_i$, and following lengths $l_i$. The offsets satisfy $U=\sum_i3^{K-p_i-k_i}2^{-l_i}U_i$. Reveal the counts and the first $p_i+k_i$ digits of each $U_i$. They determine the first $K$ digits of $U$ and the known carry into the next $b$ digits. Given this data the next $b$-digit blocks are independent, and their sum with unit multipliers modulo $q$ determines the output $b$-digit block up to a known translation. For any nonzero output frequency the squared conditional character factors, with nonzero frequencies on each block. Revealing additional data increases the mean of the maximum squared character by convexity; bound each factor by its pointwise maximum and drop factors two and four. For given first count $k$ and second count $h$, the third factor averages to $M_b(64v,1+k+h)$. The second count is independent of block one and has maximum atom $O(v^{-1/2})$. Averaging the third factor using the preceding sum gives
$$M_b(d,1)\ll_b v^{-1/2}\log(v+2)\,M_b(v,1),\qquad v=\lfloor d/66\rfloor.$$
Iterate any fixed number of times to conclude $\sqrt{M_b(d,1)}\ll_{b,N}(1+d)^{-N}$. Only fixed $b$ is asserted.

For a complete word block of $2^d$ integer starts beginning at $a$, predict the final output by the unique integer congruent to $U$ modulo $3^K$ in $[3^K a/2^d,3^K a/2^d+3^K)$. Given $K$ and the low $K$ digits this prediction is known. The true output equals the prediction except on an exponentially small proportion: discard $K<d/3$, $U>3^{d/6}$ by its mean, and the final fraction $3^{-d/6}$ of the starts (plus endpoint rounding). For predicted output $y$, $x=(y-U)2^d/3^K\pmod q$ is a unit-affine function of the next $b$ digits. Fourier expansion of a fixed centered mask and Cauchy–Schwarz give normalized signed discrepancy $O_{b,\sigma}(\sqrt{M_b(d,1)})$ for all events determined by predicted $(y,K)$; pay the exceptional probability for the actual event. Partition $I$ into complete blocks and a remainder. This proves (1). The argument controls arbitrary masks on a fixed quotient, not conditional independence of growing quotients.

## 2. Relative clipped harmonic source bounds

Use $m(x)=\min_i T^i x$, the minimum law $\mu$ with total mass 1, $F(Y)=\mu([Y,\infty))$, and $g_Y(x)=\mathbf1_{m(x)\ge Y}$. As in 174d–e, fix the tilted head parameter $a=1/64$ and let $H_a$ be the set of earliest global tilted minima. For head $w$ the strict actual-height arrivals are exactly the starting fibre of that head; the ordinary minimum is constant on this fibre. The earlier estimates give uniform bounds
$$\#\{x\le X:g_Y(x)=1\}\ll XF(Y),\qquad
\sum_{w\in H_a:m(w)\ge Y}1/w\ll F(Y).\tag{2}$$
For an exact binary invariant $f$, let $\rho=\mu\{y:f(y)=1\}$. We also have
$$\#\{x\le X:f(x)=1\}\ll X\rho,\qquad
\sum_{w\in H_a:f(w)=1}1/w\ll\rho.\tag{3}$$
Indeed $f(w)=f(Tw)$, so 174e (2) charges even nonunit heads to the minimum of their unit successor, and the uniform strict-head arrival count $\ll X/w$ gives the first inequality. The minimum laws on individual labels converge with total mass 1, hence all bounded label tests converge in empirical mean, including $g_Y$ and $f(x)=f(m(x))$. Thus $\rho$ is the natural density of $f$; $F(Y)$ is the natural density of $g_Y$. These are the retained minimum/head prerequisites, not deductions from fair bits alone.

The clipped source localization of 174e (6)–(8) extends from a centered ternary digit to $\sigma$ in (1). For clarity, at a fixed strict arrival time $t$ and odd count $j$ to head $w$, the ratio $R=2^t/3^j>2^{at}$ and the enclosing interval has length $O_a(R)$, with $x\asymp_a Rw$. Drop the initial height tests through $d-1$, $d=\lfloor at/4\rfloor$, as in 174e §3. The remaining test is determined by $(T^d x,J_d(x))$ in the clipped interval. Erroneously retained starts require an atypically high count between a failed initial date and $2d$, which has exponentially small proportion by the fair-word binomial estimate, with endpoint remainder $O(2^{2d}/R)$. Applying (1) to the remaining event therefore bounds the signed count by $O_{a,b,N,\sigma}(R(1+t)^{-N})$ on every clip. Summation by parts with $1/x$ costs $O_a((Rw)^{-1})$. Summing over the at most $t+1$ cells gives a clipped harmonic source at time $t$ bounded by $O_{a,b,N,\sigma}((1+t)^{-N}/w)$ for every $N$, after changing the exponent. Bounded times use the same strict-arrival count. This is the identical early-test argument of 174e, now using the fixed-width digit bound instead of the one-digit bound.

For either $g=f$ or $g=g_Y$, denote its mass by $\rho_g=\rho$ or $F(Y)$ respectively. Summing over the selected heads using (2)–(3) and dominated convergence over times and heads gives
$$G_{\sigma,g}(X)=\sum_{x\le X}\sigma(x)g(x)/x,qquad
\boxed{\sup_X |G_{\sigma,g}(X)|\ll_{b,\sigma}\rho_g,\quad G_{\sigma,g}(X)\text{ has a limit}.}\tag{4}$$
The implied constants include the fixed strict-arrival/transport constants but not $Y$, the label, or the cutoff. Formula (4) concerns the signed ordered harmonic sum, not its absolute summability term by term. Odd restriction inherits (4) exactly because $m(2x)=m(x)$ and $f(2x)=f(x)$:
$$G^{\rm odd}_{\sigma,g}(X)=G_{\sigma,g}(X)-\tfrac12G_{\sigma(2\cdot),g}(X/2).$$
The doubled mask remains centered, as 2 is a unit modulo $3^b$.

## 3. Valuation-two signed birth balance

For odd $x$, let $\beta_g(4x)$ denote the signed birth indicator for endpoints $g(4x),g(4x+1)$ and midpoint $g(8x+1)$ (positive for 010, negative for 101, zero otherwise). For invariant $f$, 176n gives $\beta_f(4x)=f(9x+2)-f(x)$. To treat thresholds, put
$$D_g(X)=\sum_{\substack{x\le X\\x\ {m odd}}}\frac{g(9x+2)-g(x)}x.$$
Change variable $y=9x+2$, so $y$ is odd and congruent to 2 mod 9. For $\sigma(y)=9\mathbf1_{y\equiv2\ (9)}-1$ and $H_g^{\rm odd}(X)=\sum_{x\le X,\ x\ {m odd}}g(x)/x$, there is an exact finite identity:
$$
\boxed{D_g(X)=G^{\rm odd}_{\sigma,g}(9X+2)
+[H_g^{\rm odd}(9X+2)-H_g^{\rm odd}(X)]
+\sum_{\substack{y\le9X+2,\ y\ {m odd}\\y\equiv2\ (9)}}\frac{18g(y)}{y(y-2)}.}\tag{5}
$$
All odd $y$ in the correction are at least 11. The first term satisfies (4); the middle term is $O(\rho_g)$ by the empirical bound at the top of a fixed-ratio window (also valid for bounded $X$); the correction is absolutely summable with sum $O(\rho_g)$ by the reciprocal-square bound from the empirical estimates. Since $g(2x)=g(x)$, its odd count below $X$ is $\rho_g X/2+o(X)$ by the natural density input. Partial summation therefore gives middle-term limit $\rho_g\log(9)/2$. Thus $D_g$ converges with uniform partial bound $O(\rho_g)$.

For $g_Y$, equality of endpoints and of the compared midpoint with $g_Y(9x+2)$ is guaranteed whenever $x\ge Y$. Indeed $m(x)=\min(x,m(Tx))$, and the exact forward paths from $4x+1$ to $4T(x)$ and from $8x+1$ to $9x+2$ do not visit sites below $x$. Dyadic halving is exactly minimum-preserving. If $x<Y$ the first endpoint $g_Y(4x)=g_Y(x)=0$, so the birth cannot be negative and a positive birth implies $g_Y(9x+2)=1$. Therefore
$$|\beta_{g_Y}(4x)-[g_Y(9x+2)-g_Y(x)]|\le \mathbf1_{x<Y}g_Y(9x+2).$$
The correction is confined to $(Y-2)/9\le x<Y$, where for all sufficiently large $Y$, $1/x\ll1/Y$ and the count of eligible images is $O(YF(Y))$ by (2); bounded $Y$ follows directly from (2). The total weighted correction is $O(F(Y))$ and is finite for each fixed $Y$. Consequently
$$\boxed{\sup_X\left|\sum_{x\le X,\ x\ {\rm odd}}\beta_g(4x)/x\right|\ll\rho_g,\quad
\sum_{x\ {m odd}}\beta_g(4x)/x\text{ converges}.}\tag{6}$$
For invariant labels, complementing changes the signed sum's sign, so the bound may use $\min(\rho,1-\rho)$. No assertion about absolute convergence.

For any $p>0$, partial summation with decreasing $(\log_2(4x))^{-p}$ shows the same signed series with this weight converges, and its tail above $X$ is $O_p(\rho_g/(\log_2(4X))^p)$. For thresholds the signed births vanish unless $8x+1\ge Y$ (positive birth) or $x\ge Y$ (negative birth); thus
$$\boxed{\left|\sum_{\nu_2(n)=2}\frac{b_{1,g_Y}(n)-b_{0,g_Y}(n)}{n(\log_2 n)^p}\right|\ll_p\frac{F(Y)}{(\log_2(2+Y))^p}.}\tag{7}$$
At $p=0$ the bound means $O(F(Y))$. The sums use increasing integer cutoffs, and $b_{e,g}$ means the directed pattern for $g$. Support and comparison at the initial cutoff absorb all bounded $Y$.

Under Note 176n's directed critical divergence input, a nonconstant invariant label has both positive masses at $p=1/2$ diverging while their difference converges by (6) and partial summation. In particular their truncated ratio tends to one. The same holds at $p=0$. A signed bound or cancellation at this valuation layer cannot alone prove convergence. The still-missing estimate is a bound for **one positive mass alone**, not a bound for the signed surplus between them.

## 4. Controls and limitations

Run `python signed-birth-budget-check.py` in `collatz/checks`. The exact modular code checks 12000 decompositions with four independent synthetic parity blocks and widths 1,2,3,5, and 20000 source-residue recovery cells from actual integer parity words. Checks the finite harmonic transformation and odd-mask subtraction on 140 dyadic-copy synthetic labels/cutoffs. Separately use the true shortcuts stopped at a finite upper cutoff or repeat, and check the threshold birth/correction inequality on 13750 cells, including 4405 nonzero signed births and 23 early corrections. The stopped-minimum labels are **not** claims about true infinite minima. No finite experiment can justify the uniform entropy-decay or infinite head-transport estimates; those are mathematical deductions with declared inputs. No independent formal verification or Collatz resolution.
