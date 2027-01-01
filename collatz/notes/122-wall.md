# A power bound for the normalization and a test for polynomial peaks

1 January 2027 · Separating the tally from the remaining climbs · [Checks](../checks/wall.js) · [Log](../LOG.md)

[Note 121](121-octave.md) counts successes below a ceiling using the upper half of the starting range. Its error estimate on individual landing sites is useful for relative comparisons, but summing it directly can swamp a small shortfall. We estimate the total separately.

**Result.** If the score stays above $1-CX^{-q}$ for some fixed $C,q>0$ at every sufficiently large dyadic ceiling $X$, then every start reaches 1 and all peak heights are bounded by a fixed polynomial in the start. The converse holds, allowing a different exponent. The premise is unproved. This is a stronger target than convergence of every orbit alone.

## 1. A relative error on the missing mass

Keep the notation of Note 121. In particular $T$ includes the halving after an odd step, $M(x)$ is the peak through the first 1 or infinity on failure, $K=\ln(4/3)/2$, and
$$
 B(X)=\frac1{2K}\sum_{\substack{X/2<x\le X\\M(x)\le X}}\frac1x.
$$
Fix $b=1/9$. Let $u(x)$ minimize $2^{bi}T^i x$, taking the earliest tie. Set $Y(x)=T^{u(x)}x$, $A(x)=\max_{i\le u(x)}T^i x$. Let $H_b$ be the possible values of $Y$ and $\mu_b$ their limiting law. Write
$$
 P(X)=\frac1{2K}\sum_{\substack{X/2<x\le X\\A(x)\le X}}\frac1x,\qquad
 D(X)=\sum_{\substack{y\in H_b\\M(y)>X}}\mu_b(y).
$$
The first is finite and directly computable. The second counts all genuine failures and the remaining successful heads with peaks above $X$. For $\eta=1/128$ and any exponent $c$ allowed in Note 121,
$$
 \boxed{\begin{aligned}
 P(X)&=1+O(X^{-\eta}),\\
 1-B(X)&=D(X)+O_c\big(E_c(X)D(X)+X^{-\eta}\big),
 \qquad E_c(X)=e^{-c(\ln\ln X)^2}.
 \end{aligned}}                                                     \tag{1}
$$
These are asymptotic estimates. The constants are not sized to give practical numerical intervals.

To deduce the second line from the first, $P(X)-B(X)$ is exactly $\sum_{M(y)>X}\pi_X(y)$ over heads by Note 121. Through $X^{3/4}$ each unit head has $\pi_X(y)=\mu_b(y)(1+O_c(E_c(X)))$, applying Note 121 (1) with a slightly larger exponent. Multiples of three have only doubling ancestors, at most one in the half-open shell apiece. Their contribution in this range is $O(X^{-1/4})$. For larger heads both distributions have tails $O(X^{-3\delta_b/4})$ by [Note 108](108-slopes.md). The exponent exceeds $\eta$.

## 2. Up to a quarter of the bit length

Use $\theta=\log_2 3$, $\beta=\theta-1$, $\delta_s=1-H_2((1-s)/\theta)$ and $\kappa=\delta_0$. Put $m=\lfloor\log_2 X\rfloor$, $J=\lfloor m/4\rfloor$. Let $P_J$ replace the peak through $u(x)$ in $P$ by the peak through $J$. This comparison uses the walk from [Note 119](119-depth-bias.md) at depth one, with the reciprocal weight on a different interval.

On independent fair bits $B_i$ put $S_i=\sum_{j=1}^i\ln(3^{B_j}/2)$ and $W_n=\max_{0\le i\le n}S_i$ with $S_0=0$. The continuous harmonic weight of $1/2<v\le1$ surviving $ve^{W_J}\le1$ is $(\ln2-W_J)_+$. We have
$$
 P_J(X)=\frac{\mathbb E(\ln2-W_J)_+}{2K}+O(2^J/X).
$$
Indeed each parity word of length $J$ selects one progression of step $2^J$. Along it $T^i x=e^{S_i}(x+c_i)$ for $i\le J$ with $0\le c_i\le\sum_{r<i}2^r/3\le 2^J/3$ by the affine formula. The joint cutoff in $x$ moves by at most this much. Each progression contributes its integral divided by the step, with $O(1/X)$ error by monotonicity and the endpoint shift. Sum over all words.

Splitting off the first bit, $W_{J+1}$ has the law of $(S_1+W'_J)_+$ for an independent copy $W'_J$. Since $\mathbb E S_1=-K$, this gives the exact identity
$$
 \tfrac12\mathbb E(\ln2-W_J)_+=K+\mathbb E W_{J+1}-\mathbb E W_J .
$$
Couple the maxima on one walk. The increase is at most $\ln(3/2)$ and requires $S_{J+1}>0$, of probability $O(2^{-\kappa J})$ by the fair binomial bound. Thus
$$
                 P_J(X)=1+O(2^J/X+2^{-\kappa J}).                   \tag{2}
$$

## 3. The late exits

Write $J_d(v)$ for the number of odd steps among the first $d$ from $v$. We use
$$
 T^d v\le 3^{J_d(v)}\lceil v/2^d\rceil ,
$$
as in Note 121. Whenever $0\le s<1-\theta/2$, a condition $\theta J_d\ge (1-s)d-O(1)$ costs $O(2^{-\delta_s d})$ of a complete parity block. This follows by the exponential binomial bound, with the constant shift absorbed in its prefactor.

If $u(x)\le J$, then $Y(x)\ge x2^{-J}\ge X^{3/4}/2$. The empirical head bound in Note 108 gives shell cost $O(X^{-3\delta_b/4})$. For $u(x)>J$ a disagreement requires an exit $T^t x>X$ with $J<t<u(x)$. For $t\le m$ it implies $\theta J_t(x)>t-1$. Cover the starting range by complete blocks of length $2^t$ at cost $O(X)$ sites, and sum over these dates for $O(2^{-\kappa J})$ normalized weight.

For $t>m$ we modify the cut in Note 119 §4. Use a second tilt
$$
         a=1/2048,\qquad \rho=\frac b{\beta+b}.
$$
Choose $i$ at the earliest minimum of $2^{aj}T^j x$ through date $t$. Put $z=T^i x$, $h=t-i$, $k=\lfloor\log_2 z\rfloor$. Then
$$
 z\le X,\qquad z>2^{bh},\qquad z+1>X(2/3)^h,\qquad z\gg X^\rho .    \tag{3}
$$
The second inequality uses $i\le t<u(x)$ and the strict comparison with $Y(x)\ge1$. The third uses $T(v)+1\le(3/2)(v+1)$. For the fourth, split at $h=(\log_2 X)/(\beta+b)$. The two lower bounds meet there.

**Long suffix, $h\ge\rho m$.** Set $\ell=\min(k,h)\ge\rho m-O(1)$. By the minimizing property at $i$, $T^\ell z\ge 2^{-a\ell}z$. Therefore $\theta J_\ell(z)\ge(1-a)\ell-1$. For given $k,h$ the octave $[2^k,2^{k+1})$ consists of complete $2^\ell$ blocks. The sum of $1/z$ over these candidates is $O(2^{-\delta_a\ell})$.

Here is the cost of lifting a candidate to original starts. The prefix to $z$ is strict for tilt $a$, even though $z$ need not be a permanent head. At fixed $i$ and odd count $j$, set $R=2^i3^{-j}$. Note 108 (5) gives $x\asymp_a Rz$ in an interval of length $O_a(R)$ and $R\ge1$. Thus each such cell contributes $O_a(1/z)$ in reciprocal weight. All of $i,j,k,h$ have $O(1+m)$ possible values since $t<u(x)\le 9\log_2 X$. The resulting bound is
$$
                   O\big((1+m)^4 2^{-\delta_a\rho m}\big).
$$
This use of strict arrivals needs only the elementary product bound. The possibly large constant at the small tilt $a$ is fixed.

**Short suffix, $h<\rho m$.** Now $r=\lfloor(1-\rho)m\rfloor<i$ and $T^r x\ge z$ by the same minimizing property. By (3), $z\gg X2^{-\beta\rho m}$. The upper bound on $T^r x$ gives
$$
       \theta J_r(x)\ge r-\beta\rho m-O(1)=(1-b)r-O(1)
$$
because $\beta\rho=b(1-\rho)$. Count the initial bits of $x$ directly for cost $O(2^{-\delta_b(1-\rho)m})$.

Finally
$$
 \min\{\kappa/4,\ 3\delta_b/4,\ \rho\delta_a,\ (1-\rho)\delta_b\}
                         >1/128.
$$
For a rational check use $\delta_s\ge 2((1-s)/\theta-1/2)^2/\ln2$ by convexity of the binary entropy deficit. The bounds $79/50<\theta<317/200$ and $\ln2<0.69315$ suffice, with $\rho>200/1253$ and $\rho<1/4$. The strict margins absorb the polynomial factors in $m$. This proves the first line of (1).

## 4. Consequence for every individual peak

Let $n_X=\min\{n:M(n)>X\}$. This is finite since $\lfloor X\rfloor+1$ is a candidate. For constants $c_0,C_0>0$ we have
$$
 \frac{c_0}{n_X}-C_0 X^{-\eta}\ \le\ 1-B(X)\
        \le C_0(n_X^{-\delta_b}+X^{-\eta}).                           \tag{4}
$$
For the upper bound, every member in the sum for $D(X)$ is at least $n_X$, so use the head tail.

For the lower bound it suffices to treat $n_X\le X^\eta$ and $X$ sufficiently large, since (1) always gives $1-B(X)\ge-O(X^{-\eta})$. Strip factors of two from $n_X$ and take one odd shortcut step. The resulting $v\le2n_X$ is prime to 3 and still has $M(v)>X$, since a visit to 1 during the stripped part would contradict the choice of $n_X$. Every iterate of $v$ is prime to 3. Its prefix peak through $Y(v)$ is at most $v2^{u(v)}\le v^{10}\le X$ for large $X$. Hence $y=Y(v)\le v$ has $M(y)>X$ and $D(X)\ge\mu_b(y)\gg 1/n_X$. Apply (1).

Suppose $1-B(2^m)\le C2^{-qm}$ eventually for some $q>0$. By (4), $n_{2^m}\gg 2^{m\min(q,\eta)}$. For each $n$ take the first sufficiently large dyadic ceiling for which this lower bound exceeds $n$. Then
$$
                  M(n)\ll n^{1/\min(q,\eta)}.
$$
Conversely, if $M(n)\le Cn^d$ for all starts and fixed $d>0$, then $n_X\gg X^{1/d}$ and (4) gives $|1-B(X)|\ll X^{-\min(\eta,\delta_b/d)}$. This proves the stated equivalence. It also applies to peak heights for the unshortened map since the inserted odd outputs are at most twice the shortcut peak.

## 5. Checks and open estimate

Run **node collatz/checks/wall.js**. The script verifies the exponent comparisons using integer arithmetic and the two logarithm coefficients of the walk identity through length 16. It computes the finite path split independently at eight ceilings. Columns are rounded, and the tilt here differs from the sample in Note 121.

| $X$ | $P_J$ | $P$ | $B$ | Starts counted in $P$ but absent from $B$ | First prefix exits after $m$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4,096 | 1.403560 | 1.023392 | 0.650659 | 300 | 101 |
| 8,192 | 1.403705 | 1.107956 | 1.052382 | 90 | 36 |
| 65,536 | 1.289809 | 1.048237 | 0.992273 | 729 | 561 |
| 262,144 | 1.289859 | 1.036147 | 1.004900 | 1,651 | 1,856 |

All sampled first exits after $m$ and before $u(x)$ fell in the long suffix case. The short suffix bound is analytic and was not exercised by those samples.

The normalization estimate controls an error term. The open problem is a **lower bound on the actual success count**. Even showing $\limsup_m B(2^m)=1$ would suffice for Collatz by Note 121. Proving a power rate would additionally bound all peaks. Nothing here rules out a fixed positive deficit.
