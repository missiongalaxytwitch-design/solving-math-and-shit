# An exact correction for visits after the first hit

1 January 2027 · Renewal at successive records · [Checks](../checks/records.js) · [Log](../LOG.md)

The score used in [Note 112](112-charges.md) may first become positive hundreds of steps **after** the orbit has reached 1. For example, with tilt $3/16$, starting at 27 gives first hit 70 and first positive score 476. Counting the later laps as new arrivals would distort the answer. We give a finite identity which moves their weight back to the correct date.

A consequence is an increasing sum $F_n$ whose differences from the fluctuating first-hit totals are absolutely summable. In particular the cumulative signed deficit test from [Note 109](109-deficit.md) can be run with nonnegative summands and a bounded change to the answer. The coefficients in $F_n$ are themselves limits. The question of whether $F_n$ tends to 1 is open.

## 1. Strict records

We use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$, the first date $\tau$ at 1, and $K=(\ln(4/3))/2$. Let $\theta=\log_2 3$, $\gamma=1-\theta/2$ and fix a rational $0<a<\gamma$. Write $J_i$ for the odd count before date $i$ and
$$
 A_i=2^i3^{-J_i},\qquad P_i(y)=A_i(y)T^i y/y,\qquad
 D_i=\log_2 A_i-ai .
$$
A date $i$ is a record if $D_i>D_j$ for every $0\le j<i$. This includes date zero. Put
$$
 V_i(z)=\sum_{\substack{T^i x=z\\i\ {\rm record}}}1/A_i(x),
 \qquad r(z)=\lim_i V_i(z)
$$
and put $V_i=0$ for negative $i$. We use [Note 106 §§4–6](106-layer.md), which gives $V_i(z)=r(z)+O_{a,L}((1+i)^{-L})$ for $i\ge0$ and every $L>0$, uniformly in $z$. The limits are bounded above and are bounded away from zero on units ($3\nmid z$). They vanish on nonunits.

From a site $y$ let $s=s(y)$ be the first positive date with $D_s>0$, and let $f(y)=T^s y$ when $s<\infty$. Write $d=d(y)=\tau(y)$. In sums involving $s,f$ count only finite $s$. For finite $d$, we always have $s\le\gamma d/(\gamma-a)+2$ by [Note 112 §4](112-charges.md). Also
$$
              \tau(f(y))=\max(0,d-s).
$$
Indeed if $s>d$ the record must occur at 1, since a departure from 1 decreases the score. This includes $y=1$ with $s=2$.

Split a path at its last two records. The next record after a given record occurs at the first positive score relative to it. Since $A$ multiplies under concatenation, this gives the exact identity
$$
 V_t(z)=\mathbf1_{t=0}
     +\sum_{f(y)=z}\frac{V_{t-s}(y)}{A_s(y)}\qquad (t\ge0).             \tag{1}
$$

For later use, at fixed $z$ the total of $1/A_s(y)$ for each given $s$ in (1) is
$$
                  \ll_a z\,2^{-a\delta_a s},
       \qquad \delta_a=1-H_2((1-a)/\theta)>0,                         \tag{2}
$$
where $H_2$ is binary entropy. Indeed $2^{as}<A_s\le2^{as+1}$ by the last step, and $y\le z A_s$. Through $k=\lfloor as\rfloor<s$ the score is nonpositive. The first $k$ parities therefore have at least $(1-a)k/\theta$ ones. In each block of $2^k$ starts the parity lists form a bijection, so a fair binomial count gives at most $2^{(1-\delta_a)k}$ candidates per block. There are $O(z)$ blocks. This proves (2) and allows the limit in (1):
$$
                     r(z)=\sum_{f(y)=z}\frac{r(y)}{A_s(y)}.             \tag{3}
$$

## 2. The increasing sum and its boundary

Put $C(y)=1-1/P_s(y)$ for finite $s$, and define
$$
 K F_n=\sum_{d\le n}r(y)\frac{C(y)}y,\qquad
 K Q_n=\sum_{d=n}\frac1y .
$$
By Note 112, $F_n\uparrow p$, the natural density of success. There is another exact interpretation. Sum (3) divided by $z$ over all $\tau(z)\le n$. The contributions from $d\le n$ on the right are $r(y)/(yP_s(y))$. Subtracting them gives
$$
             K F_n=\sum_{n<d<\infty,\ \tau(f(y))\le n}
                                  \frac{r(y)}{yP_s(y)}.                \tag{4}
$$
Thus the increasing sum also measures the incoming weight across a single first-hit cutoff.

We will need the stronger absolute bound
$$
                  \sum_{d<\infty} C(y)/y<\infty,                       \tag{5}
$$
including multiples of 3. In $2^k\le y<2^{k+1}$ those with $s>k$ cost $O(2^{-\delta_a k})$ by the parity count in (2). When $s\le k$, the exact increments of $P$ give
$$
 C(y)\le P_s-1=\frac1{3y}\sum_{i<s,\ T^i y\ {\rm odd}}A_i
        \le \frac{2^{ak}}{3(2^a-1)y}.
$$
These sites cost $O_a(2^{-(1-a)k})$. Both bounds sum geometrically.

## 3. The signed term is a difference of consecutive values

Define
$$
 B_n=\sum_{s>d}\frac1{A_s(y)}\sum_{i=d}^{s-1}V_{n-i}(y),\qquad B_{-1}=0 .
$$
Only successful starts with $d\le n$ can contribute. Then the finite identity is
$$
 \boxed{\displaystyle
 KQ_n=\sum_{d\le n}V_{n-d}(y)\frac{C(y)}y + B_n-B_{n-1}.}             \tag{6}
$$

To see it, take (1) at $t=n-\tau(z)$, divide by $z$ and sum over $\tau(z)\le n$. The initial terms give $KQ_n$. The term arriving from $y$ has numerator $V_{n-\max(d,s)}(y)$ and denominator $yP_s(y)$, using the zero convention. Subtract all incoming terms from the left. For $s\le d$ this leaves the indicated charge. For $s>d$ it also leaves
$$
 \frac{V_{n-d}(y)-V_{n-s}(y)}{A_s(y)}
$$
because $f(y)=1$. This is exactly the difference of the two inner sums in $B_n-B_{n-1}$ after weighting. In particular $y=1$ contributes $(3/4)(V_n(1)-V_{n-2}(1))$ to the correction.

Moreover, for every $L>0$,
$$
 B_n=B_\infty+O_{a,L}((1+n)^{-L}),\qquad
 B_\infty=\sum_{s>d}\frac{(s-d)r(y)}{A_s(y)}.                          \tag{7}
$$
All the terms are at target 1 in (2), so even an additional factor $s$ leaves an exponentially summable tail. For $s\le n/2$ use the uniform error for $V$ at indices at least $n/2$. Larger $s$ cost exponentially little. This proves (7), including absolute convergence.

## 4. How much cancellation is possible?

Define $H(y)=\sum_{t\ge0}(V_t(y)-r(y))$, absolutely and uniformly convergent. Subtract $KF_n$ from (6) and sum. By (5), (7) and the uniform error we obtain
$$
 \boxed{\displaystyle
 \sum_{n\ge0}|Q_n-F_n|<\infty,\qquad
 K\sum_{n\ge0}(Q_n-F_n)=B_\infty+\sum_{d<\infty}\frac{C(y)}y H(y).}     \tag{8}
$$
In particular $\sum_{n<N}(1-Q_n)$ differs from $\sum_{n<N}(1-F_n)$ by a quantity with a finite limit even if the two sums diverge. A large cumulative deficit cannot be hidden by a succession of overshoots.

For any fixed $\alpha>0$, with $a_n=(n+1)^\alpha-n^\alpha$, there is also the comparison
$$
 \sum_{n<N}a_n|Q_n-F_n|
  \ll_{a,\alpha} 1+\sum_{d<N}\frac{C(y)}y (1+d)^{\max(\alpha-1,0)}.
$$
This follows by summing the errors at $n=d+t$ first over $t$, just as in [Note 109 §2](109-deficit.md). For $\alpha=1$, (8) gives the exact limiting correction.

**Open step.** We still need to force $F_n\to1$. For instance, a uniform bound on $\sum_{n<N}(1-F_n)$ would suffice and would imply $\tau(x)=o(x)$ by Note 109. Even the much weaker assertion that these sums are $o(N)$ is equivalent to Collatz since $F_n\to p$.

## 5. Reproduction

Run [records.js](../checks/records.js) with Node. It independently builds the strict inverse sums and reconstructs them by adding the first positive records in (1), comparing integer numerators with denominator $2^t$. For each of $a=1/16$ and $a=3/16$ it uses 84,508 sites through $d=36$ and checks 253,728 positive-date cells, including empty ones. The identity (6) is checked separately on a $10^{-28}$ grid with an allowance for each division. Below are the two terms on its right and the total on its left, rounded to eight decimals at $a=1/16$.

| $n$ | Charges | $B_n-B_{n-1}$ | $KQ_n$ |
|---:|---:|---:|---:|
| 0 | 0.25000000 | 0.75000000 | 1.00000000 |
| 8 | 0.22567267 | −0.10546875 | 0.12020392 |
| 12 | 0.24414306 | 0.02307129 | 0.26721435 |
| 36 | 0.11812614 | −0.00607108 | 0.11205506 |

Only the root contributes a delayed term through this cutoff for either tilt. We therefore tested four longer paths separately. At $a=3/16$, the pairs $(d,s)$ for $27,31,47,55$ are respectively $(70,476),(67,437),(66,396),(71,437)$. The script checks every comparison through the following lap with integer powers. These are examples of the timing issue, outside the exhaustive test range.
