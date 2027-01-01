# A crossing test for the three possible outcomes

1 January 2027 · Elementary argument with an integer certificate · [Run the checks](../checks/crossing.js) · [Log](../LOG.md)

Can a count of odd steps tell us which kind of path we are on? There is a test with a fixed amount of work **after** a threshold is crossed. The wait **until** the crossing has no known general bound. Indeed, showing it always ends would rule out all escaping paths.

## 1. The test

Use the shortcut $T(2a)=a,\ T(2a+1)=3a+2$ on positive integers. Write $x_t=T^t x$ and $J_t$ for the number of odd sites among $x_0,\ldots,x_{t-1}$. Compute
$$
 R_t=\frac{2^t}{x\,3^{J_t}},\qquad h=\min\{t:R_t\ge16\}
$$
with $h=\infty$ if the set is empty. Equivalently, start a running score at $1/x$, double it on an even departure and multiply it by $2/3$ on an odd departure. All comparisons can be made with integers.

**Theorem.** For every positive integer $x$ the following table is exact.

| What the counts do | What the path does |
| --- | --- |
| Never cross | Escape to infinity |
| Cross and $J_{h+16}-J_h=8$ | Visit 1 |
| Cross and $J_{h+16}-J_h>8$ | Enter a cycle missing 1 |

Fewer than eight odd departures in that window are impossible. In the middle row $x_h=1$, and $h$ follows the first visit to 1 by an even number of steps between 2 and 20 inclusive. In the last row at least one complete circuit of the other cycle has already occurred before $h$.

**Short version using a published computation.** If we take the verification below $2^{71}$ in [Bařina (2025), §6](https://doi.org/10.1007/s11227-025-07337-0) as input, the two finite rows can be distinguished by just the next **two** departure parities $x_h,x_{h+1}\bmod 2$. They must be **10** for a visit to 1 and **11** for another cycle. Thus observing the single parity at $h+1$ suffices once the first crossing is known. We did not rerun that large verification. The sixteen-step version needs only the checks included here.

The classical conjecture is equivalent to every positive start crossing and giving the middle row. The theorem gives no guarantee of either condition. In particular, a long wait cannot certify escape. For practical computation a direct check for a visit to 1 will detect success sooner.

## 2. Why a first crossing is different from a later one

Define the correction along a segment by
$$
 P(s,t)=\prod_{\substack{s\le i<t\\ x_i\ {\rm odd}}}
             \left(1+\frac1{3x_i}\right).
$$
Multiplication of the exact shortcut ratios gives
$$
 R_t=\frac{P(0,t)}{x_t},\qquad
 \frac{R_t}{R_s}=P(s,t)\frac{x_s}{x_t}.                         \tag{1}
$$
Write $M=65536$. The following bounds are proved or checked in §§3–4.

1. On any finite list of distinct consecutive sites all greater than $M$, the product over its odd sites is less than 8. In particular the bound applies to one full lap of any cycle avoiding $[1,M]$.
2. Each $y\le M$ reaches 1 and has product less than 2 up to, excluding, its first visit to 1.
3. On a cycle entirely above $2^{70}$ the product per lap is less than $5/4$.

**Escape.** An orbit without repetitions tends to infinity, since it visits any finite set only finitely often. It avoids $[1,M]$ by item 2. By item 1 and (1), $R_t<8/x_t$ and hence $R_t\to0$. Conversely, any repeated site starts a cycle. Each lap has at least one odd site and returns to the same value, so (1) multiplies the score by a fixed factor strictly greater than one per lap. In particular $h$ is finite.

**Visit to 1.** Let $\tau$ be the first such visit. Split the departures up to $\tau$ at the first site in $[1,M]$. The earlier sites are distinct since a repetition would prevent a first visit later. Items 1 and 2 give $P(0,\tau)<16$. The partial products are nondecreasing, so $R_t<16$ for all $t\le\tau$. From then on the two sites are 1 and 2. Only an even departure increases the score, hence $x_h=1$. At $\tau$ the score is at least 1. Ten laps multiply it by $(4/3)^{10}>16$, proving the bound on $h-\tau$. The next sixteen departures alternate, starting odd.

**A different cycle.** All sites exceed $M$. If the first $h$ departures were distinct, (1) would give $R_h<8$, a contradiction. Thus the path entered its cycle of period $l$ by date $h-l-1$ at the latest.

For any integer $w\ge0$, step back from $h+w$ by $d=l(\lfloor w/l\rfloor+1)$ to date $s$. Then $h-l\le s<h$ and $x_s=x_{h+w}$. Crucially $R_s<16$ by **first** crossing. Of the $d$ steps exactly one lap is needed beyond at most $w$ other steps. If $B$ bounds the lap product, (1) gives
$$
 \frac{2^w}{3^{J_{h+w}-J_h}}=\frac{R_{h+w}}{R_h}
       < B\exp(w/(3M)).                                         \tag{2}
$$
This also works for periods shorter than the observation window.

* For $w=16$ and $B=8$ the right side is less than 9, whereas $2^{16}/3^8>9$. There must be more than eight odd steps. In particular at least one of the offsets $1,3,\ldots,15$ has odd parity, while on the cycle through 1 these eight offsets are all even.
* With the larger verification, every site on another cycle exceeds $2^{70}$. Put $w=2$, $B=5/4$. The right side is less than $4/3$, so **both** departures are odd.

In each estimate $e^z\le1/(1-z)$ for $0\le z<1$ suffices. This proves the table and its shorter variant once the product bounds are established.

## 3. Bounding the product on distinct sites

The counting argument builds on [Plasma's sparse-values calculation](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p05_non_reaching_orbits/sparse_values.tex#L31-L154) and [L14150](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index.md). We give the argument here. For this test it helps to count **odd** sites separately, try every smaller cutoff in the recurrence and use the known lower height of the segment. We need no conjectural distribution of trajectories.

Let $S$ be a finite segment of distinct sites, or the sites of one cycle listed once. Assume all sites exceed $2^b$. Write $A_k$ for the number at most $2^k$, $O_k$ for the odd ones among these, and $\epsilon_k=k$ for a segment or 0 for a cycle. Both counts vanish for $k\le b$. For every integer $0\le i<k$,
$$
 \begin{aligned}
 A_k&\le A_i+\epsilon_k+
         \sum_{0\le j\le k:\ 3^j>2^i}\binom{k}{j},\\
 O_k&\le A_i+\epsilon_k+
         \sum_{1\le j\le k:\ 3^j>2^i}\binom{k-1}{j-1}.                \tag{3}
 \end{aligned}
$$
For a segment discard its last $k$ sites, or all if shorter. For a cycle discard none. The remaining sites have distinct images after $k$ steps, all in $S$. Each starting $1\le y\le2^k$ has a different word of $k$ departure parities. Indeed, equal words would give a final difference $3^j(y-y')/2^k$ integral, forcing $2^k\mid y-y'$. Also $y-2^k$ follows the same word as $y$, since each step preserves divisibility of their difference by the next lower power of two. The shortcut extended to nonpositive integers keeps them nonpositive. Consequently
$$
                   T^k y=T^k(y-2^k)+3^j\le3^j .
$$
The starts with $3^j\le2^i$ therefore account for at most $A_i$ sites. Count remaining words, requiring the first bit to be 1 for the odd sites. This proves (3).

**An infinite tail bound.** Put $s=29/15$, $q=5/3$ and $a=17/27$. We claim $A_k\le4s^k$ for every $k$. For $k\ge2$, use $i=k-2$ in (3). Since $3^{17}<2^{27}$, a word counted in the sum has $j>a(k-2)$. Weighting each such word by $q^{j-a(k-2)}>1$ bounds the sum by
$$
                  q^{2a}((1+q)q^{-a})^k <2s^k.
$$
The last two constant comparisons follow by raising to power 27, checked with integers. The claim holds for $k=0,1$, and $k/s^k\le2/s^2$ for $k\ge2$ by the ratio of consecutive terms. Induction gives
$$
                 A_k/s^k \le 4/s^2+2/s^2+2<4.
$$

**Finite certificate.** For $K=400$, start with zero through $b$. At each $k>b$ take the minimum of the right sides in (3) using the previously obtained upper bounds for $A_i$. Also allow the trivial bounds $2^k$ and $2^{k-1}$ respectively. Denote the resulting odd bound by $U_k$. An odd site $y$ first counted at cutoff $2^j$ contributes $2^{1-j}=\sum_{k\ge j}2^{-k}\ge1/y$ to the infinite series. Hence
$$
 \sum_{\substack{y\in S\\y\ {\rm odd}}}\frac1y
 \ \le\sum_{k\ge0} O_k2^{-k}
 \ \le\sum_{k=1}^{K} U_k2^{-k}+120(29/30)^{K+1}.                  \tag{4}
$$
The last term sums $4(s/2)^k$ for $k>K$. The [certificate](../checks/crossing.js) computes (4) as a rational number. The following upper bounds are rounded upwards.

| $b$ | Type | Upper bound in (4) | Product bound |
| ---: | --- | ---: | ---: |
| 16 | Distinct segment | 6.072558 | $<8$ |
| 70 | One lap | 0.630299 | $<5/4$ |

Indeed the natural logarithm of the product is at most a third of the reciprocal sum. Here $3\ln 8>6.1$ and $3\ln(5/4)>0.64$ by keeping respectively two terms and one term of $\ln((1+z)/(1-z))=2(z+z^3/3+\cdots)$ at $z=1/3$ and $1/9$.

## 4. The small range and examples

Run **node collatz/checks/crossing.js**. In ascending order the program iterates each new start until it reaches a smaller positive integer and appends the already checked time and count. It aborts if the initial part exceeds the loop budget. For $y=1$ both counts are zero. For every $1<y\le M$ it checks
$$
                 2^{\tau(y)} < 2y\,3^{J_{\tau(y)}(y)}
$$
with integers, giving item 2 by (1). The longest time in this range is 214 shortcuts, attained at 52,527. The following examples exercise the crossing separately.

| Start | First 1 | First crossing | Odd steps in next 16 |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 20 | 8 |
| 27 | 70 | 90 | 8 |
| 993 | 61 | 79 | 8 |
| 65,535 | 86 | 106 | 8 |
| 353,422,856,911,673 | 310 | 330 | 8 |
| $2^{127}-1$ | 1,067 | 1,087 | 8 |

**Open step.** Formula (1) uses the exact odd rule, which the [two-output changes](094-two-output.md) break. For an escape it forces $x3^{J_t}/2^t\to\infty$ with the product correction uniformly bounded. That fact alone does not rule out escape. A next question is how much of the distribution of first crossings can be recovered from odd counts at a single common date, including the contribution of a possible additional cycle.
