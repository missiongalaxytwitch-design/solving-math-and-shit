# How many paths are still distinct after a specified time?

1 January 2027 · Working proof · [Rational and trajectory checks](../checks/image-times.py) · [Log](../LOG.md)

Consider any interval of $2^m$ consecutive positive starts, however far out. Run all paths for $h$ shortcut steps and record their positions together with how many odd steps they have taken. Equal records stay equal forever. How many different records can still be present?

For $h=m$ we recover the exact exponential rate from [Note 059](059-signatures.md) uniformly over all intervals. For later dates we give an elementary sequence of upper bounds at **specified** times. The lower bound has a stronger form. The image actually contains every integer prime to three in a shorter interval, with a single common odd count.

**Comparison.** The [Plasma manuscript, Distinct images](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p05_non_reaching_orbits/sparse_values.tex#L1054-L1072) gives the stronger eventual exponent $0.9082961851\ldots+\epsilon$ after $km$ steps for a sufficiently large unspecified $k$. Its statement gives no general effective choice of $k$ or onset. We do not assume that theorem here. Our upper argument uses only parity words and ordinary probability estimates. Our lower argument uses the uniform inverse theorem discussed in [Note 171](171-arrival-window.md). We make no priority or formal verification claim.

## 1. Bounds with a clock

Use $T(2v)=v$, $T(2v+1)=3v+2$, let $J_h$ count odd departures, and write

$$
       Z_h(I)=\#\{(T^h x,J_h(x)):x\in I\}.
$$

All logarithms are binary. Let $H(p)=-p\log p-(1-p)\log(1-p)$ and set

$$
 \theta=\log 3,\quad d=H(1/\theta)=0.9499555271\ldots,\quad
 s_0=1,\qquad u_0=0 .
$$

At step $i\ge1$ take the unique $p_i\in(1/2,1/\theta)$ solving

$$
 H(p_i)=s_{i-1}\theta p_i,\qquad
 s_i=H(p_i),\qquad u_i=1+\theta p_i u_{i-1},\qquad e_i=s_i-d .
$$

Indeed $H$ decreases on this interval, the right side increases, and the inequalities at the endpoints are opposite as long as $d<s_{i-1}\le1$. Thus $d<s_i<s_{i-1}$.

**Upper bound.** With an absolute implied constant independent of $i,m,h,I$, for $i\ge1$,

$$
       \boxed{\displaystyle h\ge u_i m
        \quad\Longrightarrow\quad
            Z_h(I)\ll \frac{(1+e_i m)2^{s_i m}}{(1+m)^{3/2}}.}     \tag{1}
$$

The following entries are rounded **up**. Use the ceiling of the time column times $m$.

| Round | Sufficient time divided by $m$, before integer rounding | Exponent at most |
|---:|---:|---:|
| 1 | 1 | 0.965384442 |
| 2 | 1.989287593 | 0.955042850 |
| 3 | 2.982253671 | 0.951665915 |
| 4 | 3.978707200 | 0.950534202 |
| 6 | 5.976427208 | 0.950022093 |
| 8 | 7.976040978 | 0.949963195 |

Let $\lambda=\log(1/(\theta-1))/\theta$ and $b=1+d/\lambda=2.94632\ldots$. Taking $i=\max(1,\lceil\log_b(m+1)\rceil)$ gives

$$
                   Z_{im}(I)\ll 2^{dm}/(1+m)^{3/2}.                \tag{2}
$$

**Lower bound.** Put $\delta_*=1-s_1=0.0346155582\ldots$. For each $\epsilon>0$ we have

$$
                     Z_h(I)\gg_\epsilon 2^{m-(\delta_*+\epsilon)h}. \tag{3}
$$

In particular at $h=m$ the logarithm divided by $m$ tends to $s_1$ uniformly in the translate. At $h=2m$ the lower exponential rate is at least $0.93076888$ and the upper rate is at most $0.95504285$. The lower rate already rules out using $k=2$ in the manuscript result at exponent $0.91$.

## 2. Two elementary preparations

Set $\delta_i=1-\theta p_i$. The function $F(v)=H((1-v)/\theta)-d$ is strictly concave and increasing on $[0,\delta_1]$. Its derivative is positive there and $F'(0)=\lambda$. Thus $e_i=F(\delta_i)\asymp\delta_i$ and $e_i\le\lambda\delta_i$. With $e_0=1-d$,

$$
       \frac{e_i}{e_{i-1}}
       =\frac{(1-\delta_i)e_i}{e_i+d\delta_i}\le 1/b.
$$

This ratio is also bounded away from zero. Since $u_i\le i$, equation (1) gives (2).

The second preparation is a walk estimate. Let $S_n$ be a sum of independent centered Bernoulli increments with common parameter $p\in[p_1,1/\theta]$, or their negatives. For fixed $c\ge0$, $a,v\ge0$, put $g(t)=a+c\log(1+t)+vt$. Then

$$
   P_n:=\Pr(S_t\ge-g(t)\text{ for }1\le t\le n)
                \ll_c (1+a)((1+n)^{-1/2}+v).                     \tag{4}
$$

Here is a short proof extending the log boundary estimate of [Note 059 §3](059-signatures.md). Stop at the first violation or time $n$. The centered stopped sum has expectation zero, by conditioning each bounded increment on the preceding ones. The gap $S_t+g(t)$ at a violation is at least $-1$. Thus on survival the expected gap, with its indicator included, is at most

$$
            L_n=1+a+\sum_{t=1}^n(g(t)-g(t-1))P_{t-1}.
$$

This bounds the probability of a gap at least $\xi\sqrt n$ by $L_n/(\xi\sqrt n)$. For the smaller gaps condition at $\lfloor n/2\rfloor$ and ignore the later barrier. The remaining binomial sum has largest atom $O(n^{-1/2})$ uniformly in $p$, by Stirling's bounds. Hence

$$
          P_n\le L_n/(\xi\sqrt n)
                 +C(\xi+n^{-1/2})P_{\lfloor n/2\rfloor}.
$$

Take $\xi$ so small that $2C\xi<1/4$. For large $n$, induction using monotonicity of $L_n$ gives $P_n\le C' L_n/\sqrt{1+n}$, increasing $C'$ to cover the bounded initial range. Substitution in the recursion for $L_n$ yields

$$
 L_n\le (1+a)\exp\left(C'\sum_{t=1}^n
                  \frac{g(t)-g(t-1)}{\sqrt t}\right)
       \le(1+a)\exp(O_c(1+v\sqrt n)).
$$

This proves (4) when $v\sqrt n\le1$. Otherwise stop testing at $\lfloor v^{-2}\rfloor$, which gives the claimed $v$ term.

## 3. Restarting on a smaller interval

For the first round a complete interval of $2^m$ integers splits between at most two aligned blocks $2^m n+[0,2^m)$. In one such block the signature $(j,z)$ on a low residue gives $(j,3^j n+z)$ on the lift (writing the count first). Hence $Z_m(I)\le2R_m$ in the notation of Note 059. Its elementary upper bound is

$$
                  R_m\ll 2^{s_1m}(1+m)^{-1.06861}.
$$

Indeed the equation for $p_1$ gives $p_1=1/\kappa$ for the constant of Note 171. This is more than needed to start (1), since $e_1>0$ is fixed. Later counts cannot increase, since a pair determines its next pair.

Suppose (1) holds at $i-1$ with constant $K$, and put $p=p_i$, $\delta=\delta_i$, $s=s_i$. For $1\le t\le m$ set $j=J_t(x)$ and $r=t-\theta j$. Restart a path at the first time

$$
              r\ge\delta m+A+4\log(1+\min(t,m-t))                 \tag{5}
$$

with $A\ge3$ a large fixed constant. Group restarts by $(t,j)$. For this group the possible new sites lie in an interval of $2^{m'}$ consecutive positive integers with

$$
                         m'=\lceil m-r\rceil+1 .
$$

In fact $T^t x=2^{-r}(x+B)$ with $0\le B<2^t$, by adding $2^{l-1}/3^{J_l}$ at each odd departure numbered $l$ from 1. The range has length strictly less than $2^{m-r+1}$, even for an interval translated arbitrarily far. Here $m'\ge1$ and $m'\le m-r+2\le(1-\delta)m$. The remaining time is at least

$$
              h-t\ge (u_i-1)m=(1-\delta)u_{i-1}m\ge u_{i-1}m'.
$$

Equality of final pairs on the new interval suffices within this group because all its earlier counts equal $j$.

Let $\Delta=r-\delta m$. Relative to $K$ times the expression in (1), the inductive cost of this group is at most

$$
                        C(1+\Delta)^{3/2}2^{-d\Delta}.
$$

Indeed $s_{i-1}m'-sm\le s_{i-1}(2-\Delta)$, the ratio $(1+e_{i-1}m')/(1+e_i m)$ is bounded, and $(1-\delta)m\le m'+\Delta$. At fixed $t$, the possible $\Delta$ are spaced by $\theta$. Absorb the polynomial by replacing $d$ with $3/4$ in the exponential. Summing over $j$ and then $t$ costs at most

$$
              C'2^{-3A/4}\sum_{l\ge0}(1+l)^{-3}.
$$

Choose $A$ so this is less than $1/2$, independently of $K$.

## 4. Count the paths with no restart

The first $m$ parities give all binary words exactly once on $I$. Indeed two lifts of the same low $t$ bits differing by $2^t$ have $t$th images differing by the odd number $3^{J_t}$, so they split at the next parity.

Weight these words by independent Bernoulli probabilities with parameter $p$. Write $S_t=J_t-pt$. For a path missing (5) with $S_m=z$,

$$
 S_t>-\frac{A+\delta(m-t)+4\log(1+\min(t,m-t))}{\theta},
 \qquad z>-A/\theta.
$$

For the first third, replace $\delta(m-t)$ by $\delta m$ and apply (4). The probability costs at most a constant times
$\min(1,(1+\delta m)/\sqrt{1+m})$.
Read the final third backwards and negate its centered increments. Its sum at distance $l$ is $S_{m-l}-z$, which must exceed
$-(A+\theta z+\delta l+4\log(1+l))/\theta$.
Use (4) again to get a bound by a constant times
$(1+z+A/\theta)((1+m)^{-1/2}+\delta)$.
These are tests on independent pieces for each prescribed $z$. After fixing the outside pieces the middle sum must take a specified value, costing $O((1+m)^{-1/2})$.

If $\delta\sqrt{1+m}\le1$ use the second term in the first minimum. Otherwise use one. In either case the product is

$$
              \ll_A(1+z+A/\theta)\frac{1+\delta m}{(1+m)^{3/2}} .
$$

A single word at this endpoint has probability $2^{-sm}(p/(1-p))^z$. Divide by this probability and sum over $z>-A/\theta$. The series is uniformly geometric up to a linear factor since $p\ge p_1>1/2$. As $\delta\asymp e_i$, the number of surviving words is at most a fixed constant times the expression in (1). Choose $K$ at least twice that constant and large enough for the first round. Together with the restart cost this closes the induction.

## 5. A shorter interval inside the image

For the lower bound take any $a>\kappa$, with $\kappa$ from Note 171. For large $h$ choose $j=\lfloor(h-2)/a\rfloor$, $L=\lfloor aj\rfloor$, $Q=2^h/3^j$ and $D=2^L/3^j\le Q/4$. By [Note 171 §5](171-arrival-window.md) each positive unit $y$ has a unit start in $(Qy-D,Qy)$ reaching it in exactly $h$ steps with $j$ odd departures.

Write $I=[U,U+2^m)$ on the integers. Hence the image with this fixed odd count contains **every positive unit** in

$$
                  \left[\frac{U+D}{Q},\frac{U+2^m}{Q}\right].
$$

This yields $\gg 2^m/Q$ distinct pairs when that quantity is large, and the trivial bound one suffices otherwise. Since $\log Q=(1-\theta/a)h+O_a(1)$, choose $a$ sufficiently close to $\kappa$ from above to prove (3). For bounded $h$ one pair has at most $2^h$ preimages, covering the remaining cases.

## 6. An infinite consequence and its limit

Partition the positive integers by declaring two starts equivalent if their records coincide at some common time. Equality persists, so this is an equivalence relation. Let $\mathcal R$ consist of the least start in each class. Distinct members of $\mathcal R$ never have equal records. Applying (2) in each dyadic interval and summing gives

$$
          \sum_{x\in\mathcal R}\frac{(1+\log x)^v}{x^d}<\infty
                                \qquad(v<1/2).                     \tag{6}
$$

Indeed the $m$th octave contributes $O_v((1+m)^{v-3/2})$. The same proof allows **any** selection with at most one representative per class. Using the stronger manuscript estimate in §1 instead gives summability at every exponent above its threshold. Equation (6) has the advantage of the elementary argument above.

In particular one may take all sites from disjoint cycles together with one nonrepeating forward path per escaping component. Within each selected path or cycle the map is injective, and the different selections never meet. For explicit reciprocal product bounds on such collections see [Note 170c](170c-collection-packing.md). More generally one may take representatives of different odd levels of escaping components as in [Note 170 §5](170-tilt-count.md). Equal records would force equal levels. Sparsity still permits an infinite nonrepeating path. Even among starts reaching 1 there are many different record classes.

## 7. Checks

Run **python collatz/checks/image-times.py**. Rational log enclosures bracket all eight roots and time coefficients. The program checks the restart interval and grouping rules with an example barrier on three translates through length $2^{14}$, totaling 98,298 starts and 162 occupied restart groups.

| Start of the interval of 16,384 integers | After 14 | After 28 | After 42 | After 56 |
|---:|---:|---:|---:|---:|
| 1 | 5,425 | 2,553 | 1,409 | 839 |
| 16,387 | 5,426 | 2,576 | 1,371 | 792 |
| $10^{30}+11$ | 5,427 | 2,553 | 1,375 | 803 |

Using $j=8,L=21,h=23$ from Note 171 it also checks three intervals of 65,536 integers. Each covers 34 complete unit windows, each with at least three starts. The observed totals were 685, 663 and 678. These checks test finite identities. They give neither an explicit constant for (1) nor an effective onset for the inverse input.
