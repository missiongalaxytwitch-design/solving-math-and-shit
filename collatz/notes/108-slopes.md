# A single arrival date tests both kinds of failure

1 January 2027 · Critical slopes, reciprocal sums and a uniform error bound · [Checks](../checks/slopes.js) · [Log](../LOG.md)

[Note 107](107-density.md) used the homogeneous coefficient of a Collatz path. A cycle eventually makes that score increase, so the test there detects only escape. Here we use the actual sites. We give a test for **the full conjecture** based solely on starts that first reach 1 at a specified date. We also show what can be measured accurately when we keep only a prescribed range of slopes.

There is a missing estimate near slope zero. The theorem gives no proof that the mass there vanishes. In particular the finite checks below cannot establish convergence of every orbit.

## 1. The statistic

Write $T(2v)=v$, $T(2v+1)=3v+2$ and let $\tau(x)$ be the first shortcut date at 1, including zero or infinity as appropriate. Use binary logs, $\theta=\log_2 3$, $\gamma=1-\theta/2$ and $K=\gamma\ln 2$. On a successful path from $x>1$ put
$$
       \lambda(x)=\min_{0\le i<\tau(x)}
                      \frac{\log_2 T^i x}{\tau(x)-i}.
$$
Set $\lambda(1)=\infty$ and $\lambda(x)=0$ on failure. At each date, this ratio compares the current size in bits to the number of steps still needed. A small minimum means that somewhere on this path the remaining wait is long for the site's size.

Fix a rational $0<b<\gamma$. We keep the values in $[0,b]$ exactly and pool all larger values into a single symbol $*$. Denote this label by $L_b(x)$. For any set $A$ of labels define
$$
       \nu_n(A)=\frac1K
            \sum_{\substack{\tau(x)=n\\L_b(x)\in A}}\frac1x.
$$
This is finite by inverse enumeration. It need not have total mass one. In contrast let $\nu$ be the limiting law of the label on all positive starts through $X$ as $X\to\infty$.

**Results.** The law $\nu$ exists in the sum of absolute differences, and $p=1-\nu(\{0\})$ is the natural density of success. Then

* $p=1$ if and only if every positive integer visits 1.
* On the positive labels, including $*$, $\nu_n$ converges in the sum of absolute differences to the restriction of $\nu$ there. In particular $\nu_n(\mathrm{all})\to p$.
* Write $\kappa=1-H_2(1/\theta)=0.05004447\ldots$, with $H_2$ the binary entropy. For every $0<g<\kappa$ and $N>0$, uniformly in $0\le c\le b$,
$$
    \sum_{s\in(c,b]\cup\{*\}}|\nu_n(\{s\})-\nu(\{s\})|
          \ll_{b,g,N} (1+n)^{-N}+2^{-gc n}.                         \tag{1}
$$
Only countably many terms are nonzero. At zero the numerical bound in (1) is vacuous. The preceding convergence statement there has no asserted rate.

For example, take $c_n=(\log_2 n)^2/n$ once this is below $b$. We get
$$
 1-\frac1K\sum_{\substack{\tau(x)=n\\
             T^{n-j}x>2^{c_n j}\ (1\le j\le n)}}\frac1x
       =\nu([0,c_n])+O_{b,N}(n^{-N})                                 \tag{2}
$$
for **every** $N>0$. This can be computed by growing the inverse tree from 1 and discarding a path immediately if it fails a displayed inequality. The right side tends to the combined density of escapes and orbits entering other cycles. The error controls the measurement of a **shrinking interval**. It gives no such error for replacing that interval by the single point zero.

**Sources.** We use the tilted minima of [Plasma's landing-law manuscript](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L23-L138) and adapt the strict arrival analysis of [L16020 §§1–7](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_proof.md). Compare also [L15859](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_index.md) on a different fixed-count test and [Note 044](044-heads.md) on approximation of basin mass. For clarity §§2–3 derive the required estimates from the digit and renewal arguments in [Note 106](106-layer.md) and [Note 107](107-density.md). No formal verification or priority claim is made.

## 2. A common starting distribution

Let $Y_d(x)$ be the site at the **earliest** minimum of $2^{di}T^i x$ over all $i\ge0$, for $0\le d\le b$. For $d=0$ this selects the actual minimum, which always exists by well-ordering. For $d>0$ one need check only $i\le(\log_2 x)/d$. Let
$$
             H_b=\{y:Y_b(y)=y\}.
$$
We include multiples of three here. These sites are odd since a halving reduces the tilted size. A unit means an integer prime to 3.

For $0\le d\le b$,
$$
             Y_d(x)=Y_d(Y_b(x)),\qquad
             Y_d(x)=1\ \Longleftrightarrow\ \lambda(x)>d.             \tag{3}
$$
Indeed every earlier site $j$ steps before $Y_b(x)$ is strictly larger than $2^{bj}Y_b(x)$, and the later comparisons are unchanged on restarting. The second assertion compares the first visit to 1 against every earlier site. A tie favors that earlier site. For a failure both sides are false, including at zero. In particular $L_b(x)=L_b(Y_b(x))$ exactly.

For $y\in H_b$ let
$$
 M_t^b(y)=\frac1K\sum_{\substack{T^t x=y\\
                      T^{t-j}x>2^{bj}y\ (1\le j\le t)}}\frac1x.
$$
We use three estimates, proved below. Set $\delta_b=1-H_2((1-b)/\theta)>0$.
$$
\begin{aligned}
 \sum_{\substack{y\in H_b\\y\ge R}}\frac1y
       &\ll_b R^{-\delta_b}\quad(R\ge1),\\
 M_t^b(y)&=\mu_b(y)+O_{b,N}((1+t)^{-N}/y),\\
 \mu_b(y)&=\lim_{X\to\infty} X^{-1}\#\{x\le X:Y_b(x)=y\},
 \qquad
 \mu_b(y)\asymp_b 1/y\quad(3\nmid y).                                \tag{4}
\end{aligned}
$$
The mass is zero at nonunits, and $\sum_{H_b}\mu_b(y)=1$.

For the first estimate, in $2^m\le y<2^{m+1}$ the first $m$ parities run once over the binary words. If there are $j$ ones then $T^m y\le2\cdot3^j$ by subtracting $2^{m+1}$ from $y$ and following the same word from a nonpositive integer. Membership in $H_b$ forces $\theta j\ge(1-b)m-1$. A fair binomial bound and geometric summation give the claim.

## 3. Strict arrivals using actual heights

We detail the change from the coefficient barrier in Notes 106–107. Fix the target $y$ and a strict reverse path of length $t$ as in $M_t^b$. Write $W_i=2^i3^{-j_i}$ for the reverse ratio with $j_i$ odd inverses. At reverse date $i$ the site is $x_i$ with $x_0=y$ and $x_t=x$. For $R=W_t$ we have
$$
 \frac{Ry}{x}=\prod_{i\le t,\ \mathrm{odd\ inverse}}
                 (1+1/(3x_i))\le\exp(C_b/y),\qquad
 R(y-C_b)\le x\le Ry,\quad C_b=\frac1{3(2^b-1)}.                    \tag{5}
$$
Indeed $x_i>2^{bi}y$ at positive dates and $W_i\ge x_i/y$. Use the affine formula in Note 106 for the second bound. Thus $x\gg_b Ry$ even for small $y$, $R>2^{bt}$ at positive dates, and the possible inputs at fixed $(t,j_t)$ lie in an interval of length $O_b(R)$.

For any interval clipping of the parents $x$ in this cell,
$$
 \#\{\text{allowed odd extensions of these parents}\}
     -\tfrac13\#\{\text{these parents}\}
                   = O_{b,N}(R(1+t)^{-N}).                          \tag{6}
$$
Here allowed means both integral and strictly above the next tilted threshold. For large $t$ take $n=\lfloor bt/4\rfloor$. In forward coordinates retain the input threshold $x>2^{bt}y$ in the clipped interval and all tests at dates at least $n$, dropping tests at dates $1,\ldots,n-1$. The remaining event is determined by $(T^n x,J_n(x))$ inside the interval, so [Note 106 (4)](106-layer.md) bounds the residue discrepancy. An added path has $T^i x\le2^{b(t-i)}y$ for some $i<n$ and $T^{2n}x>2^{b(t-2n)}y$. On these first $2n$ steps all sites are at least $2^{bt-2n}y$. Their correction product is below 2 for large $t$. Consequently
$$
          \theta(J_{2n}-J_i)>(1-b)(2n-i)-1 .
$$
This costs exponentially little on complete parity blocks of length $2^{2n}$ by a union bound. One remainder is negligible since $R\ge2^{4n}$.

An integral odd extension can be excluded by size only when $x\le(3\cdot2^{b(t+1)}y+1)/2$. Then the retained comparison at date $n$ similarly forces $\theta J_n\ge(1-b)n-O(1)$. This has exponentially small normalized count as well. Bounded dates cost a bounded multiple of $R$ by (5), proving (6).

Apply the renewal calculation of [Note 107 §4](107-density.md) with these actual comparisons. To specify the uniformity, put $F_t(v)=2^{-v}$ times the count of strict arrivals at date $t$ with $x\le y2^v$. Use $E_0=F_0$ and
$$
 E_{t+1}(v)=F_{t+1}(v)-\tfrac12 F_t(v-1)-\tfrac12 F_t(v-1+\theta).
$$
The odd parent cutoff is $(3y2^v+1)/2$, so the half-unit adjustment contributes at most one parent per date. The other errors sum by (6) since contributing ratios sum to $O_b(2^v)$ by (5) and geometric spacing. All terms vanish for $v<bt-O_b(1)$ and are $O(2^{t-v})$. Hence
$$
 \|E_t\|_\infty\ll_{b,N}(1+t)^{-N},\qquad
 \sum_{m\in\mathbb Z}\sup_{m\le v<m+1}|E_t(v)|
                          \ll_{b,N}(1+t)^{-N},
$$
splitting the last sum at $2t$. All constants are uniform in $y$.

By Note 107 (7)–(8) the density is $(\gamma y)^{-1}\sum_t\int E_t$. The partial sum through date $t$ telescopes to $(\gamma y)^{-1}\int F_t=M_t^b(y)$. This proves the rapid error and the upper bound $O_b(1/y)$. Also $\sum_t F_t(v)$ is uniformly bounded by the unit-interval renewal bound of that proof. Thus the empirical label probabilities are dominated by $C_b'/y$ on heads. Every start belongs to exactly one head, so (4) gives convergence in the sum of absolute differences and total mass one.

For a nonunit the only inverse steps are doublings, giving zero limiting mass. For a large unit, use a stronger coefficient tilt $b<d<\gamma$ rational in Note 106. Such paths satisfy $x_i>2^{di}(y-C_d)$ and hence $x_i>2^{bi}y$ for all positive $i$ once $y$ is large enough. The coefficient path lower bound there gives $M_t^b(y)\gg_b1/y$ for large units in $H_b$ by $x\le Ry$. The same strict-path estimate works for a large unit target even if it is not a head. For a bounded unit, prepend a bounded number of reverse doublings to reach a large unit and continue with these paths. This proves (4).

## 4. Cutting the exact arrival layer

The limiting law $\nu$ is the image of $\mu_b$ under $L_b$ by (3). If there is a failure, take the first unit after an odd step on that orbit and apply $Y_b$. This gives a failing unit head, with positive mass by (4). This proves the claim about $p$ and includes both possible types of failure.

For a start reaching 1 at date $n$, its earliest tilted minimum occurs by $n$. Cut there. Conversely any strict arrival to a successful head $y$ followed by its path to 1 gives such a first visit. No earlier site can equal 1 since it is strictly above $y$. This gives the exact identity
$$
        \nu_n(A)=
          \sum_{\substack{y\in H_b,\ \tau(y)\le n\\L_b(y)\in A}}
                         M_{n-\tau(y)}^b(y).                         \tag{7}
$$
Every fixed successful head contributes a mass tending to $\mu_b(y)$, dominated by $O_b(1/y)$. Thus the full positive part converges in the asserted norm.

For a quantitative bound on labels above $c$, first keep $\tau(y)\le n/2$. Their total absolute error is $O_{b,N}(n^{-N})$ by (4). For the remaining successful heads with $\lambda(y)>c$, we have $\log_2 y>c\tau(y)>cn/2$ just by considering the initial site. The total error from these heads, even those with $\tau(y)>n$, is $O_b(2^{-\delta_b cn/2})$.

To get (1), fix a smaller rational $0<d<b$ with $\delta_d>g$ and choose $g/\delta_d<\alpha<1$. On $(c,d]$ if nonempty, use the same proof at tilt $d$ and cut the sum at $\alpha n$ in place of $n/2$. This gives $O_{b,g,N}(n^{-N}+2^{-gc n})$ there. The rest of the labels above $c$ are above $d$, so the original bound at fixed cutoff $d$ is already rapidly decaying. The split uses the same actual ratios on both ranges. This proves (1) and then (2).

## 5. Exact positions of jumps and the finite test

At an exact slope $0<s\le b$, let
$$
 \mathcal E_s=\{z>1:Y_s(z)=z,\ \tau(z)<\infty,\
                            \log_2 z=s\tau(z)\}.
$$
The first position attaining the minimum in $\lambda(x)=s$ is exactly $Y_s(x)$, since the tilted value there ties the value at 1 and all other values are at least that large. Hence
$$
 \nu_n(\{s\})=\sum_{\substack{z\in\mathcal E_s\\\tau(z)\le n}}
                              M_{n-\tau(z)}^s(z).                     \tag{8}
$$
This finite formula uses the defining strict inequalities and works for irrational $s$ too. Every label in (8) satisfies $z\le 2^{bn}$. For (7), every head other than 1 with $\tau(y)\le n$ likewise has $y\le2^{bn}$. These are finite, exhaustive searches for the slow part of the layer.

Run **node collatz/checks/slopes.js**. At $b=1/8$ it builds (7) and (8) independently from the finite head candidates, verifies equality of every start and its earliest minimizing site, and checks integer threshold comparisons. For $s=\log_2 z/h$ the test $v>2^{si}z$ is exactly $v^h>z^{h+i}$.

| First arrival date | Fixed heads other than 1 | Critical sites | Starts with slope at most $1/8$ | Critical site 27 | Critical site 31 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 12 | 11 | 1,812 | 1 | 51 |
| 88 | 15 | 14 | 18,230 | 1 | 520 |
| 96 | 20 | 17 | 181,902 | 1 | 5,200 |

For these three dates the only critical site through slope $1/14$ is 27. Through slope $1/13$ the sites are 27 and 31. The first contributes exactly $1/(K\cdot27\cdot2^{n-70})$ because only doublings are possible in reverse. In contrast 31 is a unit head at $1/8$ and contributes positive limiting mass at $\log_2(31)/67$ by (4) and (7). Counts of starts alone are not the reciprocal weights in (1).

**Open question.** Is there a bound tending to zero for the left side of (2)? It is enough to prove this along one unbounded subsequence. A calculation on the positive labels alone, even one accurate up to the error in (1), must still account for their total mass.
