# Removing the bias of a fixed search depth

1 January 2027 · An exact large-range limit and certified constants · [Checks](../checks/depth-bias.js) · [Log](../LOG.md)

A fixed depth leaves unresolved paths even if every start eventually reaches 1. [Note 118](118-positive.md) gave a lower bound on that effect. Here we compute its limiting contribution separately from any actual failures. **Each fixed depth now gives a test for Collatz.** One still needs a large-range estimate for that test. A numerical sample at one range is insufficient.

## 1. The calibration

Use the positive graph scores $H^+,E^+,D^+$ of Note 118. The graph contains the first $N$ edges starting at each integer through $X$ for the shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Reuse all edges, including ones observed on another path. A sink is a vertex without an outgoing edge. Put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad K=\gamma\ln2,\qquad
 w(u)=\frac{\max(0,\min(3u-1,3-3u))}{6u^2}.
$$
The scores sum the weight $w(x/X)/X$ times the following labels.

* $H^+$ counts starts whose observed component avoids 1.
* $E^+$ counts starts ending at sinks. A component with a cycle contributes zero.
* $D^+$ counts the same starts as $E^+$, multiplied by $F_t(x)=\prod_{i<t} b(T^i x)$ up to the sink date $t$, where $b(v)=1$ on even sites and $3v/(3v+1)$ on odd ones.

Let $p$ be the density of success, $e$ the density of escaping orbits, and $\Lambda$ the logarithmic mean of $F=\lim F_t$, as in [Note 116](116-components.md). For every **fixed** $N\ge1$ there is a computable number $0<r_N<1$ such that
$$
 \boxed{\displaystyle
 \lim_{X\to\infty}\frac{G^+(X,N)}K
       = r_N+(1-r_N)L,\quad
 (G^+,L)\in\{(H^+,1-p),(E^+,e),(D^+,\Lambda)\}.}                      \tag{1}
$$
In particular the full conjecture is equivalent to $\liminf_X H^+(X,N)/K\le r_N$ for even one fixed $N$. Equality for $E^+$ or $D^+$ would settle escape only. With $\kappa=1-H_2(1/\theta)$,
$$
                 (2/3)^N\ll r_N\ll 2^{-\kappa N}N^{-3/2}.             \tag{2}
$$

Here are rigorous enclosures **for $r_N$**, independent of $p,e,\Lambda$.

| Edges per start $N$ | Lower | Upper |
|---:|---:|---:|
| 1 | 0.504325 | 0.504410 |
| 2 | 0.336216 | 0.336301 |
| 3 | 0.252161 | 0.252246 |
| 4 | 0.232861 | 0.232946 |

These are asymptotic corrections. They do not bound the error from keeping $X$ finite.

## 2. A walk with finitely many ternary states

Set $M=3^{N-1}$. For residue $z\bmod M$ define
$$
 a_N(z)=\min\{2^\ell/3^j:0\le\ell<N,\ j\text{ odd inverses in a legal path of length }\ell\text{ from }z\}.
$$
The inverse moves are $v\mapsto 2v$ and $v\mapsto(2v-1)/3$ when $v\equiv2\bmod3$. Legality through $N-1$ steps depends only on the specified residue. The empty path is included. For a positive integer $z$, the least actual starting site of these paths is between $a_N(z)z-2^N$ and $a_N(z)z$ by the affine formula. All legal paths are positive. An edge out of $z$ is in the graph exactly when that least site is at most $X$.

Sample $u$ with density $w(u)/K$ on $[1/3,1]$, an independent uniform residue $Z_0\bmod M$, and independent fair bits $B_0,B_1,\ldots$. Start $R_0=1$ and set
$$
       R_{t+1}=3^{B_t}R_t/2,\qquad
       Z_{t+1}=(3^{B_t}Z_t+B_t)/2\bmod M.
$$
Division by two is modular in the second formula. For $M=1$ the residue is always zero. Our constant is
$$
               r_N=\Pr\{\exists t\ge0:\ u R_t a_N(Z_t)>1\}.          \tag{3}
$$
The orientation matters. A smaller inverse multiplier makes it easier to find an incoming start, hence **harder** to end at a sink.

For bounded $t$, the actual scaled height equals $(x/X)R_t+O_t(1/X)$ with the actual parity bits. Whether the path encounters a missing edge through date $t$ is thus the test in (3) through that date, except at starts within $O_{N,t}(1/X)$ in scaled position of finitely many boundaries. A fixed parity word specifies one residue modulo $2^t$, independently of the starting residue modulo $M$. The Chinese remainder theorem and Riemann sums now give the walk probability for bounded observation times. For use with the true outcomes we also need the following independence statement.

## 3. Fixed residues and eventual outcomes

Let $f$ be any of the three true labels $\mathbf1_{\tau=\infty},\mathbf1_{\rm escape},F$. It is bounded by 1 and satisfies $f(x)=\beta(x)f(Tx)$, where $\beta$ is 1 or $b$. We claim that the mean of $f$ on every fixed progression modulo $2^i3^j$ is its ordinary mean $L$ in (1).

First, for each fixed $j$ and residue $c$, the excess
$$
      \sum_{x\le Y}(3^j\mathbf1_{x\equiv c\bmod3^j}-1)f(x)
$$
is $o(Y)$. We detail the extension of the one-digit argument because the graph needs more than one trit. In the notation of [Note 106 §4](106-layer.md), write $k$ for the odd count of a fair word of length $d$ and $U$ for its affine offset. For each fixed $s\ge1$ the expected squared conditional character $I(d,s)$ of digit $k+s$ tends to zero. In fact the entropy budget there gives $\sum_{l=1}^{2v+s}I(64v,l)=O_s(\log(v+2))$ for large $v$, using the same good counts $k\le36v$. In its four-block split with $v=\lfloor d/66\rfloor$, reveal the counts and, in block $i$, the first $p_i+k_i+s-1$ digits of its offset, where $p_i$ is the preceding count and $k_i$ the block count. This fixes $[U]_{k+s-1}$. Conditional independence makes the output character factor, up to a known phase and unit coefficients in the next digits. Keep just the third squared factor. Averaging the second count with maximum atom $O(v^{-1/2})$ bounds the result by
$$
               O(v^{-1/2})\sum_{l=1}^{2v+s}I(64v,l)=o(1).
$$
The conditional mean square before revealing more data is no larger by Jensen. For a ternary digit the total variation from uniform is bounded by a constant times the magnitude of its nontrivial character. Applying this successively to the next $j$ digits gives mean conditional total variation $O(\sum_{s\le j}\sqrt{I(d,s)})=o(1)$ given $k,[U]_k$.

On a complete block of $2^d$ starts the predicted output of Note 106 is fixed by $k,[U]_k$. The predicted source modulo $3^j$ permutes the next $j$ digits, by solving $T^d x=3^k x/2^d+U$. The prediction errors have vanishing proportion uniformly in the block. Thus a bounded test of $T^d x$ has normalized discrepancy $o(1)$. Take $d=\lfloor(\log_2 Y)/2\rfloor$, discard one partial block and use $|f(x)-f(T^d x)|\le 2^d/(3x)$. This proves the excess claim. At $j=1$ the bound is $O_A(Y(1+\log_2 Y)^{-A})$ for every $A$ by Note 114.

For completeness this also proves existence of the ordinary mean for $F$. Set $g(v)=2^{-v}\sum_{x\le2^v} f(x)$ and let $P$ assign half mass each to $1,1-\theta$. Splitting into even and odd starts gives
$$
                  g(v)-P*g(v)=O_A((1+v)^{-A})\qquad(v\ge0).
$$
Indeed the odd images are the class 2 modulo 3 up to $(3\cdot2^v+1)/2$, and replacing $\beta$ by 1 costs $O((1+v)2^{-v})$. The difference vanishes far to the left. It has summable local suprema and is piecewise continuous on bounded intervals. Iterating the equation, the bounded remainder tends to zero by positive drift and $g=0$ on negative arguments. The renewal limit in [Note 107 §4](107-density.md) gives convergence of $g$ to a constant, necessarily its logarithmic mean. For the mixed progressions, fix the first $i$ bits. Applying $T^i$ on that progression maps it onto a tail of a progression of step $3^{j+J_i}$, where $J_i$ counts those odd departures. The correction from fixed $i$ steps vanishes on average. This proves the claim.

## 4. Why very late sinks do not change (1)

For starts whose path ends at a sink at a fixed date $t$, the graph label is 1 in the first two tests, and $F_t(x)=1+O_t(1/X)$ in the third on the support of the weight. If the path reaches a recorded cycle, the true and observed labels agree. Thus for sink dates through any fixed $J$, §§2–3 show that the excess over the true labels tends to $K(1-L)$ times the probability in (3) restricted to $t\le J$. This uses the ordinary means on finitely many progressions inside fixed subintervals of the scaled range.

The remaining issue is the order of limits. A sink may be reached after arbitrarily many returns to the starting range. We prove that the excess from sink dates $t>J$ tends to zero in the upper limit as $X\to\infty$, followed by $J\to\infty$.

Use $a=1/16$, $A_i=2^i3^{-J_i}$ and $D_i=\log_2 A_i-ai$. For a path ending at a sink, choose the unique maximum of $D$ through $t$ at date $i$. Put $y=T^i x$ and $h=t-i$. Then
$$
  D_j(y)<0\ (1\le j\le h),\qquad
  y\le X2^{-ai}+c_a,\quad c_a=1/(3(2^a-1)),\qquad
  T^h y>X .                                                           \tag{4}
$$
The second bound is [Note 106 (6)](106-layer.md) for the strict prefix, also valid at $i=0$. The last uses the presence of all outgoing edges through $X$.

For a fixed $y\ge2c_a$ the total weight of starts having **any** such strict arrival at $y$ is $O(1/y)$ uniformly in $X$. Indeed the renewal bound in Note 107 §4 gives $\sum_i 2^{-v}\#\{x\le y2^v:\text{strict arrival at }y\text{ at }i\}=O(1)$ uniformly in these targets. Take $v=\log_2(X/y)$ and use $w(x/X)/X\ll1/X$. For the finitely many smaller $y$ use bounded total weight.

Let $k=\lfloor\log_2 y\rfloor$. If $h>k$, the first $k$ bits have at least $(1-a)k/\theta$ ones, by (4). These $y$ have summable reciprocals by the dyadic argument in [Note 113 §2](113-records.md). For each fixed such $y$, on a bounded orbit the last inequality of (4) eventually becomes impossible. On escape, the first two tests have zero excess. For the third the excess is
$$
                 F_i(x)(F_h(y)-F(y))\le F_h(y)-F(y),
$$
which goes uniformly to zero on $T^h y>X$ as $X\to\infty$ for fixed $y$. Summability now disposes of this entire case. This is where a very late escape is distinguished from a temporary high excursion.

If $h\le k$, we have $y+1>X(2/3)^h$ since $T^h y+1\le(3/2)^h(y+1)$. For $y\ge2c_a$, (4) yields $i\ll 1+h$ and hence $h\ge cJ-O(1)$ for an absolute $c>0$ when $t>J$. Bounded $y$ in this case are impossible for large $X$. At fixed $h$ the allowed $y$ occupy $O(1+h)$ octaves since $y\le X+c_a$. In each, the first $h$ bits have at least $(1-a)h/\theta$ ones and the octave contains complete blocks of length $2^h$. Their reciprocal cost is $O(2^{-\delta_a h})$ per octave, with $\delta_a=1-H_2((1-a)/\theta)>0$. Summing $(1+h)2^{-\delta_a h}$ over the indicated tail proves the claimed negligibility.

Combining the two cases with the bounded-date calculation proves (1). The summability step for $h>k$ gives **no effective rate in $X$** for the replacement of the graph outcome by the true one.

## 5. Bounds and computability of the correction

The multiplier $R_t$ is a nonnegative mean-one martingale. Since $a_N\le1$, the probability in (3) at fixed $u$ is at most $u$ by the maximal inequality. This gives $r_N<1$. On $1/2\le u\le3/4$, the event $R_t\ge4(3/2)^N$ suffices since $a_N\ge(2/3)^{N-1}$. The likelihood-ratio calculation of [Note 118 §4](118-positive.md) gives the lower bound in (2).

For the upper bound, a crossing at $t$ requires $t\ge N$ and $uR_i>1$ at every date $t-N<i\le t$. Otherwise following the actual suffix backwards from $Z_t$ gives a legal inverse with ratio $R_i/R_t$, contradicting the crossing. In particular $S_i=\log_2 R_i>0$ on this whole block.

Write $t=l+N$ and change to independent bits with odd probability $q=1/\theta$, centering $S$. The fair likelihood relative to this law at date $t$ is
$$
                2^{-\kappa t-\eta S_t},
         \qquad \eta=\theta^{-1}\log_2(q/(1-q))>0 .
$$
Conditional on $S_l=v$, the probability of staying positive for the next $N$ dates and ending in $[j,j+1)$ for $j\ge0$ is at most
$$
          C(1+\max(v,0))(1+j)N^{-3/2}.
$$
For $v\ge0$ this is [Note 080 (4)](080-late.md) with signs reversed and rescaled, summing a bounded number of endpoint atoms. For $v<0$ the first step must cross into a bounded interval, then apply the same bound, absorbing $N=1$ separately. Sum $2^{-\eta j}(1+j)$ and use $\mathbb E_q|S_l|\ll\sqrt l$. Summing $2^{-\kappa(l+N)}(1+\sqrt l)N^{-3/2}$ over $l\ge0$ proves (2).

For a computation through date $T$, omitted future crossings cost at most $\mathbb E\min(1,R_T)$ by conditioning at $T$ and the maximal inequality. This is a finite binomial sum tending to zero, also bounded by $\mathbb E\sqrt{R_T}=((1+\sqrt3)/(2\sqrt2))^T$. A path can be dropped when $R_t<2^{-b}$ for an additional total error at most $2^{-b}$ by conditioning at the first drop. Both bounds are for the normalized probability.

## 6. Reproduction

Run [depth-bias.js](../checks/depth-bias.js) with Node. It uses $T=224$, $b=18$. All boundaries for $u$ have the form $2^{t-\ell}/3^{J_t-j}$ where the reverse path has length $\ell$ and odd count $j$. For each possible numerator exponent there is at most one interior power-of-three choice. The code partitions $[1/3,1]$ there, counts paths by date, odd count and residue with integers, and integrates the weight of each interval. The combined allowance for dropped paths and the time cutoff is below 84 millionths.

For clarity the primitive used for integration is $2\int_v^1 w(u)\,du$, equal to $1/v+\ln v-1$ above $2/3$ and $1+2\ln(2/3)-\ln v-1/(3v)$ below it. Logarithms use 45 terms of the inverse hyperbolic tangent series on arguments of magnitude at most $1/2$. The script encloses the roundoff and remaining series on a $10^{-20}$ grid.

An initial implementation inverted the reverse multiplier in the threshold. The corrected code also checks the predicted presence of outgoing edges against graphs built directly from 20,000 starts, omitting the affine boundary strip where the limiting comparison can differ. It passes 319,962 checks over the four depths. The intervals are disjoint and decrease with depth, as required by nested graphs.

**Remaining problem.** For example, at depth one the limiting unresolved fraction is $r_1+(1-r_1)(1-p)$. A proof of the matching upper bound $r_1$ would exclude all failures. The calculation of $r_1$ removes the part caused by early crossings. It does not show that the rest disappears.
