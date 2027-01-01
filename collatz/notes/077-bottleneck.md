# A large disagreement count can come from a single changed edge

1 January 2027 · Working deduction · [Checks](../checks/bottleneck.js) · [Log](../LOG.md)

[Note 076](076-representatives.md) turns the tripling test into a question about colors on a sparse set of representatives. One proposed shortcut was to bound the disagreement count by the weight of the places where a color changes on the way from one representative to the next. Here we give an obstruction to a linear bound, even on paths reaching 1. We then characterize what a weaker power bound would require.

## 1. The setup

Write $T(2x)=x$, $T(2x+1)=3x+2$ and let $\Lambda(x)$ be the site at the earliest minimum of $2^j(T^jx)^{16}$. Use the unit heads
$$
        \mathcal H=\{z\ge1:\Lambda(z)=z,\ 3\nmid z\},\qquad
        F(z)=\Lambda(Tz).
$$
By [Note 045](045-rises.md) these are successive heads, and $F(1)=1$. Every positive orbit reaches a head, since after stripping twos and taking an odd shortcut one arrives at a unit, and taking its tilted minimum gives a head. Hence all heads reaching 1 by $F$ is equivalent to Collatz.

Give the heads a probability weight $\mu$ with
$$
                        c/z\le\mu(z)\le C/z .
$$
One unconditional choice is to normalize $1/z$, whose sum is finite by [Note 044 §2](044-heads.md). The [Plasma head mass estimates](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L946-L967) give this comparison for the limiting landing law used in Note 076.

For any $A\subseteq\mathcal H$ with $1\notin A$, define
$$
 \partial A=\{z:1_A(z)\ne1_A(Fz)\},\qquad
        B(A)=\mu(\partial A),\qquad V(A)=\mu(A)(1-\mu(A)).
$$
The last expression is the probability of the ordered colors $(1,0)$ for two independent draws. Under the inputs of Note 076 it also gives the limiting directed disagreement coefficient, up to a fixed positive factor, when $\mu$ is the landing law. Representatives divisible by three have zero mass in that law and can be assigned color zero.

Since $\mu(1)\mu(A)\le V(A)\le\mu(A)$, bounds on $V$ and on $\mu(A)$ are interchangeable up to fixed constants.

## 2. A finite example

Take $w=25143901343$. Put
$$
              A_w=\{z\in\mathcal H:F^j(z)=w\text{ for some }j\ge0\}.
$$
The exact replay from $127456255$ reaches $w$ at shortcut time 32 and first visits 1 at time 593. The last head before 1 is $w$. All heads in $A_w$ reach 1. Its indicator has exactly one changed edge, from $w$ to $F(w)=1$. For every other head, visiting $w$ is the same as visiting it from the next head.

The path supplies 18 distinct heads through $w$, including both ends. With normalized reciprocal weights,
$$
 \frac{\mu(A_w)}{B(A_w)}\ \ge\
                \sum_{\text{18 heads }z}\frac wz>611.951 .
$$
The check uses rounded-down integer millionths for every summand. Thus even this one finite example forces a large constant in any linear estimate. It is a lower bound, since other paths might also reach $w$.

Run **node collatz/checks/bottleneck.js**. The witness was found by searching values $y=3^7a-1$ with an initial parity filter, testing head status through the first 1 and following the resulting head moves. Here $a=995752$, $y=2177709623$ and the displayed start is $2^7a-1$. Only the replay is required.

## 3. No uniform linear constant

For the infinite family we use the head realization result of [Note 049 §5](049-reach.md) with the arguments in [Note 053](053-carry.md) and [Note 054](054-reserve.md). The only input needed is that for every $k\ge1$ there exists a head $y>1$ reaching 1 with $y\equiv-1\bmod3^{2k+1}$. This dependency is separate from the finite example and from §§5–6.

For $0\le i\le 2k$ put
$$
             z_i+1=(2/3)^{2k-i}(y+1).
$$
All $z_i$ are positive odd units. Indeed $y+1$ is even and the quotient retains at least one factor of three. We have $z_{2k}=y$, $Tz_i=z_{i+1}$ for $i<2k$, and the values strictly increase. Every $z_i$ is a head because the remaining steps to $y$ increase the tilted value and the head property of $y$ handles every later step. Thus these are also $F$-moves.

Take $w=z_k$ and its set $A_w$ as in §2. It contains $z_0$, excludes 1 and still has just one changed edge, at $w$. A second visit to $w$ would contradict arrival at 1. Hence
$$
 \frac{V(A_w)}{B(A_w)}
     \ge \frac{c\mu(1)}C\frac{w}{z_0}
     > \frac{c\mu(1)}C(3/2)^k .
$$
This rules out a uniform linear bound even for sets lying entirely in the component of 1.

## 4. Allowing longer moves

The same family obstructs a wider class of comparisons. Let $P$ be any Markov transition rule on heads preserving $\mu$, supported on pairs where one head eventually visits the other. Define the lag of a pair to be the least number of $F$-moves connecting it in either direction. Suppose
$$
             \epsilon_k=\sup_z P(z,\{\text{lag from }z>k\})\to0 .
$$
For example the rule may use jumps of any fixed bounded length, forward or backward.

A jump from $A_w$ to its complement must be forward, since any head reaching a member of $A_w$ also reaches $w$. At lag at most $k$ it must land at one of $z_{k+1},\ldots,z_{2k}$. By stationarity the mass entering this list is at most its mass under $\mu$. Consequently
$$
 \frac{\sum_{z\in A_w}\mu(z)P(z,A_w^c)}{\mu(A_w)}
 \le\epsilon_k+\frac{\sum_{i=1}^k\mu(z_{k+i})}{\mu(A_w)}
 \le\epsilon_k+\frac{2C}c(2/3)^k\longrightarrow0 .
$$
Here $\sum_{i\ge1}(2/3)^i=2$. In particular these moves do not guarantee outward flow bounded below by a fixed positive multiple of $V(A)$ on every set.

## 5. Exactly what a power estimate costs

There is an elementary equivalence independent of the realization input. The following three statements imply one another.

1. There exist $D,\alpha>0$ with $V(A)\le D B(A)^\alpha$ for every set avoiding 1.
2. Every head reaches 1, and the maximum **head** on the way from $z$ is at most $D' z^p$ for some fixed $D',p\ge1$.
3. Every positive integer reaches 1, and the maximum **shortcut value** before and including that visit is bounded by a fixed polynomial in the starting integer.

**1 implies 2.** A nonempty set of heads missing 1 would, if taken in its entirety, have zero boundary and positive $V$. Thus every head reaches 1. For each $w>1$ on the head orbit of $z$, apply 1 to $A_w$:
$$
          \mu(1)c/z\ \le V(A_w)\le D(C/w)^\alpha.
$$
This gives 2 with $p=\max(1,1/\alpha)$.

**2 implies 1.** If $A$ is nonempty, let $a$ be its least member. On the way from $a$ to 1 a change occurs at some $w\le D'a^p$. Hence $B(A)\ge c/(D'a^p)$. Meanwhile [Note 044 §2](044-heads.md) gives
$$
                 V(A)\le\mu(A)\ll a^{-1/42}\ll B(A)^{1/(42p)} .
$$
The empty set satisfies the estimate automatically.

**2 implies 3.** Starting at $n$, stripping twos and taking an odd shortcut costs at most $\log_2 n+1$ steps. From the resulting unit at most $2n$, finding its tilted minimum costs at most $\lceil16\log_2(2n)\rceil$ further steps. That head is at most $2n$, so all subsequent heads through 1 are bounded by $W=D'(2n)^p$. Between heads at most $1+\lceil16\log_2(2W)\rceil$ shortcuts are used, by the same search bound. Even the crude estimate $T(x)\le2x$ bounds every intermediate value by $4W(2W)^{16}$ on such a segment. The initial segment has a polynomial bound by the same reasoning. No bound on the number of segments is needed.

**3 implies 2.** Heads on the way to 1 are among the shortcut values. The site 1 is itself a head, so it is not skipped by the sequence of successive heads.

## 6. The version without a prescribed rate

For $s\ge0$ write
$$
       M(s)=\sup\{\mu(A):1\notin A,\ B(A)\le s\}.
$$
Let $E_R$ consist of heads that fail to reach 1 using just heads at most $R$, including all starts above $R$. Set $Q(R)=\mu(E_R)$. For a constant $C_0$,
$$
              M(c/(2R))\ \le Q(R)\ \le M(C_0R^{-1/42}).
$$
On the left, such a set $A$ has no defect at any head through $R$, so it contains no start reaching 1 within the head cap. On the right, $E_R$ has no changed edge starting at or below $R$, and the entire weight beyond $R$ is bounded by Note 044. With reciprocal weights $Q(R)$ is approximable to any desired precision by finite sums with a bounded tail. To compute its part below $R$ simply follow the finite graph until exit, repetition or 1.

The sets $E_R$ decrease to the heads missing 1, and every head has positive mass. Therefore
$$
 \text{Collatz holds}\quad\Longleftrightarrow\quad
       Q(R)\to0\quad\Longleftrightarrow\quad M(s)\to0\ (s\downarrow0).
$$
This distinguishes the obstacle in §3 from the conjecture. A linear estimate is obstructed even among successful trajectories. A power estimate would imply polynomial peak control in addition to convergence. A bound tending to zero with no prescribed rate would already suffice. We have not proved that last bound.
