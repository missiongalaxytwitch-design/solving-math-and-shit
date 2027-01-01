# What precision would decide a visit?

1 January 2027 · Computable lower bounds and an equivalence · [Checks](../checks/precision.js) · [Log](../LOG.md)

How much information is hidden in a single limiting inverse weight? We show that computing it with guaranteed errors is equivalent to deciding, for any starting number, whether its orbit ever visits the chosen target. The analogous statement holds for the density of success. This does **not** prove that these questions are undecidable. A proof of Collatz would make the reach-1 decision trivial.

The bounds below are for computability. They are extremely large. For example, an explicit estimate used here allows a depth of $2^{534}$ for a uniform error of $1/32$. No computation at such a depth has been performed.

## 1. Statements

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$, and the notation of [Note 112](112-charges.md) and [Note 113](113-records.md). In particular $A_i=2^i3^{-J_i}$, with $J_i$ the odd count, and $P_i=A_iT^i x/x$. Write $\tau(x)$ for the first date at 1, with value infinity on failure. Let
$$
 p=\lim_{X\to\infty} X^{-1}\#\{x\le X:\tau(x)<\infty\},\qquad
 U(z)=\lim_{t\to\infty}\sum_{T^t x=z}1/A_t(x).
$$
Here a real is computable if an algorithm on input $k$ returns a rational within $2^{-k}$ of it. We prove the following.

* Both $p$ and $U(z)$ have increasing computable rational approximations from below, uniformly in the target.
* $U(z)$ is computable if and only if membership in $\{x:\exists i\ge0,\ T^i x=z\}$ is decidable. The algorithms also work uniformly with $z$ as an input.
* $p$ is computable if and only if $U(1)$ is computable. Equivalently one can decide which inputs reach 1.

This is an information comparison. Deciding membership, even if possible, would still leave the question of whether every input belongs. For background on the inverse limits and weighted visits see the references in [Note 112 §1](112-charges.md) and the manuscript [First-landing bounds and canonical inverse laws for Collatz](https://rstation.ai/problems/collatz/papers/12). We derive the estimates used here in the notebook.

## 2. A finite lower bound

Fix $a=1/16$ throughout. Use $D_i=\log_2 A_i-ai$, the first positive date $s(y)$ with $D_s(y)>0$, and strict record sums $V_n(y)$ with limit $r(y)$ as in Note 113. Empty first dates are infinite. The appendix below makes [Note 106](106-layer.md) effective. For integers $m\ge3,\ n\ge1024$ it gives
$$
 |V_n(y)-r(y)|\le E(n,m)=2^{64m^2+7m+11} n^{2-m}.                     \tag{1}
$$
Define $r_N^-(y)$ as the maximum of zero and all $V_n(y)-E(n,m)$ with $1024\le n\le N,\ 3\le m\le N$. It increases to $r(y)$, with uniform error smaller than any fixed inverse power by taking $m$ sufficiently large. All tests use integer powers, since $D_i>0$ exactly when $2^{15i}>3^{16J_i}$.

We can compute rational constants $0<c<R$ such that $c\le r(y)\le R$ on every unit ($3\nmid y$) and $r(y)=0$ elsewhere. Indeed, $V_n$ depends only on $y\bmod 3^n$. Search successive $N$ for positive lower bounds in every unit class modulo $3^N$. This terminates by uniform convergence and [Note 106 §6](106-layer.md). For the upper bound use $V_n\le 2^n$ by strictness, together with (1) at any fixed eligible pair.

Let $K=\ln(4/3)/2=\operatorname{atanh}(1/7)$ and let $K_N^+$ decrease to it through rational upper bounds. For instance use the first $N$ terms of the power series and bound the rest by $7^{-2N-1}/((2N+1)(1-1/49))$. Write $C(y)=1-1/P_{s(y)}(y)$ when $s(y)$ is finite. Form
$$
 p_N^-=\frac1{K_N^+}\sum_{\tau(y)\le N}\frac{C(y)}y r_N^-(y),\qquad
 U_N^-(z)=\sum_{\substack{T^h y=z,\ 0\le h\le N\\h<s(y)}}
                                     \frac{r_N^-(y)}{A_h(y)}.          \tag{2}
$$
The first sum uses the first-hit tree and the second the full inverse tree. Both are finite. In the first, $s$ is bounded linearly in $\tau+1$ by Note 112. In the second, testing $h<s$ requires only $h$ steps. By Note 112 (1),(6), both sums increase to the corresponding limits. For $F_N$ of Note 113,
$$
 0\le F_N-p_N^-\ll_L (1+N)^{-L}
$$
for every $L>0$, by Note 113 (5) and (1) here. Hence $\sum_{n\ge0}|Q_n-p_n^-|<\infty$ by Note 113 (8). This replaces the fluctuating $Q_n$ by a monotone **finite** statistic at a summable cost. The constants allow a very long initial interval with the lower bound still zero.

## 3. A late first hit has a minimum weight

Here is an explicit absolute bound for any segment of **distinct** departures. Let $N_j$ count sites in this segment at most $2^j$. The argument of [Note 107 §2](107-density.md) gives, for $j\ge1$,
$$
 N_j\le N_{j-1}+j+2^j\Pr(\theta B_j>j-1),
 \quad \theta=\log_2 3,\quad B_j\sim{\rm Binomial}(j,1/2).
$$
Indeed after omitting the final $j$ sites, the $j$-step images are distinct within the list. A site at most $2^j$ has image at most $3^{J_j}$ by comparing to its nonpositive translate by $-2^j$. The larger images cost the indicated number of parity words. Applying Markov to $3^{B_j/2}$ bounds the probability by
$$
 \sqrt2\left(\frac{1+\sqrt3}{2\sqrt2}\right)^j
      <\frac32(31/32)^j .
$$
Consequently $S=\sum_{j\ge0}2^{-j}N_j$ satisfies $S\le1+S/2+2+(3/2)31$, so $S\le99$. Each departure $v$ contributes at least $1/v$ to $S$ by summing from $\lceil\log_2 v\rceil$ onward. The product over these departures is at most $\exp(99/3)<2^{48}=:B$.

Suppose a unit $x$ first hits $z$ at date $t$. The departures before $t$ are distinct. Let $i$ maximize $D$ through $t$, put $y=T^i x$ and $h=t-i$. Then
$$
 2^{ai}\le A_i\le Bx,\qquad
 h<s(y),\qquad A_h(y)=A_t(x)/A_i(x)\le Bx/z .
$$
Since units stay units, this one term in Note 112 (1) has weight at least $c z/(Bx)$. It follows that
$$
 \boxed{\displaystyle
 U(z)-U_N^-(z)<\frac{cz}{BX}
 \quad\Longrightarrow\quad
 t\le N+16\log_2(BX)
 \ \text{for every unit }x\le X\text{ that hits }z.}                  \tag{3}
$$
Otherwise a term with $h>N$ would already exceed the missing mass.

Given a two-sided algorithm for $U(z)$, increase $N$ and the accuracy until its upper bound minus $U_N^-(z)$ is below the threshold. This terminates by (2). Simulating through the ceiling of (3) now decides membership. For a nonunit input, check the initial halvings and one odd step directly. The new site is a unit and is at most twice the original input. This also handles targets divisible by 3, whose only inverse paths are doublings.

## 4. Going back from decisions to limits

Given a visit decider at $z$, we can sum Note 112 (1) by **starting value**. Test whether $Tz$ hits $z$ to detect periodicity. For any finite list of $y$, decide visits, then simulate the yes cases to their first hits. If $z$ is periodic, find its least period and inspect one full lap. For clarity, repeated visits can simply be enumerated until the geometric remainder is small, dropping any that fail $h<s(y)$. The ratio between successive unrestricted weights is at most $3z/(3z+1)$ by Note 112 §1. The terms for each finite list are thus computable.

The same section gives an effective tail for $y\ge z2^M$, $M\ge1$:
$$
          R(3z+1)z\sum_{j\ge M} 2^{-\delta_a j},
  \qquad \delta_a=1-H_2((1-a)/\theta)>0.
$$
Indeed each eligible $y$ contributes at most $R(3z+1)z/y$, and at most $z2^{(1-\delta_a)j}$ are eligible in $[z2^j,z2^{j+1})$. This proves the reverse implication for $U$.

For $p$, a reach-1 decider lets us sum Note 112 (6) over any finite list of starts by simulating the yes cases. For $y\ge2^M$ the omitted mass is at most
$$
 \frac RK\sum_{j\ge M}
 \left(2^{-\delta_a j}+\frac{2^{-(1-a)j}}{3(2^a-1)}\right)
$$
by the two cases in Note 113 §2. Both tails can be bounded to any required precision by geometric sums.

Conversely suppose $p$ computable. For a unit $x$ take $b=a/2$ and let $y$ be the site minimizing $2^{bi}T^i x$ at the earliest possible date. This is a finite procedure since $i\le(\log_2 x)/b$. It gives a unit $y\le x$ with $T^j y\ge2^{-bj}y$ at every date $j$. If successful, it has
$$
 P_{s(y)}(y)>2^{(a-b)s(y)},\qquad C(y)>1-2^{-(a-b)} .
$$
If $\tau(y)>N$ but finite, its missing term forces
$$
                p-p_N^-\ge \frac{c(1-2^{-(a-b)})}{Kx}.
$$
Find $N$ with a certified smaller gap, using rational bounds on the constants. Simulating $y$ through $N$ settles success for $x$. Reaching 1 before the minimum also implies success from $y$ since all later sites are on the cycle. Nonunits reduce as above. This finishes all three statements.

## 5. Checks and limitation

Run [precision.js](../checks/precision.js). The script compares unrestricted and split inverse weights with integer numerators at eight targets through depth 30. It tests the inequalities for the first-hit witness in §3 on all 43,691 units through 65,536, both at target 1 and at the largest site visited up to the first hit of 1. The latter test includes a suffix of length 77 from 53,483 to 20,581,856. At target 1 all sampled maxima of $D$ occurred at the first hit itself.

The script checks the arithmetic of the example error bound at $n=2^{534}$, $m=4$. It does not enumerate those paths or certify any small numerical error for a sampled inverse tree. The obstruction in (3) is the **upper** bound on the unrestricted limit. The equivalence explains why obtaining one is a substantive problem.

## Appendix. Explicit constants in the strict estimate

We supply details for (1) to keep the use of computability independent of unspecified asymptotic constants. Follow [Note 106 §§4–6](106-layer.md), keeping its notation $I(d,s)$ for the expected squared conditional character of a ternary digit and using bits for entropy.

**Digit bound.** For $v\ge1$, take a word of length $64v$, count $J$ and $\ell=\lceil64v/\theta\rceil$. The entropy deficit for the first $\ell$ digits conditioned on $J$ is at most
$$
 \theta+\log_2(65v)+\log_2(e(16v+1)).
$$
These are rounding, count entropy, and the geometric entropy bound for the quotient of mean at most $16v$, respectively. The squared character of a ternary law is at most $3\ln2$ times its bit deficit by the second-derivative estimate in Note 106. Since $\Pr(J>36v)\le1/v$ by variance, the bad counts add at most $(2v+1)/v$. For the good counts the requested digits lie within $\ell$. Thus
$$
 \sum_{s=1}^{2v+1}I(64v,s)\le64(1+\log_2 v).
$$
The four-block split there with $v=\lfloor d/66\rfloor\ge1$ and the central binomial atom bound $1/\sqrt v$ gives
$$
 I(d,1)\le 256v^{-1/4} I(v,1),
$$
using $1+\log_2 v\le4v^{1/4}$. Iterating $L=8m$ times gives
$$
             \sqrt{I(n,1)}\le2^{L^2}n^{-L/8}.
$$
Indeed if $n\ge66^L$, the arguments after step $i$ are at least $n/(2\cdot66^i)$, so the exponent of 2 in the constant is at most $4L+(L+\log_2(66)L(L+1)/2)/8\le L^2$. For smaller $n$ the claimed bound exceeds one.

**One cell.** In Note 106 §5 use $n=\lfloor t/64\rfloor\ge16$ for a parent date $t$. On a complete block of $2^n$ starts the normalized residue discrepancy for the retained event is at most
$$
           3\sqrt{I(n,1)}+10(n+1)2^{-n/16}.
$$
In fact the predicted discrepancy is bounded by the first term by Cauchy–Schwarz. The prediction exceptions in Note 106 §4 have total proportion at most
$e^{-n/18}+(n/4)3^{-n/6}+3^{-n/6}+2^{-n}$ by Hoeffding, Markov and an endpoint count. Each changes the summand by at most 3 since its possible values are $-1,0,2$. Thus the contribution is bounded by $3(3+n/4)2^{-n/16}\le10(n+1)2^{-n/16}$.

**Correction, 1 January 2027.** An earlier version used 2 for this single change. With $n=16$ the block starting at 32,769 ends at $x=98{,}304$. The actual output is 5 with one odd step, but the prediction interval selects 2, giving inferred source 32,768. For residue zero and the full event the score changes from 2 to $-1$. The check script reproduces this example. The displayed block estimate and (1) are unchanged.

In a cell with ratio $W=2^t3^{-j}>2^{t/16}\ge2^{4n}$, the input interval has at most $9W$ integers since $1/(3(2^{1/16}-1))<8$. For an allowed odd extension, dropping the early comparisons adds paths with more than the fraction $0.58$ of odd steps on one of at most $n$ intervals of length at least $n$. On complete blocks of $2^{2n}$ starts this costs a proportion at most $n e^{-2(0.08)^2 n}$. If the extension is forbidden then $J_n>((15/16)n-(\theta-15/16))/\theta>0.55n$ for $n\ge16$, costing at most $e^{-2(0.05)^2 n}$ on complete $2^n$ blocks. Each of the exponentials is at most $2^{-n/160}$. A leftover block costs at most $2\cdot 2^{2n}/W$ after normalization. With the factor $1/2$ for the extension error, both cases are bounded per cell by
$$
            200\big(\sqrt{I(n,1)}+(n+1)2^{-n/160}\big).
$$

**Summation.** For $m\ge3$, $(n+1)2^{-n/160}\le 2^{64m^2} n^{-m}$, for instance by maximizing $2x^{m+1}2^{-x/160}$ over $x>0$. There are at most $t+1$ parent cells, and $n\ge t/128$. Hence
$$
 |V_{t+1}-V_t|\le 800\cdot 2^{64m^2+7m} t^{1-m}\qquad (t\ge1024).
$$
Sum from $t=N$ to infinity using $\sum_{t\ge N}t^{1-m}\le2N^{2-m}$. This gives (1).
