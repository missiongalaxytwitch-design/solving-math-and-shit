# Which jumps in the success score count delayed arrivals?

1 January 2027 · A positive series from consecutive ceilings · [Checks](../checks/jumps.js) · [Log](../LOG.md)

Raising the ceiling by one can admit an entire group of starts. At 4,616 the group in the upper half contains 409 starts, all sharing the peak of the orbit of 27. Yet raising the ceiling can also lower the score, because the interval of starts moves with it.

We show how to retain only large upward jumps. Their sum is finite. Their tail tracks the mass of **successful** paths whose final peaks are still missing, even if some other paths never reach 1. The distinction is essential. A failure never contributes a final peak.

## 1. Result

Use the shortcut $T(2v)=v,\ T(2v+1)=3v+2$, and $M(x)$ for the maximum through the first 1, or infinity on failure. Write $K=\ln(4/3)/2$ and
$$
 B(N)=\frac1{2K}\sum_{\substack{N/2<x\le N\\M(x)\le N}}\frac1x,\qquad
 j_N=2K(B(N)-B(N-1)),\qquad
 F_N=\frac{j_N}{2K}\mathbf1_{\{j_N>N^{-3/4}\}}\quad(N\ge3).
$$
The comparison defining $F_N$ uses only rational arithmetic after raising a positive $j_N$ to the fourth power. Every term is decidable by a finite graph search with ceiling $N$.

Keep $b=1/9$ and the notation of [Note 122](122-wall.md). Let $u(x)$ be the earliest minimum date of $2^{bi}T^i x$, $Y(x)=T^{u(x)}x$, and $A(x)$ the peak through that date. Write $\mu_b$ for the limiting distribution of $Y$ on the heads $H_b$. Define
$$
 d_N=\sum_{\substack{y\in H_b\\M(y)=N}}\mu_b(y),\qquad
 D^+(X)=\sum_{N>X}d_N,\qquad \eta=1/128 .
$$
In particular $D(X)=1-p+D^+(X)$ in Note 122, where $p$ is the success density. For every $c$ allowed in [Note 121](121-octave.md), put $E_c(X)=\exp(-c(\ln\ln X)^2)$. Then
$$
 \boxed{\displaystyle
 \sum_{N>X}|F_N-d_N|\ll_c E_c(X)D^+(X)+X^{-\eta}.}                 \tag{1}
$$
Moreover,
$$
             \sum_{N\ge3} F_N^{1-r}<\infty\qquad (0\le r<1/96).     \tag{2}
$$
In particular for any integers $Z\ge X$ tending to infinity,
$$
 B(Z)-B(X)=\sum_{X<N\le Z}F_N+
                    O_c(E_c(X)D(X)+X^{-\eta})                       \tag{3}
$$
by Note 122. This does not make $B$ increasing. The discarded changes cancel in the aggregate.

## 2. Exact jump and the date of the peak

Let $a_N=\mathbf1_{\{M(N)=N\}}$. For $N>2$,
$$
 j_N=\sum_{\substack{x>N/2\\M(x)=N}}\frac1x-\frac{2a_N}N.           \tag{4}
$$
For odd $N$ no lower endpoint is lost, and $N$ itself rises, so $a_N=0$. For even $N$ the lost start $N/2$ counted at the preceding ceiling precisely when $a_N=1$. Indeed $T(N)=N/2$ and a return from $N/2$ to $N$ before 1 would create a cycle. All new terms have peak $N$.

Hence $j_N=0$ if $a_N=0$. If $a_N=1$ and $N\not\equiv2\bmod3$, the sole new term is $N$ since the only inverse is $2N$, too high. Thus $j_N=-1/N$. For $a_N=1$ and $N\equiv2\bmod3$ the start $(2N-1)/3>N/2$ also joins and $j_N>0$.

For a start contributing in (4), let $h$ be the peak date. There are no repeated sites before the first visit to 1. The portion with $h\ge u(x)$, after dividing by $2K$, is exactly
$$
 G_N=\sum_{\substack{y\in H_b\\M(y)=N}}\pi_N(y),\qquad
 \pi_N(y)=\frac1{2K}\sum_{\substack{N/2<x\le N\\Y(x)=y,\ A(x)\le N}}\frac1x.
$$
Indeed the maximum splits at the head, and a maximum occurring strictly before $u(x)$ cannot occur again. Denote the remaining nonnegative portion with $h<u(x)$ by $R_N$. Thus
$$
             j_N/(2K)=G_N+R_N-a_N/(KN).                             \tag{5}
$$
A useful accounting fact is that every start belongs to at most one new group, at its own maximum.

## 3. Error from selecting large jumps

Fix $L=2^m$ and work in $L\le N<2L$. Write $\mathcal J$ for the retained ceilings in this interval. Since all new starts lie in $(L/2,2L)$ and count at most once, (4) gives
$$
                \#\mathcal J\ll L^{3/4}.
$$
The subtraction in (5) on $\mathcal J$ costs $O(L^{-1/4})$ in total. We claim
$$
               \sum_{N\in\mathcal J} R_N\ll L^{-\eta}.             \tag{6}
$$

* For $h<m/5$ there are at most $O(2^{m/5})$ candidate starts per retained ceiling by binary inverse enumeration. Their total cost is $O(L^{-1/20})$.
* For $m/5\le h\le m$, $T^h x=N\ge x$ forces $\theta J_h(x)\ge h-O(1)$, where $\theta=\log_2 3$ and $J_h$ counts odd departures. The fair binomial bound on complete parity blocks costs $O(2^{-\kappa h})$ in normalized weight by Note 122 §3. Sum for $O(L^{-\kappa/5})$, where $\kappa=1-H_2(1/\theta)>0.05$.
* For $m<h<u(x)$ apply the two cuts in Note 122 §3 at date $h$. For clarity, the start now lies in $(L/2,2L)$ and the reached value is at least $L$. These constant factors do not affect the estimates. At the earlier minimum with tilt $1/2048$ the site $z$ satisfies $z\le2L$, $z>2^{bq}$ and $z+1\ge L(2/3)^q$ for the remaining length $q$. The long suffix count gives $O((1+m)^4 2^{-\rho\delta_{1/2048}m})$ and the short one gives $O(2^{-(1-\rho)\delta_b m})$, where $\rho=b/(\theta-1+b)$ and $\delta_s=1-H_2((1-s)/\theta)$. Both are $O(L^{-\eta})$. The proof only uses the high endpoint and $h<u(x)$, with no requirement that this be a first crossing of $L$.

On a discarded ceiling (5) gives $G_N\ll L^{-3/4}$. There are at most $O(L^{3(1-\delta_b)/4})$ ceilings in this octave arising as peaks of heads $y\le L^{3/4}$, by the head count of [Note 108 §2](108-slopes.md). All other heads cost in total $O(L^{-3\delta_b/4})$ by $\pi_N(y)\ll 1/y$ and uniqueness of the peak assigned to each head. Since $3\delta_b/4>\eta$, this proves
$$
              \sum_{L\le N<2L}|F_N-G_N|\ll L^{-\eta}.              \tag{7}
$$

For $N>X$, heads $y>X^{3/4}$ cost $O(X^{-3\delta_b/4})$ over the whole tail for both $G_N$ and $d_N$. For smaller heads prime to 3, Note 121 gives a relative error $O_c(E_c(X))$ per head since $N/y\ge X^{1/4}$, first choosing a slightly larger admissible exponent. For a multiple of three the only inverse paths are doublings, hence at most one term per such head in its shell and total cost $O(X^{-1/4})$. Sum (7) over intersecting octaves to get (1).

For (2) first consider $0<F_N\le2G_N$. By subadditivity the sum of their $(1-r)$ powers is at most a constant times
$$
                \sum_{y\in H_b} y^{-1+r}<\infty
$$
since $r<1/96<\delta_b$. Where $F_N>2G_N$ we have $F_N\le2R_N$ and $F_N^{-r}\ll N^{3r/4}$. Apply (6) and sum the geometric series since $3r/4<\eta$.

## 4. What does a bound on the jumps buy?

The following are equivalent, with possibly different exponents.

1. There is a $q>0$ with $j_N\ll N^{-q}$ for all $N\ge3$, as a one-sided upper bound.
2. There is an $s>0$ with $\sum_{N\ge3}N^s F_N<\infty$.
3. There is a $d>0$ with $M(x)\ll x^d$ on **all successful starts**.

By (2), condition 1 gives condition 2 with $s=qr$ for any $0<r<1/96$. Condition 2 gives condition 1 on retained dates term by term, and the cutoff gives it on all other dates.

For $0<s<\eta$, (1) shows that the moment in condition 2 is finite exactly when $\sum_N N^s d_N$ is finite. Indeed the two tails bound each other up to a constant factor and an additive $O(X^{-\eta})$ for large $X$. Multiply by $X^{s-1}$ and integrate. We can always shrink a positive exponent in condition 2.

If condition 3 holds, take $0<s<\eta$ with $ds<\delta_b$. The head tail gives $\sum_N N^s d_N<\infty$. Conversely, this last finite moment bounds $M(y)^s/y$ uniformly on successful heads prime to 3, by the lower bound on $\mu_b(y)$. For any successful start, remove twos and take one odd step to obtain a unit $v\le2x$. The prefix through its head peaks at most at $v^{10}$, and the head is a successful unit at most $v$. This gives a polynomial peak bound for the original start, with 1 and powers of two immediate.

Condition 1 alone cannot be read as a proof of success. Unlike the absolute level in Note 122, the changes omit any mass that never joins. To address the conjecture we still need control of the level itself.

## 5. Reproduction

Run **node collatz/checks/jumps.js**. The script compares a sweep of entry and departure dates with (4) at every integer ceiling from 3 through 262,143. It checks 17 shells by direct enumeration, tests the peak split on every contributing start and encloses each cutoff test with integer bounds at grid spacing $10^{-24}$. The numerical sums below are rounded.

| Ceiling range | Upward jumps | Downward jumps | Retained | Sum of $F_N$ | Sum of $G_N$ | Largest jump at |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,096–8,191 | 395 | 788 | 14 | 0.555245 | 0.316759 | 4,616 |
| 8,192–16,383 | 808 | 1,612 | 13 | 0.073318 | 0.008617 | 10,844 |
| 65,536–131,071 | 6,210 | 12,442 | 62 | 0.110048 | 0.022003 | 125,252 |
| 131,072–262,143 | 12,599 | 25,085 | 92 | 0.078230 | 0.003880 | 172,772 |

At 4,616 the split puts 287 of the 409 starts at or after their tilted minimum when they reach the peak. At 172,772 **none** of the 174 new starts qualifies. Thus even the largest observed jump in a range can consist entirely of early climbs. The asymptotic estimates have no small finite constants supplied here.
