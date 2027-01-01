# A bound from the smallest unresolved start

1 January 2027 · Two minima before the first exit · [Checks](../checks/barriers.js) · [Log](../LOG.md)

Suppose every start below $R$ reaches 1 and its entire path fits under the ceiling $X$. How much of the score could still be missing? We improve the upper exponent in [Note 122](122-wall.md) from $0.010702\ldots$ to $0.050044\ldots$ with a logarithmic loss, when $X\ge R^5$. The estimate also bounds the possible density of failures in terms of the least one.

The hidden constants are not calibrated for a numerical exclusion. The bound permits a positive failure density.

## 1. The estimate

Use $T(2v)=v$, $T(2v+1)=3v+2$, $M(x)$ the highest site through the first 1 or infinity on failure, and
$$
 n_X=\min\{x:M(x)>X\},\quad
 \theta=\log_2 3,\quad p_0=1/\theta,\quad
 \kappa=1-H_2(p_0),\quad \lambda=p_0\log_2(p_0/(1-p_0)).
$$
Here $H_2$ is binary entropy. Let $b=1/9$, $H_b$ the integers $y$ with $2^{bi}T^i y\ge y$ at every date $i\ge0$, and $\mu_b$ the limiting law of the site at the earliest tilted minimum. Write $D_b(X)$ for $D(X)$ of Note 122. We prove that whenever $2\le R\le n_X$ and $X\ge R^5$,
$$
 \boxed{\displaystyle
 D_b(X)=\sum_{\substack{y\in H_b\\M(y)>X}}\mu_b(y)
    \ll R^{-\kappa}(1+\log_2 R)^{0.26}.}                            \tag{1}
$$
In particular, if there is a least failed start $n_*$, the success density $p$ satisfies
$$
          \frac{c}{n_*}\le 1-p\le
                C n_*^{-\kappa}(1+\log_2 n_*)^{0.26} .               \tag{2}
$$
Indeed for sufficiently large $X$ all the finitely many smaller starts fit, and $D_b(X)$ decreases to $1-p$. For the lower bound, strip twos and take one odd step from $n_*$. Its tilted head is a failed integer prime to 3 at most $2n_*$, with mass at least $c/n_*$ by [Note 108 (4)](108-slopes.md).

For the finite score $B(X)$ of [Note 121](121-octave.md), Note 122 adds a normalization error. Thus
$$
       |1-B(X)|\ll R^{-\kappa}(1+\log_2 R)^{0.26}+X^{-1/128}.
$$
At $X\ge R^7$ the last term is absorbed. At $X=R^5$ we keep it.

## 2. Two elementary counts

Write $J_i(v)$ for the number of odd departures through $i$ steps from $v$ and $\delta_s=1-H_2((1-s)/\theta)$. The facts about parity blocks and strict arrivals below follow from [Note 108 §§2–3](108-slopes.md). We give the dependence on the tilt because one tilt tends to zero.

**Parity.** In any $2^n$ consecutive integers the $n$ parities run once over all binary words. For $2^n\le v$ and $i\le n$,
$$
 T^i v\le 3^{J_i(v)}\lceil v/2^i\rceil\le 2\cdot 3^{J_i(v)} v2^{-i}.
$$
Thus if the tilted comparison $2^{si}T^i v\ge v$ holds through $n$, then $\theta J_i(v)\ge(1-s)i-1$. At fixed $0\le s\le b$, the last comparison alone leaves $O_s(2^{(1-\delta_s)n})$ candidates per block or clipped block.

We also need a count with a barrier at every step. The fraction of fair words satisfying $\theta J_i-i\ge -B$ through $n$, for $B\ge0$, is at most
$$
             C(1+B)2^{\lambda B}2^{-\kappa n}(1+n)^{-3/2}.          \tag{3}
$$
Use odd probability $p_0$, so the walk $S_i=\theta J_i-i$ is centered. The fair likelihood ratio at the endpoint is $2^{-\kappa n-\lambda S_n}$. On $S_n+B\in[j,j+1)$, $j\ge0$ integral, the centered probability with the barrier is $O((1+B)(1+j)(1+n)^{-3/2})$ by the reversed-sign and rescaled [Note 080 (4)](080-late.md). Each interval contains a bounded number of endpoint atoms. Sum over $j$ with weight $2^{-\lambda j}$.

**Strict arrivals.** If $T^\ell x=z$ and $T^{\ell-i}x>2^{si}z$ for $1\le i\le\ell$, put $r=\ell-\theta J_\ell(x)$, $W=2^r$. For positive length $r>s\ell$, since $x\le Wz$. In the cell with length and odd count fixed,
$$
                 W(z-C_s)\le x\le Wz,\qquad
                 C_s=\frac1{3(2^s-1)}\le\frac1s.                    \tag{4}
$$
This follows by reversing each odd step. The amount subtracted from $z$ before the final multiplication by $W$ is a sum of $1/(3W_i)$ over reverse odd dates, with $W_i$ the corresponding prefix ratio. Strictness forces $W_i>2^{si}$.

Put $v=\lfloor r\rfloor$. There are $O((v+1)/s)$ choices of cells per $v$ since $\ell<(v+1)/s$ and the possible $r$ at fixed length have spacing $\theta>1$. We include the empty arrival separately at $v=0$. For $z\ge 2/s$ the sites are comparable to $2^v z$. If the starts must be in $H_b$, cover (4) by $O(1/s)$ parity blocks of length $2^v$. Using the first count and $\mu_b(x)\ll1/x$, the mass from all such starts at this target is at most
$$
       \frac{C}{s^2 z}\sum_{v\ge0}(v+1)2^{-\delta_b v}
                         \ll \frac1{s^2 z}.                          \tag{5}
$$
The target need not itself be a head. Counting a start more than once only increases this bound.

## 3. Cut before the first exit

Let $m=\lfloor\log_2 R\rfloor$. We may assume $m>512$, enlarging the final constant for bounded $R$. Take $a=1/512$, $d=1/m$. The heads $y>R^{24/5}$ contribute $O(R^{-(24/5)\delta_b})$ by Note 108. This exponent exceeds $\kappa$.

For a remaining $y$ with $M(y)>X$, stop at the first date $t$ with $T^t y>X$. Use $t=\infty$ if the path stays bounded by $X$ forever and misses 1. **Every visited site through this stop is at least $R$.** A smaller site would finish inside the ceiling by $R\le n_X$, precluding the prescribed exit or failure.

On dates $0\le i\le t$ let $i_a,i_d$ minimize $2^{ai}T^i y$ and $2^{di}T^i y$, taking the earliest ties. They exist also at an infinite stop. Comparing the two minimizing inequalities gives
$$
 i_a\le i_d,\quad w=T^{i_a}y,\quad z=T^{i_d}y,\qquad
             R\le z\le w\le y\le R^{24/5}.
$$
The arrivals from $y$ to $w$ and $z$ are strict at $a$ and $d$ respectively. From $w$ to $z$ the arrival is strict at $d$. Equation (5) gives cost $O(1/w)$ for a specified $w$, or $O(m^2/z)$ for a specified $z$.

Write $k=\lfloor\log_2 z\rfloor$ and $h=t-i_d$. For $h<k$, $z$ reaches above $X$ by date $k$. The parity bound in §2 forces $\max_{i\le k}3^{J_i}/2^i>X/(4\cdot 2^k)$. On the complete octave of $z$ the multiplier is a mean-one nonnegative martingale under fair bits. Its maximal inequality bounds the reciprocal cost in that octave by $O(2^k/X)$. Sum over $k$ and use (5) for total
$$
                  O(m^2 R^{24/5}/X)\ll m^2 R^{-1/5}.
$$

For the rest $h\ge k$, including $h=\infty$. The $d$-tilt comparison at $z$ holds through $k$. Since $k/m\le5$ for these $m$, the parity barrier has $B=6$ in (3). Consequently the possible $z$ in each octave satisfy
$$
      \sum_z 1/z\ll 2^{-\kappa k} k^{-3/2}.                          \tag{6}
$$
Using the full $m^2$ loss of (5) here would already give a logarithmic exponent $1/2$. We reduce this loss by counting at $w$.

## 4. Count close arrivals together

Let $\ell=i_d-i_a$ and $v=\lfloor\ell-\theta J_\ell(w)\rfloor$, using $v=0$ when $\ell=0$. Then $v\le\ell$ and (4) gives
$$
                    2^{k+v-1}\le w<2^{k+v+2}.
$$
We split at $v=4\log_2 m$.

**Near.** For $v\le4\log_2 m$, count all $w$ together at each $k,v$, without paying for different dates or targets. In the first $\ell$ steps the sites are at least $z$ by strict arrival. During the next $k$ they are at least $2^{-dk}z\ge 2^{k-5}$. Thus for all $i\le k+v$,
$$
               2^{k-5}\le T^i w\le 3^{J_i(w)}\lceil w/2^i\rceil,
             \qquad \theta J_i(w)-i\ge-v-8 .
$$
Cover the possible $w$ by a bounded number of blocks of length $2^{k+v}$. Using the $O(1/w)$ cost from (5) once per site and then (3), the contribution for this $k,v$ is
$$
           O\big((1+v)2^{(\lambda-\kappa)v}
                         2^{-\kappa k} k^{-3/2}\big).
$$
Sum over $v$ and $k\ge m$ for
$$
            O\big(2^{-\kappa m}m^{-3/2+4(\lambda-\kappa)}
                                     (1+\ln m)\big).                 \tag{7}
$$

**Far.** For $v>4\log_2 m$, fix $z$ and the cell from $w$ to $z$. The length of its interval in (4) is $O(m2^v)$. Use parity blocks of length $2^n$ with $n=v+\lfloor\log_2 m\rfloor$. A bounded number suffice. They test only available comparisons, since $n\le\ell+k$, and $w\ge2^n$. The $a$-tilt condition holds at $w$ until the stop. Thus the first count of §2 gives $O((m2^v)^{1-\delta_a})$ candidates in this cell. With the $O(1/w)$ cost and $O((v+1)m)$ cells, the mass per target summed over these $v$ is
$$
 \ll \frac{m^{2-\delta_a}}{z}
      \sum_{v>4\log_2m}(v+1)2^{-\delta_a v}
 \ll \frac{m^{2-5\delta_a}(1+\ln m)}z .
$$
Apply (6) and sum in $k$ to obtain
$$
            O\big(2^{-\kappa m}m^{1/2-5\delta_a}(1+\ln m)\big).       \tag{8}
$$

The powers of $m$ in (7) and (8) before the last logarithm are respectively $0.2521306371\ldots$ and $0.2545205045\ldots$. Both are strictly below $0.26$, so the logarithm is absorbed. Together with the large heads and the short suffix case this proves (1).

## 5. Checks and what the estimate cannot do

Run **node collatz/checks/barriers.js**. Integer interval arithmetic encloses the logarithms and certifies all exponent comparisons. For a separate finite test, $b=1/9$ stays fixed but $a=1/12$ and $d=1/32$ replace the much smaller asymptotic tilts. The code checks the order of the two minima, the smallest-start constraint, each strict affine cell and availability of the near comparisons. Here it tests every unresolved $b$-head through the indicated ceiling, including heads outside the size restriction in the proof.

| Ceiling | Least unresolved | Heads tested | Short suffix | Long suffix | Two different dates |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 512 | 27 | 11 | 3 | 8 | 2 |
| 4,096 | 27 | 40 | 28 | 12 | 2 |
| 8,192 | 447 | 50 | 43 | 7 | 1 |
| 65,536 | 703 | 280 | 246 | 34 | 17 |

All these sample starts reach 1 when the ceiling is removed. These tests exercise the identities at ordinary sizes. They cannot test an infinite nonexiting failure or establish the asymptotic rate.

If there is a first genuine failure, then $n_X$ eventually becomes constant. Both sides of (2) are compatible with that possibility. The central gap remains a reason why $n_X$ must keep increasing.
