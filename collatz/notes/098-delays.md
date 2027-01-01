# What would a rate in the coin comparison prove?

1 January 2027 · Conditional comparison and finite checks · [Code](../checks/delays.js) · [Log](../LOG.md)

[Note 096](096-one-date.md) compared an odd-count tail to a fair coin. Here we bound the shortfall on both sides by a sum of delays. **Any positive power saving in this one-sided comparison would force a polynomial bound on the time to 1 for every start.** Conversely, any polynomial bound on those times would force some positive power saving. Neither side is proved.

## 1. Statement

Let $T(2a)=a,\ T(2a+1)=3a+2$, let $\tau(x)$ count shortcuts to the first 1, with $\tau(1)=0$ and $\tau=\infty$ on failure, and write $J_n$ for the odd count before date $n$. Use
$$
 \theta=\log_2 3,\quad\gamma=1-\theta/2,\quad b=\theta/(2\gamma),
 \qquad N=\lfloor m/\gamma\rfloor .
$$
Take integer $m\to\infty$, uniform integer $x\in[2^m,2^{m+1})$ and a fair binomial variable $W$ with $N$ trials. Define
$$
 B_m=\Pr(N-2J_N(x)\ge\sqrt N),\qquad
 F_m=\Pr(N-2W\ge\sqrt N).
$$
Following [Note 044](044-heads.md), let $\Lambda(x)$ be the site at the earliest minimum of $2^{t/16}T^t x$ over $t\ge0$. Call $z$ a head if $\Lambda(z)=z$ and $3\nmid z$. Write $\mathcal H$ for the heads. Define
$$
 Q(m)=\sum_{z\in\mathcal H}\frac1z\min\left(1,\frac{\tau(z)}{\sqrt m}\right),
 \qquad H(u)=\sum_{\substack{z\in\mathcal H\\\tau(z)>u}}\frac1z .
$$
A missing path contributes its full reciprocal weight. The sums converge by [Note 044 §2](044-heads.md).

**Comparison.** Under the inputs in §2 there are absolute $c,C>0$ such that for each fixed $0<\epsilon<1/2$,
$$
 \boxed{\quad cQ(m)-O_\epsilon(m^{-1/2+\epsilon})
       \le F_m-B_m\le C Q(m)+O_\epsilon(m^{-1/2+\epsilon}).\quad}       \tag{1}
$$
The error here is additive. We do not assert that the difference is always positive, or that its ratio to $Q$ converges.

Consequently for each $0<\rho<1/2$ all three estimates below are equivalent.
$$
 \begin{aligned}
 (F_m-B_m)_+ &= O(m^{-\rho}),\\
 |F_m-B_m| &= O(m^{-\rho}),\\
 H(u)&=O(u^{-2\rho}).
 \end{aligned}                                                       \tag{2}
$$
Each would imply $\tau(x)=O(x^{1/(2\rho)})$ on **all** positive integers. As an example, a fourth-root saving would give a quadratic time bound.

[Plasma's one-sided rate argument](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/arrival_time.tex#L1039-L1105) relates reciprocal deficits to individual delays for a different statistic. Here we work with one unweighted octave at a single shortcut date. We will only need bounds up to constant factors for the probability of each head. This avoids having to approximate every head's exact limiting weight.

## 2. Inputs

The result is conditional on the following parts of the Plasma manuscript. We have not verified their full proof chains.

* [Note 097](097-restart.md) uses the [residue estimate T1(iii)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p07_machinery/ternary_digits.tex#L634-L654). With $s=0$, $q=1$ it approximates $B_m$ within $O_A(r^{-A})$ for every fixed $A>0$ at cutoff $r$.
* We use the [uniform lower count for strict arrivals, part (b)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L633-L674) and [upper count for each tilted label](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L946-L987). These finite bounds are important. Pointwise convergence to a natural density for each fixed head would not give the needed uniformity.

We also use the elementary score estimates from [Note 095](095-crossing.md), including the small check through 65,536. Its optional large computation is unnecessary.

## 3. How much fair weight lies in a time interval?

Take $r=\lceil m^\epsilon\rceil$ and let $S_i$ be the number of ones in $i$ independent fair bits. Put
$$
 w_i=m-i+\theta S_i,\quad L=\min\{i:w_i\le r\},\quad k=N-L,
 \quad a=\lceil\sqrt N\rceil,\quad K=\lceil ba\rceil .
$$
The walk has negative mean increment, so $L$ is finite almost surely. We initially allow $k<0$. The integer $K$ is the least nonnegative integer with $4^K\ge3^{K+a}$, and differs from $b\sqrt N$ by at most $b+1$.

Uniformly for $|v|\le2\sqrt m$,
$$
  \Pr(k\ge K+v)=
  \overline\Phi\left(1+\frac{v}{b\sqrt N}\right)
       +O\left(\frac{r+\log m}{\sqrt m}\right),                     \tag{3}
$$
where $\overline\Phi$ is the upper normal tail. Indeed, write $n=\lfloor N-K-v\rfloor$ and $U_i=i-\theta S_i$. The event is $\max_{i\le n}U_i\ge m-r$. By reversing the last $l$ increments and applying Hoeffding's inequality,
$$
 \Pr\left(\max_{i\le n}U_i-U_n>d\right)
 \le \sum_{l\ge1}\exp\left(-\frac{2(d+\gamma l)^2}{\theta^2l}\right)
 \ll \exp(-c_0d)
$$
for $d>0$ and an absolute $c_0>0$. Take $d$ a large constant times $\log m$. The two endpoint tests at $m-r$ and $m-r-d$ have normal approximations with error $O(m^{-1/2})$ by the binomial Berry–Esseen bound. The endpoint mean is $\gamma n$ and its standard deviation is $\theta\sqrt n/2$. Since $n=N+O(\sqrt m)$, either standardized threshold is $1+v/(b\sqrt N)+O((r+\log m)/\sqrt m)$. This proves (3).

Put $E_m=(r+\log m)/\sqrt m$. It follows that $\Pr(k\ge K-40)=F_m+O(E_m)$. An interval within the range of (3) of length $u$ has probability between $c_1u/\sqrt m-O(E_m)$ and $C_1u/\sqrt m+O(E_m)$, by upper and positive lower bounds on the normal density in a fixed compact interval. We use half-open intervals, so differences of the two tails are exact.

## 4. The restart test

A high terminal node in Note 097 cannot pass. If $k\ge K-40$ the walk reaches the low node at $L$ without an earlier short-time stop. Indeed, for $i<L$,
$$
            w_i\le w_L+(L-i)\le r+(L-i)<2(N-i)
$$
for large $m$. Thus we may use (3) directly on this part of the walk.

At a low node let $w=w_L\in(r-1,r]$, $Z=2^w$ and draw uniform integer $y\in[Z,2Z)$. The model count is $S_L+J_k(y)$. Write
$$
 R_k(y)=\frac{2^k}{y3^{J_k(y)}},\quad
 \frac{\theta}{2}\left(N-2S_L-2J_k(y)\right)
        =\log_2 R_k(y)+\delta,\qquad
 \delta=m-\gamma N+\log_2 y-w\in[0,1+\gamma).
$$
The pass threshold on the right is $\theta a/2$, which lies in $(\gamma(K-1),\gamma K]$.

On a successful path $R_k<16$ up to first arrival, and after arrival
$$
   -\theta/2\le\log_2 R_k(y)-\gamma(k-\tau(y))<4
$$
by the alternating tail and the score at 1 lying in $[1,16)$. On a failure, $\ln R_k(y)\le k/(3\cdot65536)-\ln65536$ since all visited sites exceed 65,536. This rules out a pass for any such path when $k\le K+\sqrt m$, since $K$ is asymptotic to $b\sqrt{m/\gamma}$.

Consequently for all sufficiently large $m$ the following implications hold.

1. A pass requires $k\ge K-40$.
2. For $k\le K+\sqrt m$, a pass requires $k\ge K+\tau(y)-40$.
3. If $k\ge K+\tau(y)+40$, the test passes.

Here $40$ is just a convenient margin, using $\gamma>1/5$. In particular the unrestricted fair probability at $K-40$ minus the model pass probability equals the probability of a rejection with $k\ge K-40$. By §2 and (3), this last probability differs from $F_m-B_m$ by $O_A(E_m+r^{-A})$.

## 5. Summing the rejections

Write $z=\Lambda(y)$, at date $l$. We have $l\le16(r+1)$ by comparing with the tilted starting value. Also
$$
             \tau(y)=l+\tau(z)                                      \tag{4}
$$
with the convention of infinite delay. The minimum cannot come after a visit to 1, since any later site is at least 1 and has a strictly larger tilt.

For **every** low row and every $z\in\mathcal H$ through $2^{r/2}$, the conditional probability of this label lies between $c_2/z$ and $C_2/z$ with absolute positive constants for all sufficiently large $r$. The upper bound follows by counting through $2Z$. The strict arrivals in $(Z,2Z]$ give the lower bound because a strict arrival at a fixed label makes it the earliest tilted minimum. The interval convention can cost one point, absorbed uniformly since $Z/z\ge2^{r/2-1}$.

The other labels have total probability exponentially small in $r$, uniformly in the row. For labels above $2^{r/2}$ use the upper count and the reciprocal tail for all fixed labels in [Note 044 §2](044-heads.md). A label divisible by three can be reached only by halvings. For each such label at most one start in the half-open octave is a power of two times that label, so their contribution through $2^{r/2}$ is $O(2^{-r/2})$.

Now fix one of the retained heads $z$ and put $u_z=\min(\tau(z),\sqrt m)$. The following intervals refer to the fair variable $k$. The probability of the label is evaluated **separately in every row**.

* On $[K-40,K-40+u_z)$ that label always rejects by §4 and (4). Its contribution is at least $(c_3 u_z/\sqrt m-O(E_m))/z$ by (3).
* For $\tau(z)<\sqrt m$, rejection above the reference cutoff is confined to $[K-40,K+40+16(r+1)+\tau(z))$. Its contribution is at most $(C_3 u_z/\sqrt m+O(E_m))/z$. For larger or infinite $\tau(z)$ use the upper probability $C_2/z$ directly.

Both intervals, when used, lie in the stated range of (3) for large $m$. The total endpoint error is $O(E_m)$ since $\sum_{z\in\mathcal H}1/z<\infty$. Restoring the omitted heads costs $O(2^{-r/84})$ by Note 044. Take $A$ large enough in terms of $\epsilon$ to absorb $r^{-A}$. This proves (1).

## 6. Rates, individual starts and a finite version

By summing the lengths of intervals, including the whole interval for a miss,
$$
        Q(m)=\frac1{\sqrt m}\int_0^{\sqrt m}H(u)\,du .
$$
Since $H$ is nonincreasing, $H(\sqrt m)\le Q(m)$. Conversely integration of $O(u^{-2\rho})$ for $u\ge1$ gives $Q(m)=O(m^{-\rho})$ if $2\rho<1$. Comparing arbitrary $u$ with $\sqrt{\lfloor u^2\rfloor}$ and taking $\epsilon<1/2-\rho$ in (1) proves (2).

Any missed head would keep a positive summand in $H(u)$ forever. For a head with large finite $\tau(z)$, $H(\tau(z)/2)\ge1/z$, so (2) gives $\tau(z)\ll z^{1/(2\rho)}$. An arbitrary start $x$ reaches a head $z\le2x$ within $O(\log(2x))$ steps. Remove factors of two, use one odd step to get a site prime to three, then take its tilted minimum. This proves the asserted universal time bound.

Conversely suppose all starts reach 1 with $\tau(x)\ll x^d$ for some $d>0$. A summand in $H(u)$ then needs $z\gg u^{1/d}$, so the reciprocal tail gives $H(u)\ll u^{-1/(42d)}$. Any $0<\rho<\min(1/2,1/(84d))$ now works in (2). The loss in the converse exponent comes from the simple head-count estimate. We have no equivalence at $\rho=1/2$.

For a finite diagnostic, truncate $Q(m)$ at $z\le m^D$ for any fixed $D>0$. The omitted weight is $O(m^{-D/42})$. Recognizing each head takes at most $16\log_2 z+1$ steps, and the delay test takes at most $\lceil\sqrt m\rceil$ further steps. Taking $D>42\rho$ preserves the power test for $\rho$. A vanishing truncated sum along an unbounded sequence would already imply Collatz for any fixed $D>0$, since every missed head eventually occurs in the sum. This last observation alone does not give the quantitative comparison (1).

## 7. Checks

Run **node collatz/checks/delays.js**. The script computes $N$ and $K$ by integer comparisons. For $(m,r)=(256,8),(1024,9),(4096,10),(16384,11),(65536,12)$ it checks the split in (4) and the score margins at all integer sites from $2^{r-1}$ through $2^{r+1}-1$. This covers every possible restart site for those cutoffs. For the margin check it compares $R^2$ with $3^a$ at offsets $K+40,K+41$ after the first 1, and $16R^2$ with $3^a$ at offsets $K-42,K-41$. Each parity subsequence of the score after hitting 1 increases. The interval before the first 1 is covered by Note 095. No failing path occurs in these checks.

For a separate illustration, fix the cutoff at $2^{22}$ and use the prefix sieve from Note 044. Exactly eleven heads occur, including 1. The sum in the last column is truncated down to the displayed precision. The number late counts times strictly greater than the indicated window.

| $m$ | Window $\sqrt m$ | Late | Truncated $Q$ |
| ---: | ---: | ---: | ---: |
| 65,536 | 256 | 10 | 0.000006722985 |
| 102,400 | 320 | 9 | 0.000006705245 |
| 129,600 | 360 | 1 | 0.000006214379 |
| 160,000 | 400 | 0 | 0.000005597175 |
| 1,048,576 | 1,024 | 0 | 0.000002186396 |

Even when the late count vanishes, the truncated sum still records the actual time spent. These examples use a **fixed** small list. They do not estimate the discarded mass or demonstrate decay of the full sum.

**Open question.** Can the reciprocal tail $H(u)$ be forced to shrink using the restrictions that define a head? Even the weaker conclusion $H(u)\to0$ would rule out every failure. A proof of a power rate would have to control long finite delays as well.
