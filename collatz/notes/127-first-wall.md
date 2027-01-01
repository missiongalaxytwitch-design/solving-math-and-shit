# What a finite ceiling says about the success count

1 January 2027 · Counting a first crossing at its own date · [Checks](../checks/first-wall.js) · [Log](../LOG.md)

At a ceiling of 4,615 there are 410 starts in the upper half that stay under the ceiling through 12 steps and still fail the full ceiling test. At 4,616 there are 17. The first unresolved start jumps from 27 to 255. Here we bound the gap between the short and full tests using that first unresolved start.

## 1. Two errors of different sizes

Use $T(2v)=v,\ T(2v+1)=3v+2$, so a step from an odd number includes one halving. The numerical ceilings below refer to this map throughout. Write $M(x)$ for the largest site through the first visit to 1, or $\infty$ on failure. For integral $X\ge2$ set
$$
 n_X=\min\{x:M(x)>X\},\quad K=\tfrac12\ln(4/3),\quad
 B(X)=\frac1{2K}\sum_{\substack{X/2<x\le X\\ M(x)\le X}}\frac1x .
$$
The test stops at 1, a site above $X$, or a repetition. The last two outcomes count as unresolved at this ceiling. The first unresolved start exists since $M(X+1)>X$. The score $B$ can exceed one. It tends to the natural density $p$ of starts reaching 1 by [Note 121](121-octave.md).

Write $\log=\log_2$, $\theta=\log 3$, $\beta=\theta-1$, $\delta_s=1-H_2((1-s)/\theta)$ with $H_2$ binary entropy, $\kappa=\delta_0=0.05004447\ldots$, $m=\lfloor\log X\rfloor$, and
$$
 \mathcal E(X)=X^{-\kappa}(1+\log X)^{-3/2},\qquad
 \alpha=0.0346.
$$
Let $P_m(X)$ use the same weights and interval as $B$, requiring only $T^i x\le X$ through $m$ steps. We prove
$$
 \boxed{\begin{aligned}
 |P_m(X)-1|&\ll\mathcal E(X),\\
 c/n_X-C\mathcal E(X)&\le 1-B(X)
       \le C\big(n_X^{-0.091}+X^{-\alpha}\big).
 \end{aligned}}                                                     \tag{1}
$$
If every start below $R$ finishes inside $X$ and $X\ge R^{8/3}$, then $|1-B(X)|\ll R^{-0.091}$ since $8\alpha/3>0.091$. Compare [Note 125](125-barriers.md) with its smaller exponent and larger required ceiling. Constants here are ineffective. This research argument uses the proof of [Note 126](126-climbs.md), including its Subspace Theorem input.

If there is a least failure $n_*$ then $n_X=n_*$ eventually, giving $c/n_*\le 1-p\le Cn_*^{-0.091}$. For permanent failures alone, Plasma's [L16028(c)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_index.md) states a stronger avoidance estimate with exponent $0.094053$. A failure stays above or at $n_*$ for every duration. We do not use that manuscript's bound. Here a path can leave the test early and subsequently reach 1.

## 2. Counting the first exit

On fair independent bits let $J_i$ count ones through date $i$, $S_i=\theta J_i-i$ and $W_m=\max_{0\le i\le m}S_i$. The homogeneous model replaces $T^i x$ by $2^{S_i}x$ and uses continuous harmonic weight on the shell. Its normalized score is
$$
 \frac{\ln 2}{2K}\mathbb E(1-W_m)_+
  =1+\frac{\ln2}{K}(\mathbb E W_{m+1}-\mathbb E W_m).
$$
Split off the first bit as in [Note 122 §2](122-wall.md). On a common walk the increase is at most $\beta$ and requires a new strict record at $m+1$. Reversing the increments, its probability is the probability that every positive-date partial sum is strictly positive. This is $O(\mathcal E(X))$ by [Note 125 (3)](125-barriers.md).

To compare the exits, charge each word **only through its first exit date** $i\le m$. More precisely, for each $i$ use all length-$i$ words, restricting the starts separately in the two models to those first leaving at $i$. Every word gives one residue modulo $2^i$. On it
$$
 T^j x=2^{S_j}(x+c_j),\qquad 0\le c_j\le 2^i/3\qquad (0\le j\le i)
$$
by summing the additive terms of the odd steps. The test intersects the shell with upper bounds up to date $i-1$ and a strict lower bound at date $i$. Each endpoint moves by at most $2^i/3$ on deleting the $c_j$. Even if one interval is empty, this costs $O(1/X)$ in the harmonic integral divided by $2^i$. Monotonicity of $1/x$ gives another $O(1/X)$ for replacing the progression sum by the corresponding integral divided by the step.

For a word contributing in either model, $S_j\le1$ for $j<i$ since $x>X/2$. At exit $-1\le S_i\le 1+\beta$ since $x+c_i\le4X/3$ and the upward step is $\beta$. Use odd probability $p_0=1/\theta$ to center the walk. The fair likelihood ratio is
$$
 2^{-\kappa i-\lambda S_i},\qquad \lambda=\theta^{-1}\log(p_0/(1-p_0)).
$$
The centered walk under the fixed upper barrier $1+\beta$ and ending in that fixed window costs $O((1+i)^{-3/2})$ by [Note 080 (4)](080-late.md), with only boundedly many endpoint atoms. Thus the number of contributing words at date $i$ is $O(2^{(1-\kappa)i}(1+i)^{-3/2})$. Summing the errors gives
$$
 \ll X^{-1}\left(1+\sum_{i=1}^m2^{(1-\kappa)i}(1+i)^{-3/2}\right)
 \ll\mathcal E(X).
$$
The initial 1 inside the parentheses covers the whole shell before subtracting exits. This proves the first line of (1).

## 3. A lower bound on the missing weight

Since the orbit of 1 stays within $X$, $P_m-B\ge0$. Write $n=n_X$. If $n>X^{1/12}$, then $1/n\ll\mathcal E(X)$. Otherwise assume $X$ large. Remove factors of two from $n$ and take one odd step. This gives an integer $v\le2n$ prime to 3 with $M(v)>X$. Indeed all sites through this step fit and none can reach 1.

At tilt $b=1/9$ let $Y_b(v)$ be the site at the earliest minimum of $2^{bi}T^i v$ and put $y=Y_b(v)$. Then $y\le v$ is also prime to 3 because $T$ preserves this property. The minimum occurs by $9\log v$ and the path grows by at most a factor two per step. Thus the peak to that date is at most $v^{10}\le X$ for all sufficiently large $X$, giving $M(y)>X$.

By [Note 121 (1)](121-octave.md) and [Note 108 (4)](108-slopes.md) the normalized shell weight of starts $x$ with $Y_b(x)=y$ and peak through arrival at most $X$ is $\gg1/y$, uniformly since $X/y\to\infty$. They all pass the short test. Indeed, if their arrival date $u$ is less than $m$, then $X/2<x\le2^u y$ gives $2^{m-u}<2y$. The remaining steps through $m$ stay below $2y^2<X$. None pass the full test since $M(y)>X$. Hence $P_m-B\gg1/n$ in this case. Combine with §2 for the lower bound.

## 4. The last part of the path

Consider a start counted by $P_m-B$. Let $t>m$ be the first exit date or $\infty$ if a failure never leaves. Every site up to and including the stop is at least $n_X$, since a smaller site finishes within the ceiling.

Take $C_0,\epsilon$ from [Note 126 (1)](126-climbs.md) and fix a rational
$$
          0<d<\min(\epsilon/C_0,10^{-5}).
$$
Choose the earliest minimizer $i$ of $2^{dj}T^j x$ through the stop and write $z=T^i x$, $h=t-i$. Even for infinite $t$ this minimum exists. We have
$$
 n_X\le z\le x,\quad T^{i-j}x>2^{dj}z\ (1\le j\le i),\quad
 T^j z\ge 2^{-dj}z\ (0\le j\le h).                                 \tag{2}
$$
The total normalized shell weight for a prescribed $z$ is $O_d(1/z)$. In detail, for $v=\log(X/z)$, let $F_i(v)$ be $2^{-v}$ times the count of starts up to $z2^v$ satisfying the strict arrival to $z$ at $i$. The uniform bound $\sum_i F_i(v)\ll_d1$ in [Note 108 §3](108-slopes.md) uses only the reverse paths to a fixed target. No forward condition on $z$ is needed. Multiply by $2^v$ and use $1/x<2/X$.

Group $z$ by $2^k\le z<2^{k+1}$. If $h\ge C_0 k$ or the path from $z$ reaches $2^{k/4}z$ by $h$, (2) implies the test in Note 126. This leaves $O(2^{0.909k})$ choices. The sum of their costs is $\ll n_X^{-0.091}$.

In the remaining cases $t$ is finite and
$$
             X<T^h z<2^{k/4}z,\qquad z>X^{4/5}.
$$
We give three bounds. Use the parity estimate $T^j w\le 3^{J_j(w)}\lceil w/2^j\rceil$ of [Note 125 §2](125-barriers.md), with $J_j(w)$ the odd count from $w$.

* **At least $k$ steps left.** At date $k$, (2) requires $\theta J_k(z)\ge(1-d)k-1$. By the fair binomial bound on a complete parity block the cost per octave is $O(2^{-\delta_d k})$. Summation gives $O(X^{-4\delta_d/5})$.
* **Fewer than $k$ steps left and $z\le X^{1-\alpha}$.** The fair parity walk on the octave has to hit $2^{S_h}>X/(4\cdot 2^k)$ by date $k$, since $T^h z\le 2z\,2^{S_h}$. The process $2^{S_j}$ is a nonnegative martingale starting at 1. Stopping at the first crossing or at $k$ gives cost $O(2^k/X)$ per octave, summing to $O(X^{-\alpha})$.
* **Fewer than $k$ steps left and $z>X^{1-\alpha}$.** Count $x$ directly. By minimality at $i$ and $t>m$, $T^m x\ge2^{-dm}z>X^{1-\alpha-d}$. Thus $\theta J_m(x)\ge(1-\alpha-d)m-O(1)$ on at most two blocks of length $2^m$. The cost is $O(X^{-\delta_{\alpha+d}})$.

Both $4\delta_{0.00001}/5$ and $\delta_{0.03461}$ exceed $\alpha$ and $\delta_s$ decreases on this range. This proves the upper bound in (1).

## 5. The limiting distribution at a finite ceiling

One can also keep the limiting weights from [Note 125](125-barriers.md). With $b=1/9$ write $H_b=\{y:Y_b(y)=y\}$ and $\mu_b(y)$ for the limiting fraction of starts landing at $y$. Then
$$
 D_b(X)=\sum_{\substack{y\in H_b\\M(y)>X}}\mu_b(y)
 \ll n_X^{-0.091}+X^{-\delta_b}(1+\log X)^{-3/2}.                    \tag{3}
$$
The different exponent on $X$ accounts for large heads already near or above $X$.

First consider $y\le X$ with exit after $n=\lfloor\log y\rfloor$ steps, allowing infinity. Repeat §4 from $y$, using [Note 125 (5)](125-barriers.md) at the fixed tilt $d$ for the uniform $O_d(1/z)$ arrival cost, including all starting octaves together. In the last case count the heads directly. We have $y\ge z>X^{1-\alpha}$ and $T^n y\ge 2^{-dn}z>X^{1-\alpha-d}$. Thus $\theta J_n(y)\ge(1-\alpha-d)n-O(1)$. Using $\mu_b(y)\ll1/y$, the cost summed over $n\ge(1-\alpha)\log X-1$ is $O(X^{-(1-\alpha)\delta_{\alpha+d}})$, sufficient since $(1-\alpha)\delta_{0.03461}>\delta_b$.

For a whole octave indexed by $n$ a necessary condition for $y\in H_b$ is
$$
 V_j=\theta J_j-(1-b)j\ge-1\qquad(0\le j\le n).
$$
Under independent bits with odd probability $p_b=(1-b)/\theta$ the walk $V$ is centered. The fair likelihood ratio is $2^{-\delta_b n-\lambda_b V_n}$ with $\lambda_b=\theta^{-1}\log(p_b/(1-p_b))>0$. Given the path through $t\le n$ with $V_t\ge-1$, the expected value under this centered law of
$$
  2^{-\lambda_b V_n}\,\mathbf1_{\{V_j\ge-1,\ t\le j\le n\}}
$$
is $O((1+t)(1+n-t)^{-3/2})$. Indeed in each unit interval starting at $-1+l$ for $l=0,1,\ldots$ the probability with the barrier is $O((2+V_t)(1+l)(1+n-t)^{-3/2})$ by the sign-reversed [Note 080 (4)](080-late.md). Sum with the exponential weight and use $V_t\le C(1+t)$. Taking $t=0$ and summing over $n\ge m$ bounds the contribution of $y>X$ by the second term in (3).

If $y\le X$ exits by $n$ at a date $t\ge1$, then $2^{S_t}>X/(4\cdot 2^n)$. Under the centered law for $V$,
$$
 \mathbb E_{p_b} 2^{S_t/2}=r^t,\qquad
 r=\frac{1-p_b+p_b\sqrt3}{\sqrt2}<1.
$$
Hence this crossing condition costs at most $2r^t(2^n/X)^{1/2}$. Under the fair law combine the likelihood ratio, this estimate and the conditional bound. Using $\mu_b(y)\ll1/y$, the octave contributes at most a constant times
$$
 2^{-\delta_b n}(2^n/X)^{1/2}
 \sum_{t=1}^n r^t(1+t)(1+n-t)^{-3/2}
 \ll 2^{-\delta_b n}(2^n/X)^{1/2}(1+n)^{-3/2}.
$$
Split at $n/2$ to see the last inequality. Since $\delta_b<1/2$, summing over $n\le m$ proves (3).

## 6. Checks and limitation

Run **node collatz/checks/first-wall.js**. The script encloses the entropy constants by integer series bounds and checks the half moment using rational bounds on the square roots. For eleven ceilings it compares an affine tree of parity classes with direct integer iteration at every first exit date through $m$. The direct loop also runs the full ceiling test. Scores below are rounded.

| $X$ | $n_X$ | $m$ | exits by $m$ | pass short test only | $P_m$ | walk model | $B$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4,615 | 27 | 12 | 1,312 | 410 | 1.092503 | 1.097330 | 0.640025 |
| 4,616 | 255 | 12 | 1,297 | 17 | 1.108217 | 1.097330 | 1.087971 |
| 262,144 | 1,819 | 18 | 76,526 | 2,482 | 1.051986 | 1.052160 | 1.004900 |

The checks do not certify the asymptotic proof. **The unresolved issue is whether $n_X$ escapes every fixed bound.** A fixed least failure is consistent with all the estimates above. One next question is whether the intermediate drop before a late exit can be counted jointly with the climb, reducing the $X^{-\alpha}$ term without imposing a stronger hypothesis on $n_X$.
