# How many times must a cycle turn uphill?

1 January 2027 · Computer-assisted bound conditional on a verified range · [Checker](../checks/minima.js) · [Log](../LOG.md)

Assume every positive integer through $F=2^{71}$ reaches 1. This uses [Bařina's published computation](https://doi.org/10.1007/s11227-025-07337-0) below $F$. The endpoint is a power of two. We have **not** repeated that computation.

Take a hypothetical cycle other than the one through 1. Use the shortcut $T(x)=x/2$ at an even site and $(3x+1)/2$ at an odd site. In one least period let $h$ be its length, $k$ its number of odd steps and $m$ the count of local minima, where a downward step is followed by an upward step. The length in the original rule is $h+k$. We obtain
$$
              0<h\ln2-k\ln3<\frac{m}{2F}.                           \tag{1}
$$
Here are selected consequences. For **each row**, either strict upper bound on length suffices to force the number in the last column. The two length columns use different counting conventions.

| Ordinary steps below | Odd steps below | At least this many local minima |
|---:|---:|---:|
| 29,912,458,879,543 | 11,571,718,688,839 | 311,339,846 |
| 2,364,675,509,923,947 | 914,781,359,212,850 | 6,298,594 |
| 12,365,695,336,011,467 | 4,783,703,954,143,114 | 2,083,072 |
| 14,865,950,292,533,347 | 5,750,934,602,875,680 | 1,029,192 |
| 208,258,883,542,064,791 | 80,565,533,729,779,236 | 230,671 |
| 1,027,678,594,896,051,548 | 397,560,349,370,386,783 | 8,469 |
| 11,994,955,633,044,199,489 | 4,640,282,259,296,926,456 | 717 |

For example, an extra cycle with at most $10^{18}$ ordinary steps would have to turn uphill at least 8,469 times. These are necessary conditions. They give neither a witness nor an exclusion of all possible lengths.

**Comparison.** [Hercher, Journal of Integer Sequences 26 (2023)](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf), Lemma 11 and Corollaries 17 and 19, develops the use of nearby minima, alternative predecessors and finite residue searches here. His Corollary 17 gives the coefficient $97/162$ in place of $1/2$ at the same assumed floor. Corollary 19 gives $7/15$ at the specific smaller floor $695\cdot2^{60}$. It does not state that coefficient at arbitrary larger floors. The [June 2026 correction](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/corrigendum.pdf) concerns Theorem 21, which is not used here. We make no priority or best-known claim.

## 1. An inequality per rise

Let $x_i$ be the successive minima in cyclic order. Each one is odd. Let $d_i\ge1$ be the number of consecutive odd shortcut steps and $b_i\ge1$ the following even steps up to $x_{i+1}$. Suppress subscripts on $d,b$ and put
$$
 p=3^d,\quad q=2^d,\quad M=2^{d+b},\qquad
 x_{i+1}=\frac{p(x_i+1)-q}{M},\qquad W_i=\frac{F(p-q)}{p x_i}.
$$
Multiplying the ratios $x_{i+1}/x_i$ around the cycle and taking natural logs gives
$$
 0<F(h\ln2-k\ln3)=F\sum_i\ln(1+W_i/F)<\sum_i W_i.
$$
We prove by finite search that the mean of $W_i$ is at most $1/2$.

Every positive start that reaches this cycle must exceed $F$. This applies also to paths joining from outside. Two further bounds will be used.

* If $b\ge2$ then $x_i>2F$. Write $x_i=2^d a-1$ with $a$ odd. The peak $P=3^d a-1$ is divisible by 4. The alternative start $(x_i-1)/2$ takes $d-1$ odd steps to $(P-2)/3$, then halves to $(P-2)/6$, an odd number. Its next step reaches $P/4$ on the cycle. Thus $(x_i-1)/2>F$.
* If $b$ is even then $x_{i+1}>3F/2$. Indeed $2^b x_{i+1}=P\equiv-1\bmod3$, so $x_{i+1}\equiv2\bmod3$ and $(2x_{i+1}-1)/3$ is a positive odd predecessor. That predecessor exceeds $F$.

## 2. Starting the search

If the mean exceeded $1/2$, form the partial sums of $W_i-1/2$ over one period, beginning with the empty sum. Rotate the list to start immediately after the last occurrence of the smallest partial sum. Every nonempty prefix of the resulting infinite repetition would then have strictly positive sum. Before wrapping this follows from using the last minimum, and wrapping adds the positive total of the period. In particular $W_0>1/2$, hence $F<x_0<2F$.

We test all such positive-prefix possibilities without assuming an upper bound on the period. At depth $j$ the already fixed transitions give a list of $j+1$ minima
$$
           x_i=z_i+s_i t,\qquad 0\le t\le T_*,\qquad t\in\mathbb Z
$$
with a common parameter, positive even strides and odd $z_i$. The newest stride is $s_j=2\cdot3^K$, where $K$ is the sum of the $j$ known odd run lengths. Initially $z_0=F+1,\ s_0=2,\ T_*=(F-2)/2$.

Use $U=10^6$. For each known run take the ceiling of $UW_i$ at $z_i$. For the newest site the run length is unknown, so use $\lceil UF/z_j\rceil$. These are simultaneous upper bounds by monotonicity. Prune if any prefix sum of the bounds is at most $U/2$ times its length. As the progression changes we recompute the bounds even at older sites.

## 3. Bounding the search before enumerating runs

Let $S$ be the upper sum through $j$, put $Z=z_j+s_jT_*$, and take $D$ to be the binary digit count of $Z+1$. Let $R=U(j+2)/2-S$. A possible next minimum must satisfy
$$
 x_{j+1}\le H=\begin{cases}
          \lfloor UF/R\rfloor & R>0,\\
          3^D & R\le0 .
       \end{cases}
$$
In the first case positive surplus through the next site would require $UF/x_{j+1}>R$. In the second, $2^d$ divides $x_j+1$ and $x_j+1<2^D$, so the peak is less than $(3/2)^D 2^D=3^D$.

**Safeguard against a hidden size assumption.** The checker asserts $H\le B=2^{130}$ at every expanded node **before** looking at the possible next runs. Initially the root is smaller than $B$. Thus by induction both endpoints of every necessary transition are in $(F,B]$. A failed assertion would invalidate this run of the proof. It follows that $d\le132$, and $2^b\le(3/2)^d(B+1)<2^{264}$, so $b\le264$ suffices.

The checker sorts pairs $(d,b)$ by $p/M$. It discards pairs whose image of $[F,B]$ misses $[F,B]$. At a node it skips slopes with $p(Z+1)<FM$ and stops when $p(z_j+1)>(H+1)M$, both safe since $0<q<M$. Within this range it also checks the exact endpoint inequalities.

## 4. Taking one step

For a pair $(d,b)$ in range, having an odd integral successor is exactly the condition
$$
               p(x_j+1)\equiv q+M\pmod{2M}.
$$
It forces $x_j+1$ to have exactly $d$ powers of 2 and the peak to have exactly $b$. Substituting the progression gives
$$
 t\equiv\left(\frac{q+M}{2}3^{-d}-\frac{z_j+1}{2}\right)3^{-K}
                    \pmod M.
$$
The checker forms all powers of the inverse of 3 modulo $2^{400}$, which covers every $M$.

Convert the two endpoint lower bounds of §1 to a lower bound on $t$ using the increasing affine formula. Let $r$ be the smallest nonnegative solution at or above it. If $r>T_*$ or the successor $y$ at $r$ exceeds $H$, the pair is impossible. Otherwise put $t=r+Mt'$ and continue with
$$
 \begin{aligned}
 z'_i&=z_i+s_i r,\qquad s'_i=s_iM\quad(0\le i\le j),\\
 z'_{j+1}&=y,\qquad s'_{j+1}=s_jp,\\
 T'_*&=\min\left(\left\lfloor\frac{T_*-r}{M}\right\rfloor,
                \left\lfloor\frac{H-y}{s_jp}\right\rfloor\right).
 \end{aligned}
$$
This exhausts the permitted parameter class and maintains the stride invariant. All tests are necessary for the putative infinite positive-prefix sequence. No transition needs a guess about future run lengths.

## 5. Replay

Run **node collatz/checks/minima.js** with BigInt support and no dependencies. Every pruning decision uses integers. A surviving prefix at depth 18 or a violated size or integrality check throws an error. The visits by depth beginning at zero were

~~~text
1 70 1724 15655 38537 126222 222857 332354 332638 242555 118940 41294 7678 67 1
~~~

There were **1,480,593 visits**, counting the root and immediately pruned nodes. No node with 15 listed minima was expanded. This rules out the positive-prefix sequence, proving (1) under the initial verification premise. Two implementations agreed at every depth. One inverted the newest odd stride factor by iterative refinement and imposed the lower cuts successively. The linked version uses powers of a single inverse and intersects the lower bounds before the congruence lift. They share the mathematical reduction. This is a computer-assisted argument without formal verification.

## 6. Translating (1) into the table

Write $\Delta(h,k)=h\ln2-k\ln3$. Choose positive integers $a,b,c,d$ with
$$
 ad-bc=1,\qquad \Delta(a,b)>0>\Delta(c,d).
$$
Then $(h,k)=s(a,b)+t(c,d)$ with integer $s,t$, and $s=hd-kc>0$ since $h/k>\ln3/\ln2>c/d$. If $h+k<a+b+c+d$ **or** $k<b+d$, then $t\le0$. Consequently
$$
              m>2F\Delta(h,k)\ge2F\Delta(a,b).
$$
For example the 230,671 row uses
$$
 (a,b)=(117811821968733231,74330983802537273),\qquad
 (c,d)=(9881527843552324,6234549927241963).
$$

Beginning with $2/1$ and $1/1$, the checker replaces the endpoint on the same side as the mediant by that mediant. Before an upper endpoint is replaced it records the bound for its pair, filtering the output to ordinary cutoffs above $10^{11}$ and minima bounds of at least 100. The determinant and both signs are checked. For $u=3,2$ respectively it encloses $\ln 2,\ln 3$ using
$$
    \ln\frac{u+1}{u-1}=2\sum_{j\ge1,\ j\ {\rm odd}}\frac{1}{j u^j}.
$$
It rounds down the 100 terms with $j<201$ in units of $2^{-260}$, adds one unit per term for the upper bound and encloses the remaining positive tail by $2/(201u^{201}(1-u^{-2}))$ rounded upward. Both ends give the same integer floor for every recorded $2F\Delta(a,b)$.

The [complete 52-row table](../data/minima.csv) includes the four integers certifying each row. It uses no list of surviving period candidates. The lower bounds weaken as the length grows, and an orbit escaping without closing would require a separate argument.
