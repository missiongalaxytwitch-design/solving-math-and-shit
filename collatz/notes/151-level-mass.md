# Counting integers at a moving odd level

1 January 2027 · Working deductions for a hypothetical escape · [Checks](../checks/level-mass.js) · [Log](../LOG.md)

**Follow-up.** [Note 155](155-entropy-split.md) gives a stationary-process proof of the weighted inverse-block estimate cited below. That argument is also open to review.

If a path escapes, how many other starts can join it after taking a specified number of extra odd steps? [Note 145](145-width.md) counted intervals needed to cover a set of real scores. Here we count **actual odd integers**, even when the prescribed difference in steps grows with the size cutoff.

Two quantities control the answer. One is the growth rate of the smallest available integers. The other is the cost of growing an inverse tree. We also find a direct test for positive exponential growth of the minima using sums of reciprocals. That test does not need the manuscript estimate for fractional powers.

All conclusions about a component presume that it exists. No contradiction with escape is proved.

## 1. Notation and results

Write all logs in base two. On positives use $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Fix one hypothetical component $E$ of nonrepeating paths that meet each other. Take an odd unit anchor $y$, where a unit means prime to three. Unless otherwise stated, count odd units in this component. Let $h(x)$ be the number of odd departures from $x$ to a common meeting minus the number from $y$. It decreases by one at each odd departure.

As in [Note 143 §§1–2](143-score-levels.md), put
$$
 Z(x)=\prod_{v\text{ odd departure from }x}\frac{3v}{3v+1},
 \qquad W(x)=x/Z(x),\qquad
 B_i=\min_{h(x)\le-i}x,\qquad b_i=\log B_i \quad (i\ge0).
$$
We have $x\le W(x)\ll x$ by [Note 107 §2](107-density.md). Every level occurs. Each unit has infinitely many odd unit predecessors. Set
$$
 \theta=\log 3,\quad g=\theta-1,\quad c=\liminf_{i\to\infty} b_i/i,
 \qquad P(s)=\theta(s-1)-\log(2^s-1).
$$
The increments of $b_i$ lie in $[0,1]$ by taking an odd successor of a minimizer, and $B_{i+1}+1\le(3/2)(B_i+1)$, so $0\le c\le g$. Write $\beta$ for the unique solution of $P(\beta)=c\beta$ on $[g,1]$. This is the exponent of Note 145. In fact $P(g)=g^2$, $P(1)=0$ and $P'(s)=\theta-1/(1-2^{-s})<0$ for $0<s\le1$.

Define
$$
 L_s(r)=\sum_{h(x)=r} W(x)^{-s},\qquad
 A_m(\lambda)=\#\{x\le2^m:h(x)=-\lfloor\lambda m\rfloor\}
 \quad(\lambda\ge0).
$$

**Reciprocals.** For some absolute $\delta>0$, uniformly for integers $R\ge0$,
$$
 B_R^{-1}\ll L_1(-R)\ll B_R^{-\delta}.
 \qquad
 c>0\ \Longrightarrow\ L_1(-R)\ll_E (1+R)^4/B_R.                 \tag{1}
$$
Thus the lower exponential rate of decay of $L_1(-R)$ equals $c$, even if the minima oscillate. Replacing $W(x)$ by $x$ in the sums changes them by bounded factors for fixed $s$.

**Counting law.** With the additional inverse estimates specified below,
$$
 \boxed{\displaystyle\limsup_{m\to\infty}
       \frac{\log(1+A_m(\lambda))}{m}=\beta(1-c\lambda)_+.}         \tag{2}
$$
Here $m$ runs through positive integers and $z_+=\max(0,z)$. If $c>0$ and $\lambda<1/c$, this is a limit exactly when $b_i/i$ converges. For $\lambda\ge1/c$ and $c>0$ the limit is automatically zero. For example if $b_i/i\to 1/4$, the exponent at level zero would be about $0.72329$. Moving down two levels per bit of size would halve it.

At **each fixed level** $r$, $\inf\{s>0:L_s(r)<\infty\}=\beta$. This leaves the boundary $s=\beta$ open in general. When $c=0$ it is covered by (1).

**Dependencies.** For (1) we use the uniform tilted estimate of [Note 106 §2 and §§4–6](106-layer.md). Compare the [Plasma whole-level law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/odd_first_visits.tex#L454-L485), using the opposite level sign and including nonunits. For (2) we also use [Note 145 §§3 and 5](145-width.md), including the [L14301 manuscript estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof.md) for the upper bound when $c>0$. We have not formally verified those inputs.

## 2. A cut that works even for slow escape

For a unit $u$, an inverse label $e\ge1$ sends it to $(2^eu-1)/3$ when integral. It uses $e$ shortcut steps. A path of $k$ labels with total duration $t$ multiplies $W$ by $2^t/3^k$. Call the reciprocal $G=3^k2^{-t}$ its gain.

Set $a=1/16$. The tilted test asks for $G<2^{-at}$ on every nonempty reverse prefix. It suffices to test just after the odd inverse moves since doubling alone preserves the inequality. Note 106 bounds the sum of $G$ over legal paths of exactly $k$ labels passing this test above and below by positive constants, uniformly in $k$ and the unit root. It allows a last nonunit. The lower bound remains true on **unit** endpoints. Delete the last label of paths at depth $k+1$. Each surviving prefix ends at a unit and all possible deleted labels have total extra gain at most $3\sum_{e\ge1}2^{-e}=3$.

Start at $B_R$, of level $-i$ for some $i\ge R$. Take $i-R$ inverse labels. Different words give distinct sites by forward determinism. Their contribution is at least a constant times $1/W(B_R)$, proving the lower bound in (1).

For the upper bound, along the forward path of each site at level $-R$ minimize
$$
                         2^{at}W(T^t x),\quad t\ge0 .
$$
The minimum exists since $W\ge1$. It is unique by the independence of powers of two and three, and occurs at an odd $u$ since a halving decreases the expression. The path back to $x$ passes the tilted test. For a fixed $u$ its number of labels is determined by the levels. Thus all these starts contribute $O(1/W(u))$ per possible $u$.

Each such $u$ satisfies $3^{J_t(u)}>2^{(1-a)t}$ for every $t>0$, where $J_t$ counts odd departures in $t$ shortcut steps. This follows by comparing the minimum with its future values. Among $1\le u\le2^l$, parity words of length $l$ are distinct, by induction on the first step. Hence there are $O(2^{(1-\delta)l})$ such sites, with
$$
 \delta=1-H_2((1-a)/\theta)>0,
 \qquad H_2(p)=-p\log p-(1-p)\log(1-p).
$$
Here $(1-a)/\theta>1/2$ and we used the binomial upper tail. Since $h(u)\le-R$ we have $u\ge B_R$. Summation over dyadic intervals proves the general upper bound in (1).

## 3. A sharper cut when $c>0$

Now minimize $W(T^t x)$ itself. This minimum also exists since the distinct forward sites tend to infinity. Call a site $u$ occurring as such a minimum a root. All prefixes of the reversed path to $x$ are strict, meaning $G<1$. Conversely strict paths from a root have their forward minimum there.

For $h(u)=-i$ and $2^l\le W(u)<2^{l+1}$, $l\ge0$, the number of roots is
$$
                         O_E(1+|i|+l).                             \tag{3}
$$
In fact $W(u)=W(y)2^d3^i$ with integer $d$ by meeting, so the interval allows just one possible value. With $u_n$ the odd successors starting at $u_0=u$, the increment identity $Z(u_{n+1})-Z(u_n)=1/(3W(u_n))$ gives
$$
                  W(u)-u=\sum_{n\ge0}\frac{W(u)}{3W(u_n)}.
$$
Every term is at most $1/3$. Beyond a sufficiently large constant times $1+|i|+l$, we have $W(u_n)\ge B_{i+n}\ge2^{c(i+n)/2}$, and the remaining geometric sum is bounded. This proves (3) by integer spacing.

At any root the sum of gains of all strict paths of exactly $k$ labels is $O((1+k)^2)$. Indeed, at fixed duration $t$ the integer endpoint equals
$$
                  G^{-1}\left(u-\tfrac13\sum_{j=1}^k G_j\right)
$$
where $G_j<1$ is the prefix gain. Thus at most $1+k/(3G)$ endpoints occur. For $t\le6k$ sum this bound times $G$. For $t>6k$ and $k\ge1$, even the unrestricted contribution at duration $t$ is at most
$$
        3^k2^{-t}\binom{t-1}{k-1}
       \le 9^k(2/3)^t .
$$
Use the binomial probability at parameter $1/4$ to bound $\binom{t}{k}$, and $9(2/3)^6<1$. Include the empty path at $k=0$.

At level $-R$, sum over roots at each level $-i$ with $i\ge R$, grouping by $l\ge\lfloor b_i\rfloor$. By (3), $b_i=O_E(i+1)$ and the strict bound,
$$
   L_1(-R)\ll_E\sum_{i\ge R}(1+i)(1+i-R)^2\,2^{-b_i}
                   \ll_E (1+R)^4\,2^{-b_R}.
$$
Up to a large fixed multiple of $R+1$ use $b_i\ge b_R$, then use $b_i\ge ci/2$ and $b_R\le gR+O_E(1)$. This finishes (1). The sharper upper bound in this section does not use either of the inverse estimates from Note 145 or the tilted estimate.

## 4. From strict paths to fractional powers

For fixed $0<s\le1$, uniformly over unit roots, we have
$$
             \sum_{\text{strict, }k\text{ labels}}G^s
                    \le 2^{P(s)k+o(k)}.                            \tag{4}
$$
For $s=1$ use §3. Otherwise put $p=1-2^{-s}<1/2$. The weight in Note 145 (6) is
$$
              (3p)^k(1-p)^{t-k}=2^{-P(s)k}G^s .
$$
For $t\le C_s k$, sum that estimate over durations. For the tail choose $0<d<1$ with $(1-d)2^s>1$. At duration $t$ the unrestricted sum of $G^s$ is at most
$$
 \binom{t}{k}3^{sk}2^{-st}
 \le [3^s(1-d)/d]^k [(1-d)2^s]^{-t}.
$$
This tail is exponentially small for $C_s$ sufficiently large.

We will also need the following lower estimate **without** a strictness restriction. For $2\le q\le3$, put $H(q)=q\log q-(q-1)\log(q-1)$. Uniformly from every odd unit we can take $k$ labels ending at units, with
$$
 t=qk+o(k),\qquad
 \log\#\text{words}\ \ge (H(q)-\theta)k-o(k).                       \tag{5}
$$
Indeed concatenate the fixed blocks of Note 145 §5 at fixed tolerance, filling fewer than one block of leftover labels by unit steps of cost at most six. Let the tolerance decrease sufficiently slowly with $k$. For $g\le s\le1$ the choice $q_s=1/(1-2^{-s})$ is in this range and gives
$$
                H(q_s)-\theta=s(q_s-\theta)+P(s).                  \tag{6}
$$
Consequently the sum of $G^s$ in (5) is at least $2^{P(s)k-o(k)}$.

Here is a more precise consequence for oscillating minima. If $c>0$ and $\beta<s\le1$, as $R\to\infty$,
$$
 \begin{aligned}
 -\log L_s(-R)&=\min_{i\ge R}\{s b_i-P(s)(i-R)\}+o(R),\\
 \log L_s(R)&=P(s)R+o(R). 
 \end{aligned}                                                      \tag{7}
$$
For the first upper bound on mass, at each $i\ge R$ use (3) and (4). The contribution is at most
$$
                  O_{s,E}(1+i)\, 2^{-s b_i+P(s)(i-R)+o(i-R)} .
$$
The error denotes a function of the depth bounded on bounded depths. Since $P(s)<sc$, indices beyond a sufficiently large multiple of $R+1$ have a geometric tail smaller than $2^{-s b_R}$, and the minimum is attained within that multiple. For the matching lower bound, start at the minimizing $B_i$. Its level may be $-i'$ with $i'\ge i$, but $i'=O_E(R+1)$ since $b_{i'}=b_i$ and $c>0$. Use (5) and (6) for $i'-R$ labels. The extra depth can only improve the main exponent because $P(s)\ge0$. At bounded depths choose bounded unit labels, absorbing a constant.

For the second line of (7), the root index now ranges over $i\ge-R$ and the depth is $R+i$. For $-R\le i<0$ sum (3) from $l=0$ up and use $P(s)\ge0$. For $i\ge0$ use $l\ge\lfloor b_i\rfloor$ and sum the geometric tail as above. Explicitly replace the error in (4) by $\epsilon(R+i)+O_\epsilon(1)$ with $P(s)+\epsilon<sc$, then send $\epsilon$ to zero. Using the anchor as the starting site in (5) gives the lower bound. The same upper estimates give finiteness at every fixed level. Neither line describes the squared weights used for the visitor probabilities in [Note 146](146-visitor-rates.md).

## 5. Proof of the counting law

Write $j=\lfloor\lambda m\rfloor$. If $c=0$ the upper bound in (2) is immediate. Otherwise cut at the minimum of $W$ as in §3. For a counted start this minimum satisfies $W(u)\ll2^m$. Its index $i$ obeys $i\ge j$ and $b_i\le m+O(1)$, so $i=O_E(m+1)$. By (3) there are polynomially many possible roots. For each such root at depth $k=i-j$ back to the start, one has $G\gg 2^{b_i-m}$. At **any fixed** $0<s\le1$ the log count from this root, when nonzero, is at most
$$
                       s(m-b_i)+P(s)(i-j)+o(m) .                    \tag{8}
$$
This follows from (4) uniformly by separating bounded depths. Use $s=\beta$ and $b_i\ge ci-o(m)$ to obtain (2) from above, including the positive part for empty counts.

For the lower bound assume $c\lambda<1$, allowing $c=0$. There are arbitrarily large indices $i$ with an actual site $v$ at $h(v)=-i$ and $\log W(v)=ci+o(i)$. Indeed take minimizers along a sequence realizing the liminf and replace each index by the actual depth of the minimizer. The denominator can only increase, and the liminf bounds the new ratios from below.

Put
$$
 q=q_\beta,\qquad D=q-\theta,\qquad
 u_*=\frac{1+\lambda D}{D+c},\qquad u_*-\lambda=\frac{1-c\lambda}{D+c}>0 .
$$
Choose $m$ near $i/u_*$, with slight slack. More precisely fix $\lambda<u<u_*$ and take $m$ nearest $i/u$. From $v$ take $i-j$ inverse labels as in (5). Their endpoints are distinct with level $-j$, and
$$
    \log W(\text{endpoint})\le[cu+D(u-\lambda)]m+o(m)<m .
$$
Thus all are counted. Their log count divided by $m$ is at least $(u-\lambda)(H(q)-\theta)-o(1)$. Let $u\uparrow u_*$ and use (6) with $P(\beta)=c\beta$ to obtain the claimed value.

If $b_i/i\to c>0$, for each large $m$ start instead at $B_{\lfloor um\rfloor}$. Its actual level is $-i$ with $i=um+o(m)$, since $b_i=b_{\lfloor um\rfloor}$ and both ratios converge to the same positive number. This proves the full limit.

Conversely suppose the positive limit in (2) exists and $c>0$. For each $m$ choose a root contributing the most starts, with index $i_m$. Its normalized log count has this same limit by the polynomial root bound. Equation (8) at $\beta$ forces $b_{i_m}=ci_m+o(m)$. Along any subsequence with $i_m/m\to z$, (8) now gives
$$
             \beta(1-c\lambda)\le s(1-cz)+P(s)(z-\lambda)
                    \qquad(0<s\le1)
$$
with equality at $s=\beta$. Since $0<\beta<1$, differentiate at that minimum to get $1-cz-D(z-\lambda)=0$. Hence $z=u_*$, so $i_m=u_*m+o(m)$. For any large $i$ take $m$ nearest $i/u_*$ and use the bounded increments of $b_i$ to obtain $b_i=ci+o(i)$.

Finally take $\lambda=0$. The counting exponent implies the asserted threshold for $L_s(0)$ by summing dyadic intervals for $s>\beta$ and using individual large cutoffs for $s<\beta$. Shifting the anchor to any other level translates the index by a constant and leaves $c$ unchanged. This proves the statement for every fixed level.

## 6. Checks and remaining problem

Run **node collatz/checks/level-mass.js**. On finite paths the terminal score is set to 1. The first group uses ten successive odd departures, including repeats when a path reaches 1. The second enumerates strict words through six labels and duration at most six times the label count, using every unit class modulo $3^k$ at depth $k$.

| Calculation | Count |
|---|---:|
| Finite forward paths | 10,923 |
| Reverse prefix comparisons, both cuts | 147,670 |
| Future comparisons, both cuts | 70,790 |
| Paths where the cuts differ | 1,492 |
| Strict words checked against the endpoint interval | 1,706,512 |
| Nonempty root, depth and duration groups | 15,931 |
| Floating-point comparisons for the optimizer | 207,009 |

The finite calculations check identities and counting bounds. They cannot certify the manuscript estimate or exhibit an infinite orbit. The two-sided formula (7) stops at the first power. A next test is to determine how much of the reciprocal weight can lie near the **smallest** sites at large positive levels. That concentration is what matters when the power is raised to two.
