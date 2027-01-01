# What an escape would force on the real line

1 January 2027 · A distribution on all starting numbers · [Exact checks](../checks/reciprocal-law.js) · [Log](../LOG.md)

Give each starting number a score. Start at 1 and, at each odd departure from $v$, multiply by $3v/(3v+1)$. Keep the limiting score. Getting caught in any loop gives zero. A path to infinity would keep a positive score.

Here is a constraint on that second possibility. **If one starting number escapes, the scores of the starts which eventually meet its path must fill out a set of Hausdorff dimension one in the limit.** Each small interval centred anywhere in the support must receive a definite minimum share of starts. We also bound that share from above. These restrictions still allow escape.

## 1. Statements

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$. With $J_i$ the number of odd departures before time $i$, write
$$
 A_i=2^i/3^{J_i},\qquad P_i(x)=A_i(x)T^i x/x,\qquad
 Z(x)=\lim_i 1/P_i(x).
$$
This is the score above. A positive orbit either repeats and becomes periodic or has distinct sites and tends to infinity. In the first case $Z=0$ since a loop must include an odd step. In the second, [Note 114 §3](114-precision.md) gives
$$
                  M^{-1}\le Z(x)<1,\qquad M=2^{48}.
$$
Indeed the product on every finite distinct segment is at most $M$, and odd steps must keep occurring.

Call two escaping starts equivalent if their paths ever meet, allowing different clocks. Write $E$ for one such component. A unit is an integer prime to 3. Put
$$
  S_E=\overline{\{Z(w):w\in E,\ 3\nmid w\}},\qquad
  B(z,h)=[z-h,z+h].
$$

**Distribution.** For every interval $I$, with any endpoint convention, there is a finite Borel measure $\nu_E$ giving the limits
$$
 \nu_E(I)=\lim_{X\to\infty}
       \frac{\#\{x\le X:x\in E,\ Z(x)\in I\}}{X}.
$$
Its total mass is the positive natural density $d(E)$, and its support is exactly $S_E$. On all starts the corresponding probability law is
$$
       \left(1-\sum_E d(E)\right)\delta_0+\sum_E\nu_E,                \tag{1}
$$
where $\delta_0$ is unit mass at zero. The coefficient of $\delta_0$ is the density of eventual periodicity. The formula includes the possibility that there are no escapes.

**Interval bounds.** With absolute, possibly ineffective constants, for $0<h\le1$,
$$
 \boxed{\quad
 \nu_E(B(z,h))\gg\min(h,d(E))\quad(z\in S_E),\qquad
 \sum_E\nu_E(B(z,h))\ll h^{0.091}\quad(z\in\mathbb R).
 \quad}                                                              \tag{2}
$$
In particular $1\in S_E$ for each $E$. There is no atom there.

**Small sets.** Every Borel set of Hausdorff dimension less than one has zero mass for $\sum_E\nu_E$. Section 4 gives a sharper covering estimate. Thus any single escape forces $\dim_H S_E=1$. This is about the closure and the limiting measure. The actual list of scores is countable. Convergence on intervals does not turn the counting formula into a limit on arbitrary Borel sets.

## 2. Inverse paths with a recorded real value

Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, $K=\gamma\ln2$. Choose a fixed rational $0<d<\min(1/64,\epsilon/C)$ using [Note 126 (1)](126-climbs.md). Begin at a positive target $v$. A reverse step doubles or takes $y$ to $(2y-1)/3$ when integral. At reverse time $t$ with $j$ odd inverses, put
$$
 g=3^j/2^t,\qquad u=t-\theta j,\qquad a=gx,
$$
where $x$ is the current site. Keep paths with $g<2^{-dt}$ at **every** positive prefix, and include the empty path. Call them strict. They are precisely the arrivals at which $\log_2 A_i-di$ beats every earlier value on the forward path.

The mark $a$ is unchanged on doubling. An odd inverse subtracts $g/2$ using the **parent** gain, or one third of the child gain. Therefore
$$
 v-C_d\le a\le v,\qquad C_d=\frac1{3(2^d-1)}.
$$
If $v$ escapes, all these starts escape, $a=v/P_t(x)\ge v/M$, and
$$
                          Z(x)=Z(v)a/v.                              \tag{3}
$$

Let $M_{t,j}(I)$ be the sum of gains in this cell with $a\in I$. Put $e_{0,0}=M_{0,0}$ and
$$
      e_{t+1,j}=M_{t+1,j}-\tfrac12 M_{t,j}-\tfrac12 M_{t,j-1},
$$
using zero off the array. For intervals of length $l\le1$ and any fixed $N>0$,
$$
 \sum_j|e_{t,j}(I)|\ll_{d,N} l(1+t)^{-N}+2^{-c_dt}                   \tag{4}
$$
for a constant $c_d>0$. For arbitrary intervals, including the whole line, replace $l$ on the right by 1 and change the implied constant.

Here are details of the length dependence in the clipped estimate of [Note 106 §§4–5](106-layer.md). At parent date $t$, fix a populated count cell and write $R=1/g>2^{dt}$ for $t>0$. Clipping the mark restricts the integers $x$ to an interval of at most $lR+1$ sites. Changing that clip for an odd child shifts its boundaries by half a site, costing $O(1/R)$ in weight. Doubling is exact. If the odd move passes the gain test, the remaining error is the discrepancy for residue 2 modulo 3 times $1/(2R)$, using discrepancy weight $3\mathbf1_{x\equiv2}-1$.

Take $n=\lfloor dt/4\rfloor$. As in Note 106, drop the comparisons of the final forward score with the dates before $n$. The relaxed event in the clip is determined by $(T^n x,J_n(x))$, so Note 106 (4) bounds its normalized discrepancy by
$$
         O_{d,L}\big(l(1+t)^{-L}+2^n/R\big)
$$
for any $L$. Each added start has a score at some $i<n$ above that at $2n$. This requires a fraction greater than $(1-d)/\theta>1/2$ of odd steps between them. The parity bijection on blocks of $2^{2n}$ and the fair binomial tail give normalized cost $O_d(l\,2^{-c n}+2^{2n}/R)$ for large $t$, absorbing the union over $i$ in the exponent.

If the odd move fails the gain test, the final forward score is positive and at most $\theta-1+d$. Its comparison with time $n$ forces $J_n>((1-d)n-(\theta-1+d))/\theta$. Thus the whole parent cell in the clip obeys the same exponential bound. Sum over the at most $t+1$ cells, take $L>N+2$, and use $2^{2n}/R\le2^{-dt/2}$. Bounded dates cost a constant. For the whole line or larger intervals clip first to $[v-C_d,v]$. This proves (4).

## 3. From the mark to a natural density

Summing (4) telescopes. The measures $\sum_j M_{t,j}$ converge uniformly on intervals to a finite measure $\lambda_v$, with
$$
 \lambda_v(I)=\sum_{r,j}e_{r,j}(I),\qquad
 \left|\lambda_v(I)-\sum_j M_{t,j}(I)\right|
             \ll_{d,N} l(1+t)^{-N}+2^{-c_dt}                        \tag{5}
$$
for $l\le1$, adjusting the exponent $N$ in (4). To see the measure assertion, the cumulative distribution functions on the common compact interval converge uniformly, so their limit is right-continuous and increasing. The same uniform convergence handles left limits. By [Note 106 §6](106-layer.md), the total mass $r_d(v)$ is uniformly bounded above and bounded away from zero on units, and zero on nonunits. That proof for a fixed tilt uses only $0<d<\gamma$.

There is also an odd-count version. Let $Q_p(I)$ sum gains at paths stopped immediately after odd inverse $p$, using the empty path for $p=0$. With $\mathcal M=(M_{t,j})$ and $B_t(j)=2^{-t}\binom tj$, the recurrence gives $\mathcal M=e*B$ by convolution in both indices. Since trailing doublings preserve the mark and sum to relative weight 2,
$$
   Q_p(I)=\tfrac12\sum_{t\ge0}M_{t,p}(I)
         =\sum_{r\ge0,\ j\le p}e_{r,j}(I)\longrightarrow\lambda_v(I).
$$
Here $\sum_t B_t(j)=2$ for each $j\ge0$, and (4) justifies absolute summation. Both limits have errors smaller than every inverse power of the index, uniformly on intervals.

Now fix an **escaping** $v$. For $q>0$, write $L=\log_2(X/q)$. Then
$$
 \frac1X\sum_{t,j:\ u\le L}2^u M_{t,j}(I)
             \longrightarrow \frac{\lambda_v(I)}{Kq}.              \tag{6}
$$
Indeed $\mathcal M=e*B$ projects under $(t,j)\mapsto u$ to a convolution of the signed errors with the renewal measure $U$ of the fair walk with increments $1,1-\theta$. The expression on the left is this convolution evaluated against $f(L-u)/q$, where $f(s)=2^{-s}\mathbf1_{s\ge0}$. By [Note 107 §4 (7)](107-density.md), $U*f$ tends to $\gamma^{-1}\int f=1/K$. The bounded mass of $U$ on unit intervals allows the geometric tail of $f$ and bounds $U*f$ uniformly. Absolute summability of the errors gives (6) and an upper bound $O_d(1/q)$ for its left side.

There is at most one visit to $v$ per start, since $v$ escapes. Each term of weight $g$ counts one start on multiplication by $2^u$. Its true cutoff is $2^u a\le X$. Subdivide the mark interval in $[v/M,v]$ and bound each piece from both sides by (6), taking $q$ to be its two endpoints. Refining this partition gives the natural density of strict arrivals with mark in $I$,
$$
                        \frac1K\int_I\frac{d\lambda_v(a)}a.           \tag{7}
$$
The total number through $X$ is $O_d(X/v)$ by the uniform estimate with $q=v/M$. For a unit the density is $\asymp 1/v$.

Let $\rho_v$ be the image of (7) under (3), the distribution of scores of these strict arrivals. In one cell at time $t$, distinct $x$ give mark spacing at least $g$, so the mass in length $l$ is at most $l+2^{-dt}$ for $t>0$. Choose $t$ a sufficiently large constant times $1+\log_2(1/l)$, rounded up. Summing over cells and applying (5) gives, for $0<l\le1$,
$$
                     \lambda_v(I)\ll l(1+\ln(1/l)).
$$
In particular the measures have no atoms. With $\psi(s)=s(1+\ln(1/s))$ for $0<s\le1$ and $\psi(s)=1$ for $s>1$, we obtain
$$
                   \rho_v(I)\ll v^{-1}\psi(v|I|).                    \tag{8}
$$
Indeed $a\ge v/M$ and the inverse image has length at most $Mv|I|$. All constants may absorb $M$.

## 4. A sharper covering bound

The logarithm in (8) came from allowing all $t+1$ counts. For many short intervals we can pay once for exceptional counts.

For $k\ge2$, set $n=2^k$ and use intervals $I_i$ of lengths $2^{-n}\le l_i\le2^{-n/2}$. Uniformly in $v$,
$$
 \lambda_v\left(\bigcup_i I_i\right)
       \ll (1+k)^{-3}+\sqrt{n\ln(2+k)}\sum_i l_i .                  \tag{9}
$$
Take $t=\lceil A n\rceil$ with $A$ large enough that $2^{-dt}$ and $2^{-c_dt}$ are at most $2^{-n}$. Merge overlaps in a finite union. The total error in (5) over the disjoint intervals is $O(\sum_i l_i)$, using the whole-line error for intervals longer than one. The same bound holds for their total weight per cell by spacing. For counts within $H=B\sqrt{t\ln(2+k)}$ of $t/2$ this gives the second term of (9).

For the rest, use the two-index convolution in §3 on the **whole line**. Terms of error date $r>H$ have total absolute contribution $O_N((1+H)^{-N})$. For $r\le H$ a count shift $j\in[0,r]$ moves the binomial centre by at most $H/2$. A fair binomial tail beyond $H/2$ costs at most $2\exp(-H^2/(2t))$. Choose the constant $B$ large and use (4). This proves (9), including countable unions by passage through finite ones.

For small $l$ let $L=\log_2(1/l)$ and set
$$
                f(l)=l\sqrt{L\ln(2+\log_2 L)}.
$$
On the indicated range this is comparable to the weight per interval in (9). Group an arbitrarily fine interval cover by $k$. The sum of the first terms over $k\ge k_0$ tends to zero with the mesh, so $\lambda_v$ vanishes on every set of zero Hausdorff $f$-measure. These are sets having arbitrarily fine covers with arbitrarily small total $\sum_i f(l_i)$. Affine scaling by a fixed positive factor preserves that property. It therefore passes to $\rho_v$ by (7) and (3). Every set of dimension below one has such covers since $f(l)=o(l^s)$ for each $s<1$.

For equal lengths $l$, take $t\asymp1+\log_2(1/l)$ with a large enough constant and $H=B\sqrt t$ instead. The tail can be made less than half the uniform lower mass on units by choosing $B$ large and $l$ small. Thus covering a whole unit mark support requires $\gg1/(l\sqrt{\ln(1/l)})$ intervals of length $l$.

## 5. Summing over all starts

For each escaping start $x$, maximize $2^{-di}A_i(x)$ over $i\ge0$. This tends to zero since $A_i(x)\le Mx$. There are no ties by unique factorization and rational $d\in(0,1)$. The maximizing site $v=T^i x$ has
$$
               A_j(v)<2^{dj}\qquad(j>0).
$$
Call any escaping site with this property a head. Strict arrivals to a head are exactly the starts assigned to it, by the comparisons before and after arrival. The head is odd, since an even step gives $A_1=2$.

Each such $v$ satisfies $T^j v\ge2^{-dj}v$ for all $j$. By [Note 126 (1)](126-climbs.md) and $dC<\epsilon$, there are $O(2^{0.909s})$ heads in $[2^s,2^{s+1})$. In particular $\sum 1/v$ over heads converges, with tail from $Y$ of size $O(Y^{-0.091})$. The finite-$X$ upper bound after (7) permits summing the interval limits over **any** selection of heads. Hence
$$
                 \nu_E=\sum_{v\in E\ {\rm head}}\rho_v.
$$
All escapes together give the same sum over every head. The complement has score zero, proving (1). Section 4 applies to the countable sum. For the upper estimate in (2), sum (8) over heads $v\ge1/h$ by the tail bound. Below $1/h$, the band $2^{-j-1}/h\le v<2^{-j}/h$ for $j\ge0$ costs
$$
               O\big(h(1+j)(2^{-j}/h)^{0.909}\big).
$$
The geometric sum gives the stated exponent.

## 6. Mass near each score

We can also use (7) at a unit $w\in E$ that is **not** a head. For any $s>0$, double $w$ until the first $v=2^i w\ge C_d/s$, taking $i=0$ if possible. Then $Z(v)=Z(w)$. Strict arrivals at $v$ have scores at most $Z(w)$ and at least $Z(w)-C_d/v$, and density $\gg1/v$. Thus
$$
                 \nu_E([Z(w)-s,Z(w)])\gg\min(s,1/w).                \tag{10}
$$
Every component contains units, as one odd step gives a unit. This proves positive mass and inclusion of $S_E$ in the support. For the reverse inclusion strip the initial halvings from any start, leaving an odd $u$. If $u$ is a nonunit, the unit $Tu$ has score at distance at most $1/(3u)$. For any fixed bound on $u$, the number of starts through $X$ with such small odd part is $O(\log(2X))$. Every interval at positive distance from $S_E$ therefore has zero mass. Also, $Z(T^i x)\to1$ by convergence of the product, so $1\in S_E$.

At an odd departure from $v$, write $y=Tv$. The increment is
$$
       D=Z(y)-Z(v)=Z(v)/(3v)=Z(y)/(2y).
$$
Apply (10) to the unit $y$ with $s=D/2$. The right half of this increment has mass $\gg D$. The halves are disjoint along a path, so for any $x\in E$ and $j\ge0$,
$$
          \nu_E([Z(x),Z(T^j x)])\gg Z(T^j x)-Z(x),                  \tag{11}
$$
also with upper endpoint 1 by taking the limit. The next odd departure is at $u\le y$ with $Z(u)=Z(y)$, so its increment is at least $2D/3$.

First take $z=Z(w)$ for a unit. If $1-z\ge h/2$, follow the path to the first rise of at least $h/4$ above $z$. If its last increment is at most $h/4$, (11) gives mass $\gg h$ in the ball. Otherwise its departure $v$ is a unit with $1/v\ge3D>3h/4$, and (10) there with $s=h/4$ suffices.

If $1-z<h/2$, the ball contains $[1-h/2,1]$. If all unit scores in $E$ are in that interval we have the whole mass. Otherwise start below $1-h/2$ at a unit and follow to the first crossing of that level. Write $r$ for the rise remaining after the crossing and $D$ for the crossing increment. Then $r+D\ge h/2$ and $r\ge2D/3$, so $r\ge h/5$. Use (11) on the remaining path. Approximation by unit scores with radius $h/2$ gives the lower bound for every point of $S_E$.

Consequently the support has dimension one and even positive Hausdorff $f$-measure. The equal-length estimate in §4 transfers via any one unit's strict arrivals in $E$, with constants allowed to depend on that unit. Indeed their measure is dominated by $\nu_E$ on intervals, and hence on open sets.

## 7. The covering bound holds at every point and scale

Let $N_r$ be the minimum number of intervals of length $r$ needed for a cover. In fact
$$
   N_r(S_E\cap B(z,h))\gg \frac{h/r}{\sqrt{\ln(2h/r)}},
      \qquad z\in S_E,\quad 0<r<h\le\operatorname{diam} S_E.        \tag{12}
$$
In the terminology of covering dimensions, the lower Assouad dimension is one.

For a unit $w$, write $\ell(w)=Z(w)/w$. The support of $\rho_w$ lies within $C_d\ell(w)$ below $Z(w)$. By (3), (7) and §4, it needs $\gg (\ell(w)/r)/\sqrt{\ln(2\ell(w)/r)}$ intervals for $0<r\le\ell(w)$, absorbing bounded ratios by nonemptiness. Doubling $w$ halves $\ell(w)$ without moving the endpoint. In particular, whenever $\ell(w)\ge c s$ for a fixed $c>0$, we can fit a support of scale comparable to $s$ inside $[Z(w)-s,Z(w)]$ by doubling until $\ell\le s/(1+C_d)$. This gives the same covering bound with $s$ in place of $\ell(w)$, also for bounded ratios $s/r\ge1$ by nonemptiness.

Take a unit score $z'$ within $h/8$ of $z$. Repeat §6 at $z'$ with radius $h/2$. The case of all unit scores lying in $[1-h/4,1]$ is impossible by the diameter assumption. Either a large increment begins within $h/8$ above $z'$ with $\ell(v)=3D>3h/8$, or we have successive increment intervals inside the ball of total length $\gg h$. In the former case apply the preceding paragraph with $s=h/2$ (and use nonemptiness for $r>h/2$).

In the latter case the increments have unit endpoints. If those of length $D\ge r$ carry at least half this length, use the right endpoint $Z(y)$ of each, where $\ell(y)=2D$. The right half contains a support of scale comparable to $D$ by the doubling observation. Each needs $\gg (D/r)/\sqrt{\ln(4h/r)}$ intervals, including $D<2r$ by nonemptiness. An interval of length $r$ can meet at most three of the original closed increment intervals of length at least $r$ with disjoint interiors. Sum the bounds. If instead the shorter increments carry at least half the length, enlarge each covering interval by $r$ on each side. This covers every short increment since its endpoints are in the set, giving $\gg h/r$ intervals. This proves (12).

## 8. What a gap would look like

Suppose $a<b$ both lie in $S_E$ and $(a,b)$ misses $S_E$. Then
$$
 a=Z(v)\ \text{for a unique odd unit }v\in E,\qquad
 b-a<
 \begin{cases}
 a/(4v),&v\equiv1\pmod3,\\
 5a/(16v),&v\equiv2\pmod3 .
 \end{cases}                                                        \tag{13}
$$
No unit in $E$ has score $b$.

Indeed unit scores approach $a$ from at or below $a$. From each, follow to the first score above $a$. That score is at least $b$, so the crossing departure is an odd unit $v\le1/(3(b-a))$. There are finitely many choices. One must have score $a$. For uniqueness observe that $W(x)=x/Z(x)$ changes by factors $1/2$ and $3/2$ along an orbit. Two starts in the component have $W$-ratio of the form $2^i3^j$ for integer exponents. At equal scores their own ratio would have this form, forcing equality of odd units.

Every unit $w$ admits odd inverse starts $(2^e w-1)/3$ which are units for arbitrarily large $e$, by choosing $2^e w\equiv4\pmod9$. Their scores approach $Z(w)$ strictly from below. This precludes the upper endpoint $b$.

With $y=Tv$, the other odd predecessors obtained after $2k$ reverse doublings from $y$ are
$$
             w_k=4^k v+(4^k-1)/3,\qquad
             Z(w_k)=a+(1-4^{-k})a/(3v).
$$
Take $k=1$ for $v\equiv1$ and $k=2$ for $v\equiv2$ to obtain units. Their scores are above $a$ and cannot equal $b$, proving (13).

## 9. Checks and limits

Run **node collatz/checks/reciprocal-law.js**. The integer check uses tilt $1/16$ to test the local formulas independently of the small tilt needed in §5. Through date 36 the seven roots $3,5,11,41,77,199,1457$ give **826,040 nodes** including roots. The code checks the affine mark, spacing, error telescoping and the finite trailing-doubling identity in six loss intervals and their union. The finite version at date $t$ is
$$
                 2Q_{p,\le t}=\sum_{s=0}^t M_{s,p}+M_{t,p}.
$$
It also rebuilds the forward words independently through date 11. Six paths stopped at 1 verify 569 increment identities and 563 adjacent comparisons with a temporary terminal score of 1. The alternative unit branches in §8 are checked at every positive odd unit below 10,000.

These checks exercise finite formulas. None of those paths escapes. The score zero would include every possible extra cycle. To exclude escape, one possible next step is to test whether the real scores generated by an entire component can simultaneously meet the covering lower bound and the arithmetic constraints on gaps. We have no contradiction yet.
