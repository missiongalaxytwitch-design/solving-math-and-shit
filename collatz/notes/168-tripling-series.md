# How many tripling disagreements would one exceptional orbit force?

1 January 2027 · Working proof · [Exact checks](../checks/tripling-series.js) · [Log](../LOG.md)

Mark all starts that eventually meet one chosen orbit, allowing the meeting to occur at different times along the two paths. If the chosen orbit misses 1, this mark takes both values. We show that the mark would have to change between $v$ and $3v$ often enough to make a particular positive series diverge. The same conclusion holds for the mark of reaching 1 if there is even one exception.

The argument goes through arbitrary cuts of a finite graph. The bounds are uniform as the graph grows. No finite-state representation of a label is assumed.

## 1. The threshold

Use $T(2x)=x$, $T(2x+1)=3x+2$ and write $\theta=\log_2 3$, $\gamma=1-\theta/2$, $\lambda=2\gamma$. For a nonconstant binary function $f$ with $f(Tx)=f(x)$ on the positive integers, choose either $(a_0,a_1)=(1,0)$ or $(0,1)$. Then
$$
  \boxed{\displaystyle
  \sum_{\substack{v\equiv5\pmod6\\(f(v),f(3v))=(a_0,a_1)}}
            \frac{1}{v(\log_2 v)^p}
   \quad\text{diverges for }p\le1/2
   \quad\text{and converges for }p>1/2.}                       \tag{1}
$$
Here $v$ runs over positive integers. Thus for the indicator of reaching 1 each endpoint series ($p=1/2$) is either zero or infinite. Proving it finite in **one** direction would prove Collatz. We do not have such a bound.

For convergence, the two paths from $v,3v$ in the octave $2^i\le v<2^{i+1}$ have different labels on a fraction at most $O(i^{-1/2})$ of the whole octave. This follows from [Note 167 (2)](167-scale-ladder.md) with starting gap 1, intercept 0 and $\lfloor i/2\rfloor$ steps. Sum $O(i^{-p-1/2})$. For divergence it suffices to prove the endpoint.

We also give a **finite form**. Fix an integer $u>1$. For every sufficiently large integer $k$ put
$$
        V_k=2^{2^{190k}},\qquad H_k=2^{2^{200k}} .
$$
Color the vertices $1,\ldots,H_k$ with two colors, respecting every $T$ edge with both endpoints present. If 1 and $u$ have different colors, then for **each** orientation
$$
       \boxed{\displaystyle
       \sum_{\substack{2^k\le v\le V_k,\ v\equiv5\pmod6\\
                      (f(v),f(3v))=(a_0,a_1)}}
             \frac1{v\sqrt{\log_2 v}}\ \ge\ c(u)>0.}               \tag{2}
$$
The constant is independent of $k$ and the coloring. The large exponents are convenient slack. This is a statement about all cuts satisfying the edge constraints, including cuts which could disappear on enlarging the graph. A global nonconstant coloring has some fixed $u$ of the other color from 1. Apply (2) on infinitely many disjoint windows, or use the shorter argument in §6.

**Inputs.** We use the one-path residue estimate and strict inverse supply in [Note 106](106-layer.md), the meeting bound of [Note 167 §1](167-scale-ladder.md) from Notes 157–158, and the finite path tables of [Note 069](069-annulus.md) via [Note 071](071-rotation.md). The comparison with a random shift is related to the single-path averaging and normal averages in the [Plasma manuscript, several tracks](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/several_tracks.tex#L2326-L2483). Below we derive the estimate we need. We do not assume its two-sample coupling, a limiting density, or the pair asymptotics used in [Note 076](076-representatives.md). The explicit window in (2) uses a published bound on logarithms. The divergence in (1) does not need it.

## 2. A comparison across heights

Let $z$ be uniform on $[1,2)$, let $F_s(z)=f(\lfloor 2^s z\rfloor)$ and let $\|\cdot\|_1$ refer to this interval. For $i\ge1$ put
$$
 d_i=2^{-i}\#\{2^i\le x<2^{i+1}: f(3x+1)\ne f(3x+2)\}.
$$
Let $m$ be a large integer, $m'=2m$ or $2m+1$, and
$$
       b=\lambda m,\quad w=\lambda m',\quad n=2(m'-m).
$$
In particular $w-\gamma n=b$. We will prove
$$
 \|F_w-F_b\|_1
   \ll b^{-1/8}+\sum_{b/2\le i\le 2b}
                \exp(-c(i-b)^2/b)\,d_i .                          \tag{3}
$$
It is enough to have the edge constraints through $2^{100b}$. We may extend the labels arbitrarily elsewhere, including at 0.

**Replace the lower profile by cell majorities.** Divide $[1,2)$ into equal cells of length $2^{-j}$ with $j=\lfloor b-b^{3/4}\rfloor$. Let $B$ equal the majority value of $F_b$ on each, breaking ties arbitrarily. Then
$$
                   \|F_b-B\|_1\ll b^{-1/8}.                         \tag{4}
$$
Indeed two independent points of one cell disagree at least as often as one differs from its majority. Pick the first point uniformly over the full interval. Given it, each integer from the second draw has probability at most $1/D$ with $D=2^{b-j}$ and differs from the first floor by at most $D+1$. For each fixed integer shift $|h|\le D+1$, Note 167 (2) with $\lfloor b/3\rfloor$ steps bounds disagreement over the first point by $O((1+\sqrt{\log(2+|h|)})/\sqrt b)$, including the negligible incomplete block and endpoints. Sum with weight $1/D$ to get (4).

**Average one path on each cell.** Write $M_s$ for the mean of $F_s$ on any fixed cell. If $s-j$ is large, then
$$
 M_s=\tfrac12 M_{s-1}+\tfrac12 M_{s+\theta-1}
                     +O_N((s-j)^{-N}).                             \tag{5}
$$
To see this, the scaled cell is an interval $I$ of length $L=2^{s-j}$. Even inputs give consecutive outputs in $I/2$. Odd inputs give the class 2 modulo 3 in $3I/2$ up to bounded endpoint corrections. The mean of $f$ on that class differs from its mean on the whole output interval by $O_N((\log L)^{-N})$ by Note 106 §4. Use delay $l=\lfloor(\log_2 L)/2\rfloor$ there, since $f(x)=f(T^l x)$. Partial integer cells at the ends cost $O(1/L)$.

Iterate (5) for $n$ steps, using fresh fair choices *in the mean equation*. The random height after $t$ moves is
$$
           s_t=w-\gamma t+\theta(J_t-t/2)
$$
where $J_t$ is the count of heads. By the binomial tail bound and a union bound, except with probability $O(b\exp(-c\sqrt b))$, every deviation $|\theta(J_t-t/2)|$ is at most $b^{3/4}/2$. The log lengths $s_t-j$ then stay above $b^{3/4}/2$. Stop on first failure and use the bound 1 there. With $N=6$ the total error is $O(b^{-3})$. For $r=J_n-n/2$ the result is
$$
              M_w=\mathbb E M_{b+\theta r}+O(b^{-3}) .
$$
The law on the right is the same for every cell. For any binary constant $B$, disagreement with $B$ is affine in the mean of a binary variable. Compare with the cell majorities on both sides, integrate, then pay for (4) twice. Thus
$$
 \left|\|F_w-F_b\|_1-\mathbb E\|F_{b+\theta r}-F_b\|_1\right|
                         \ll b^{-1/8}.                              \tag{6}
$$
This avoids assuming that the actual parity count of the point $z$ is independent of its label.

## 3. Use just one kind of neighboring pair

Define $C_x=f(3x+2)$, $A_x=f(3x+1)$, $E_x=[C_x\ne A_x]$ and
$$
                       G_s(z)=C_{\lfloor 2^s z/3\rfloor}.
$$
At heights $s\asymp b$ in (6) the cost of replacing $F_s$ by $G_s$ is $O(b^{-1/2})$. Their arguments differ by 0, 1 or 2, so use the fixed-shift bound of Note 167 (2) three times. Truncate $|\theta r|> b^{3/4}/2$ first, at exponentially small cost in $\sqrt b$. Make this replacement **only at the two endpoints**, before breaking the comparison into steps.

For $x=\lfloor 2^s z/3\rfloor$, the index in $G_{s+\theta}$ is one of $3x,3x+1,3x+2$. The three comparisons with $C_x$ can fail only at the following tests, by [Note 071 §3](071-rotation.md).

| Index | Possible exceptions |
|---|---|
| $3x$ | $E_{2x}, E_x$ |
| $3x+1$ | $E_{3x+1}, E_{4x+1}, E_x$ |
| $3x+2$ | $E_{2x+1}$ |

For instance $C_{3x+1}=A_{3x+1}=C_{6x+2}=C_{4x+1}=A_{4x+1}=C_{2x}=A_x=C_x$ outside the middle exceptions. Every index in each test is injective in $x$, is within a constant factor of $2^s$, and each $x$ costs at most $3\cdot2^{-s}$ in length. Hence
$$
                   \|G_{s+\theta}-G_s\|_1\ll\sum_{|i-s|\le5}d_i .
$$
Telescope in either direction from $b$ to $b+\theta r$. A given $i$ occurs only a bounded number of times, and only if $\theta |r|\ge |i-b|-5$. The binomial tail is at most $C\exp(-c(i-b)^2/b)$ for this event, enlarging $C$ for small distances. The truncation leaves only $b/2\le i\le 2b$ for large $b$. This proves (3).

**Height check.** We used $n<6b$ and $w<3b$ for large $b$. Even the largest height exponent in the iteration is below $9b$. Both the delayed single path in (5) and all meeting comparisons start below $2^{9b+4}$ and use at most $6b$ additional steps. Each step at most doubles. All the small index identities are local. Thus the stated $2^{100b}$ allowance suffices.

## 4. Averaging the comparisons

Take $t$ uniform on $[1,2)$ and set
$$
     B_j=\lambda 2^j,\qquad m_j=\lfloor2^j t\rfloor,\qquad b_j=\lambda m_j .
$$
Then $m_{j+1}$ equals $2m_j$ or $2m_j+1$. For each fixed $i$ the average kernel in (3) at $b=b_j$ is at most
$$
       2^{-j}\sum_{2^j\le m<2^{j+1}}
               e^{-c(i-\lambda m)^2/(2B_j)}
          \ll B_j^{-1/2}.
$$
The Gaussian sum is $O(\sqrt{B_j})$ by grouping in intervals of that width. The cutoff in (3) requires $B_j/2\le i\le4B_j$, so each $i$ occurs for at most four $j$ and there $B_j\asymp i$. For any large $j_0<j_1$ this gives
$$
 \mathbb E_t\sum_{j_0\le j<j_1}\|F_{b_{j+1}}-F_{b_j}\|_1
 \ll B_{j_0}^{-1/8}+
     \sum_{B_{j_0}/2\le i\le 4B_{j_1}}\frac{d_i}{\sqrt i}.          \tag{7}
$$
On the finite graph use this only where the height allowance in §3 fits.

**Transfer to either directed test.** Apply [Note 071 §5](071-rotation.md) with $D=2^i$. Its count over $[D,6D]$ includes all $2^i d_i$ changes. The directed paths there give at least $2^i d_i/1599864$ distinct $v$ of the chosen orientation in
$$
        D/3000<v<400000D,\qquad v\equiv5\pmod6.
$$
This uses ordinary edges between $D/30000$ and $2000000D$. Each such $v$ contributes $\gg 2^{-i}/\sqrt i$ to the endpoint sum, and one $v$ lies in at most 32 of these ranges. Consequently the sum on the right of (7) is at most a constant times the **one oriented** endpoint sum over the union of those ranges.

## 5. Two facts about the colors

**Lower supply.** From 1 and $u$ halve down to odd representatives, apply one odd shortcut, then double to obtain fixed representatives $y$ of each color prime to 3 and above 64. These operations stay within a fixed bound depending on $u$. Use [Note 106 §7](106-layer.md) with parameter $1/16$ and $X=2^{s+1}$. At least $cX/y$ starts in $(X/2,X]$ first reach each given $y$ within $16\log_2(2X/y)$ steps. Thus both colors occupy proportion at least $\xi(u)>0$ in $F_s$ for large $s$, allowing for the two endpoint cells. Even if a path leaves the octave, its maximum is at most $X(2X/y)^{16}$. We need only $2^{17s+33}$ available sites.

**Approximate rotation.** Use probability measure $d\mu=dz/(z\ln 2)$ on $[1,2)$. It is equivalent to length with both density ratios bounded. Write $Rz=3z/2^h$ where $h=\lfloor\log_2(3z)\rfloor$ is 1 or 2. In the coordinate $\log_2 z$ this rotates the circle by $\theta$. We have
$$
             \|F_s\circ R-F_s\|_{L^1(\mu)}\ll s^{-1/2}.              \tag{8}
$$
Indeed for $x=\lfloor 2^s z\rfloor$ we have $F_s(Rz)=f(2^h\lfloor 2^s Rz\rfloor)=f(3x+I)$ by doubling, with $-3\le I\le2$. Take a union over these six fixed offsets in Note 167 (2), with gap 1 and $\lfloor s/2\rfloor$ steps. This uses only sites below $2^{2s+5}$. No assumption on $d_i$ is needed.

## 6. Infinite version without a rate for the rotation

If the endpoint sum in one direction were finite, §4 would give $\sum_i d_i/\sqrt i<\infty$. Let $j_1$ tend to infinity in (7). For almost every $t$, the series of successive distances would be finite. Fix such a $t$. The profiles then converge almost everywhere and in $L^1(\mu)$ to a binary function. By (8) the limit is invariant under the irrational rotation $\theta$ almost everywhere. This forces a constant, since each Fourier coefficient at nonzero integer frequency is multiplied by a phase different from 1. Both colors have positive mass by §5, a contradiction. This proves (1).

## 7. A lower bound in a prescribed finite window

Let $j_0$ be the first index with $B_{j_0}\ge4k$, and $j_1$ the first with $B_{j_1}\ge2^{180k}$. Then for every $t$ the first height $b_{j_0}$ lies in $[4k,16k)$ and the last $b_{j_1}$ in $[2^{180k},4\cdot2^{180k})$. All site bounds in §§2–5 fit inside $H_k$ for sufficiently large $k$. In (7) every $i$ lies between $2k$ and $8\cdot2^{180k}$. The corresponding directed tests fit inside $[2^k,V_k]$.

We need a rational grid with between $2^{18k}$ and $2^{85k}$ points. As in [Note 072 §5](072-scales.md), [Fan, Queffélec and Queffélec, Theorem 2.1, pp. 70–71](https://ems.press/content/serial-article-files/47663?nt=1#page=11) give a lower bound $\|q\theta\|_{\mathbb R/\mathbb Z}\gg q^{-4.117}$ by applying their bound for $1/\theta$ to the nearest integer to $q\theta$. Dirichlet approximation with $Q=2^{85k}$ gives, after reduction,
$$
          q\le Q,\qquad |q\theta-p|\le1/Q,\qquad
          q\gg Q^{1/4.117}>2^{18k}
$$
for large $k$, with the last lower bound still holding after the implicit constant.

For fixed $t$ write $A=F_{b_{j_0}}$, $G=F_{b_{j_1}}$ in the circle coordinate. The set $A=1$ is a union of at most $2^{16k}+2$ intervals. Both colors have measure at least $\eta(u)>0$. From any point $x$, the first $q$ iterates of $R$ are each within $1/q$ of the corresponding rotated regular grid point using step $p/q$. Each interval's hit count differs from $q$ times its length by at most a constant. Thus
$$
 \frac1q\sum_{h=0}^{q-1}|A(R^h x)-G(x)|
          \ge \eta(u)-O(2^{16k}/q).
$$
On integration the left side is at most
$$
           \|A-G\|_{L^1(\mu)} + O(q\,2^{-90k})
$$
by (8) and rotation invariance of $\mu$. Both errors tend to zero. Hence $\|A-G\|_1$ is bounded below uniformly in $t$. Use the triangle inequality, (7) and its directed transfer to obtain (2).

## 8. What the finite bound buys

There is an equivalent routing interpretation. Contract ordinary $T$ edges without regard to direction inside $[1,H_k]$. On the remaining graph insert an edge from the class of $v$ to the class of $3v$ for every eligible $v$ in (2), with capacity $1/(v\sqrt{\log_2 v})$. Discard loops. If 1 and $u$ are already contracted together, they share a forward orbit. Otherwise **at least $c(u)$ units of flow can be sent from 1 to $u$**, and the same holds separately from $u$ to 1.

Indeed every cut separating the two classes defines a coloring in (2), and the outward capacity of the source side is bounded below. For completeness, a maximizing flow exists by compactness. The vertices reachable from the source along edges with spare capacity or backwards along positive flow cannot include the sink, since that would permit an increase. The resulting cut has every outward edge saturated and every inward edge empty. Its capacity equals the flow value.

The added edges compare two starts. An orbit cannot use them as shortcut steps. A possible next test is to follow the cut directly around the contracted class of 1 as the height cap grows. It would suffice to find a sequence of these windows on which the outward capacity tends to zero. Just the $O(1/\sqrt i)$ bound on the fraction of pairs still separate in octave $i$ costs $O(1/i)$ in (1). That harmonic bound is insufficient. The argument does not establish the stronger prediction of an asymptotic count in each octave.

## 9. A genuine example and checks

The mark of visiting 5 changes at the edge out of 5. It still satisfies (1). In §5 take targets 80 and 128, which visit 5 and avoid 5 respectively. The strict paths to them in Note 106 stay above the target before arrival. Every other use of an ordinary edge is at high sites. In (5), for example, the input to the delay has size comparable to $2^s$ and $l\le s/2$. In (4) and (8) the comparison paths also stay large by the bound $T(x)\ge x/2$. The directed paths in §4 stay above $2^i/30000$.

Run **node collatz/checks/tripling-series.js**. The script resolves visits to 5 through 6,291,456 by following paths to 1, 5 or a previously resolved site. It aborts on a time or safe-integer limit. Here are selected counts, with $2^i\le v<2^{i+1}$ and $v\equiv5\pmod6$ in the last three columns.

| $i$ | $2^i d_i$ | Eligible $v$ | Only $v$ visits 5 | Only $3v$ visits 5 |
|---:|---:|---:|---:|---:|
| 8 | 21 | 43 | 3 | 2 |
| 12 | 257 | 683 | 36 | 23 |
| 16 | 4,285 | 10,923 | 448 | 467 |
| 20 | 64,806 | 174,763 | 6,598 | 6,681 |

For $n=2,4,6$ the script also tests (5) and the finite averaging step behind (6) with $w=n+9$, $b=w-\gamma n$. It uses cells of length $4/512$ in $z$, with no requirement that $m'=2m$ in this identity check. It computes each one-step residual exactly from residue counts, telescopes them with binomial weights, and compares against direct integration on 18,432, 663,552 and 23,887,872 equal subintervals respectively. It checks that the change of disagreement is bounded by twice the minority mass plus the accumulated absolute residuals. These calculations check integer identities. The asymptotic estimates require the proof above. The separate path and comparison verifiers are [annulus.js](../checks/annulus.js) and [rotation.js](../checks/rotation.js).

All starts in the example reach 1. The mark still has two persistent colors. This is why the divergence argument alone cannot tell us whether any orbit escapes or enters a different cycle.
