# Recognizing repeated visits at every site of a cycle

1 January 2027 · Inverse paths, with and without repeats · [Exact checks](../checks/reverse-laps.js) · [Log](../LOG.md)

A long path can visit a number once and move on. A loop can bring the same start back many times. Can we tell these apart just by adding weights of inverse words, without checking individual words for repeated sites?

Here is a separation for sufficiently large scales. A single visit per start gives a total tending uniformly to zero. On a cycle whose minimum is in the chosen range, **every** site gives a total growing at least logarithmically. Much of the guaranteed weight comes from starts outside the cycle. The number of steps needed depends on the unknown period. This does not exclude any cycle or prove convergence.

## 1. A finite sum

Use $T(2v)=v,\ T(2v+1)=3v+2$. Fix integers $m\ge2,\ z\ge m$. Starting from $z$, take inverse steps to $2v$ or, at $v\equiv2\bmod 3$, to $(2v-1)/3$. Write
$$
 g_j=3^{p_j}/2^j,\qquad p_j=\text{number of odd inverse steps through date }j .
$$
For a horizon $H$, count all words of lengths $1\le\ell\le H$ ending in an odd inverse, subject to
$$
 g_j<z/m\quad(1\le j\le\ell),\qquad g_\ell\ge z/m^{13}.                \tag{1}
$$
The upper bound applies throughout. The lower one applies **only at the end**. Define
$$
 J_{m,H}(z)=\frac1z\sum_{\text{words in (1)}}g_\ell .
$$
Take $J_{m,\infty}$ by increasing the horizon. All sums count repeated visits, unless specifically restricted. Each word starts in forward time at a positive odd $x$. Its weight is
$$
 \frac{g_\ell}{z}=\frac1{xP_\ell(x)},\qquad
 P_\ell(x)=\prod_{0\le i<\ell,\ T^i x\ {\rm odd}}
                    (1+1/(3T^i x)).                                  \tag{2}
$$
Thus $x\le m^{13}$. For each such $x$ either there is at most one visit or repeats reduce the gain geometrically by (4) below. Even the unrestricted sum has finitely many terms. This gives no general computable last date by itself.

Use binary logs, $\delta=0.091$, and $L=\lfloor\log m\rfloor$.

**First visits.** Restrict to the first **positive** date for each $x$, allowing the first return if $x=z$. Uniformly in $z,H$, this part is
$$
                  O(m^{-\delta}\log m).                             \tag{3}
$$
In particular (3) holds for the entire sum at every nonperiodic target, even a site just before a cycle.

**Repeated visits.** On a cycle let $a$ be its minimum, $n$ its least shortcut period, $k$ its odd count and
$$
 q=3^k/2^n=1/P_n(a)<1,\qquad R_H=\min(1+H/n,1/(1-q)).               \tag{4}
$$
At every site $z$ of every cycle with $m\le a<2m$, for all sufficiently large $m$,
$$
 \begin{aligned}
 J_{m,H}(z)&\ll R_H\,m^{-\delta}\log m,\\
 J_{m,Nn+L}(z)&\gg (1-q^N)\log m\qquad(N\ge1).
 \end{aligned}                                                       \tag{5}
$$
All implied constants are absolute. The upper estimate has a collective version in §4. The lower estimate counts only paths coming in from **outside** the cycle.

**One consequence.** At large scales $J_{m,H}(z)>1$ certifies periodicity. On the cycles in (5) the first horizon $H_*$ exceeding 1 satisfies
$$
    \frac{n\,m^\delta}{\log m}\ll H_*\ll
                \frac{n}{(1-q)\log m}\ll\frac{mn}{\log m}.            \tag{6}
$$
Indeed $1/(1-q)\le3a+1$ from the minimum alone. The lower bound in (6) follows directly from (5). For the other direction use $N=\lceil A/((1-q)\log m)\rceil$ with a sufficiently large fixed $A$ and $1-q^N\ge1-e^{-N(1-q)}$. The rounding and $L$ fit because $1-q\ll m^{-\delta}$ by §2.

The constants from the high-path estimate are ineffective. There is no numerical threshold here for applying the test, and our upper bound on the waiting time uses the period. This is a statement about the distribution of inverse weight. Following a known cycle for one lap would identify it sooner.

## 2. Paths that stay high

We use two earlier estimates. [Note 126 (1)](126-climbs.md) gives absolute $C,\epsilon>0$ such that in $[2^s,2^{s+1})$ at most $O(2^{(1-\delta)s})$ starts $w$ satisfy
$$
         T^i w\ge w 2^{-\epsilon s}\qquad(0\le i\le Cs).
$$
This uses just the full-duration case there. Fix a rational $0<d<\min(1/64,\epsilon/C)$. The strict arrival bound of [Note 108 §3](108-slopes.md) at tilt $d$ says that the number of pairs $(x,i)$ with $x\le X$, $T^i x=w$ and
$$
               T^{i-j}x>2^{dj}w\qquad (1\le j\le i)
$$
is $O_d(X/w)$, uniformly in $w$. This is the bounded sum of the functions $F_i(\log(X/w))$ there after rescaling. By splitting $x$ into octaves the sum of $1/x$ over these pairs is $O_d((1+\log X)/w)$.

**High paths.** For $X\ge2$, $Y>0$, the starts $x\le X$ with $T^j x\ge Y$ through at least $D\log X$ steps satisfy
$$
                       \sum_x 1/x\ll Y^{-\delta}\log X,              \tag{7}
$$
where $D$ is a sufficiently large absolute constant. To see this take the earliest global minimum of $2^{di}T^i x$, say at $i$ with $w=T^i x$. It occurs by $(\log X)/d$, so $Y\le w\le X$ and the strict arrival estimate applies. Moreover $T^j w\ge2^{-dj}w$ forever, which qualifies $w$ for the first estimate with $s=\lfloor\log w\rfloor$. Thus the sum of $1/w$ over possible $w$ is $O(Y^{-\delta})$ by a geometric sum, absorbing $w=1$ separately. This proves (7). In fact $D=1/d$ suffices.

**Periodic sites.** Among periodic $x\le X$ there are $O(X^{1-\delta})$ sites in total. Use the same $w$. Each fixed $i$ gives at most one periodic $x$ leading to $w$, by injectivity on the union of cycles. Since $2^{di}w\le X$, the cost per $w$ is $O(1+\log(X/w))$. The octave sum is bounded by a constant times
$$
             \sum_{0\le s\le\log X}(1+\log X-s)2^{(1-\delta)s}
                          \ll X^{1-\delta}.
$$
In particular, summing over all periodic sites,
$$
           \sum_w\min(1/w,1/V)\ll V^{-\delta}\qquad(V>0).           \tag{8}
$$
Split at $V$ and sum the tail by octaves. For $a\ge m$ this gives $1-q\le-\ln q\le\sum_{w\ {\rm on\ cycle}}1/(3w)\ll m^{-\delta}$.

## 3. One visit per start

All departures before a first positive visit are distinct. Otherwise a repeated portion could be removed, giving an earlier positive visit. The product in (2) on every suffix is bounded by $M=2^{48}$ by [Note 114 §3](114-precision.md). Hence (1) forces every departure above $m/M$. The terminal site is at least $m$. For words of length at least $D\log(m^{13})$, (7) with $X=m^{13}$ and $Y=m/M$ proves (3) since each start is used once and its weight is at most $1/x$.

For shorter words fix $\ell$ and the odd count, hence $g=g_\ell$. Unwinding the affine steps gives
$$
      x=\frac1g\left(z-\frac13\sum_{j\le\ell,\ {\rm odd\ inverse}}g_j\right).
$$
All such $x$ lie between $(z/g)(1-\ell/(3m))$ and $z/g$. There are at most $1+(z/g)\ell/(3m)$ integers there. Their total weight is at most $(1+\ell/3)/m$ by (1). Summing over lengths and counts gives $O((\log m)^3/m)$, proving (3).

## 4. Paying for repeats collectively

Choose one target $z_C$ on each cycle $C$ with $a_C\ge m$, and one target $z_E$ per escaping component such that its entire future stays at or above $m$. An escaping component consists of starts whose trajectories eventually meet and tend to infinity. The target always exists by moving far enough along one trajectory. Then
$$
     \sum_C\frac{J_{m,H}(z_C)}{R_{H,C}}+
     \sum_E J_{m,H}(z_E)\ll m^{-\delta}\log m.                        \tag{9}
$$
One may take a different horizon in each component and a supremum over the indicated choices. It suffices to bound every finite selection. This gives the first line of (5).

A visit to $z_C$ consists of a first positive hit and $r\ge0$ further laps. Write $u=q^r$, using $u=1$ on an escape. The whole weight is at most $u/x$ by (2). A suffix of the first hit with gain $g'$ has gain $ug'$ after the laps are appended. By (1) and the first-hit product bound, every departure on that first hit is at least $mu/M$. All subsequent sites are at least $m$ by choice of target. Thus the entire infinite future from $x$ stays above or at $mu/M$.

Group $u$ by $2^{-s-1}<u\le2^{-s}$, $s\ge0$. For each $x$, its component is unique. The sum of $u$ in this group through the deadline is at most $2^{-s}R_{H,C}$, by either counting dates or summing a geometric tail. The corresponding bound on an escape uses 1 for $R$. Apply (7) across all components with $X=m^{13}$ and $Y=m2^{-s-1}/M$. After division by $R$ the contribution is at most a constant times
$$
           2^{-s}(m2^{-s-1}/M)^{-\delta}\log m.
$$
Summing over $s$ proves (9).

## 5. Weight supplied by a cycle

Now $m\le a<2m$. Follow the unique cycle backwards from any $z$ on it. Every positive prefix satisfies $g_j<z/m$ by (2). Equality would require the reverse site to be $m$ with product 1, impossible since a cycle minimum is odd and this site makes a departure.

**One lap.** Write $w_j$ for the reverse site at date $j$. The quantity $g_j w_j/z$ starts at 1, is unchanged at a doubling and decreases by $g_j/(3z)$ at an odd inverse. It equals $q$ after a lap. Hence
$$
 \sum_{1\le j\le n,\ w_j\ {\rm odd}}g_j/z=3(1-q).
$$
Over $N$ laps the total is $3(1-q^N)$ before imposing the lower cutoff.

**Discarding small terms.** Keep only odd steps with $g_j/z\ge3/m^{12}$, a stronger requirement than (1). On lap $r+1$, for $0\le r<N$, set $u=q^r$. Each omitted term is at most $\min(u/w_j,3/m^{12})$ by the first-lap formula and (2). By (8) the entire omitted mass over $N$ laps is
$$
 \ll m^{-12\delta}\sum_{r<N}q^{r(1-\delta)}
 \ll m^{-12\delta}\frac{1-q^N}{1-q}
 \ll m^{-0.092}(1-q^N).                                              \tag{10}
$$
Here $1-q^{1-\delta}\ge(1-\delta)(1-q)$ and $1/(1-q)\le3a+1$. In particular the retained weight is bounded below by a constant times $1-q^N$, uniformly even for one lap.

**Branching away.** At each retained odd inverse to $w$, the current site before taking that inverse is $v=T(w)$. Take the other inverse instead, to $y=2v=3w+1$. This lies outside the cycle by injectivity on the cycle and is prime to 3. Its gain is exactly a third of the retained gain. Append any path of length $1\le t\le L$ ending in an odd inverse whose relative gains at every positive date $i$ are below $2^{-i/16}$. This preserves the upper barrier. Its final relative gain is at least $2^{-t}\ge1/m$, so (10)'s stronger cutoff guarantees (1). Distinct divergence dates and continuations give distinct words. Every resulting starting point is off the cycle.

By [Note 106 §§5–6](106-layer.md), the total relative gain $V_t$ of these strict continuations allowing **either** final letter converges uniformly to a function bounded below by a positive absolute constant on targets prime to 3. The odd-ending portion is $V_t-V_{t-1}/2$ since doubling always passes the next test. Its sum through $L$ is $\gg\log m$. Multiplying by a third of the retained mass proves the second line of (5).

**A sharper lap factor.** In fact $1/(1-q)\le(1+o(1))a$ as $a$ grows. Start at $a$ and let $E_i$ be the number of even steps before the $(i+1)$st odd one. Unrolling the forward affine map over the period gives
$$
        D'=a(q^{-1}-1)=\frac13\sum_{0\le i<k}2^{E_i}(2/3)^i
                          \ge1-(2/3)^k .
$$
Here $k$ must tend to infinity. Otherwise $n<k\log 3+1$ eventually by §2, giving finitely many possible positive gaps $1-q$ bounded away from zero. Now use $1/(1-q)=1+a/D'$.

## 6. What this does and does not detect

There are infinitely many positive cycles if and only if for arbitrarily large powers of two $m$ there exist $m\le z<2m$ and finite $H$ with $J_{m,H}(z)>1$. In one direction use (5) at the minimum. In the other, (3) forces periodicity and unbounded sites require infinitely many cycles. A single extra cycle could still exist if this test eventually stays below 1.

Run **node collatz/checks/reverse-laps.js**. The script enumerates inverse words and independently scans odd forward starts through $2^{11}z$, enough for eleven steps since $T(x)\ge x/2$. On each new forward step with multiplier $s$, the largest nonempty suffix gain becomes $s$ times the larger of 1 and the previous maximum. The two lists agreed on 876 arrivals across 39 cases, including cutoff exponents 2 and 4 for boundary tests as well as 13.

For positive controls the script separately changes the odd rule to $(3x+c)/2$ for specified odd $c>1$. The one-lap identity then has $c$ times the sum on the left, and the alternative inverse is $3w+c$. Together with the ordinary cycle through 1 these tests covered 120 cycle targets, 1,898 odd positions counted across the targets, 65,920 terms before their respective geometric cutoffs and 4,034 odd continuations. These check algebra and enumeration only. The estimates in this note are for $c=1$ and have not been formally verified.
