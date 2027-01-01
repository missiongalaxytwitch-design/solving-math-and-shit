# A finite test that discards early exits

1 January 2027 · Conditional criterion · [Integer checks](../checks/screen.js) · [Log](../LOG.md)

This test uses only the ordinary shortcut graph up to a linear height. It requires neither a search for a tilted minimum nor an orbit decision outside that graph. Its analysis does use [Note 076](076-representatives.md).

## 1. Procedure

For $Y=2^m$, $m\ge3$, use the shortcut $T(2a)=a$, $T(2a+1)=3a+2$. Include the initial state at time zero and measure height only at shortcut times.

1. Color each number through $6Y$ by whether it reaches 1 without leaving $[1,6Y]$. An exit or a repeated state before visiting 1 means failure in this finite graph.
2. For each $Y\le x<2Y$, keep the pair $x,3x$ only if both paths stay in the graph through time $\lfloor m/3\rfloor$.
3. Among kept pairs let $N_m$ count those where $x$ has the success color and $3x$ has the failure color.

**Conditional result.** With the manuscript inputs below,
$$
 \boxed{\quad\text{Collatz holds}\quad\Longleftrightarrow\quad
                   \liminf_{m\to\infty}\frac{\sqrt m}{2^m}N_m=0.\quad}       \tag{1}
$$
The limit actually exists under these inputs. The reverse orientation works as well. Normalize by the size of the **original** sample. Each retained count is a finite computation. The limiting assertion is still open.

In fact let $Y$ be any large integer, $L=\log_2 Y$, $H=hY$ with fixed $h\ge6$, and $t=\lfloor L/3\rfloor$. All comparisons with a real cap are equivalent to using its integer part. Let $x$ be uniform in $[Y,2Y)$. Write $S_j$ for both arms staying within $H$ through time $j$. Let $D$ be the true ordered disagreement and $D_H$ the corresponding finite-graph event.

We will prove
$$
 \sqrt L\,\Pr(S_t\cap D_H)\longrightarrow
      \sqrt{2(2-\log_2 3)/\pi}\ A(h)\,d(1-d),\qquad 0<A(h)<\infty ,          \tag{2}
$$
where $d$ is the natural density of starts reaching 1. This implies (1) by positivity of both invariant sets if any trajectory misses 1.

**Dependencies.** We assume the cited inputs in [Note 076 §2](076-representatives.md), especially [paper 374, Lemma 3](https://rstation.ai/problems/collatz/papers/374) for synchronization and [paper 355, general affine statement and §C1358](https://rstation.ai/problems/collatz/papers/355) for fixed-label disagreements. We also use the strict-arrival estimate through [Note 075 §3](075-transitions.md). Those underlying manuscript arguments have not been independently verified here. The finite calculation at the end needs none of them.

## 2. A late exit before the representative is rare

Write $G_H(x)$ for the capped answer and $b_H(x)$ for the answer using the **same** cap but starting at the tilted minimum $\Lambda(x)$ from Note 076. If the orbit visits 1, the tilted minimum occurs no later than that first visit. Thus $G_H\le b_H$. A difference requires an exit strictly before the tilted minimum. For a retained arm the first exit must also be later than $t$.

Let the minimum on this arm be at time $l$, writing $x_j$ for its trajectory. If at any time $p$ before the exit one had $x_p\le R=\lfloor Y^{1/18}\rfloor$, then
$$
                 2^{l-p}x_l^{16}\le x_p^{16}\le R^{16}.
$$
Since a single step at most doubles the state, every value from time $p$ through $l$ would be at most $R^{17}<H$, a contradiction.

Hence a changed arm belongs to the exceptional set of Note 075 (2) with source cutoff $6Y$, time $t$ and lower cutoff $R$. That estimate costs $O(Y^{-\epsilon})$ for some fixed $\epsilon>0$, even after restricting to either arm. Apply Note 076 (1) with cap $\lfloor H\rfloor$. We get
$$
                \Pr(S_t\cap(D_H\triangle D))=o(1/\sqrt L).              \tag{3}
$$
This controls changes on the kept pairs. We still need a lower bound on the fraction of **true disagreements** kept.

## 3. A fixed initial segment

Let $j$ be fixed. On a residue $r\bmod 2^j$, write $x=2^j u+r$. Then the two states at time $j$ are
$$
      3^p u+T^jr,\qquad 3^q u+T^j(3r),\qquad
      p=q_j(r),\quad q=1+q_j(3r),                                      \tag{4}
$$
where $q_j$ counts odd departures and $T(0)=0$ for evaluating offsets. Order the two expressions by smaller exponent first, breaking ties by arm order. The second is $3^a$ times the first plus an integer $b$, with $a=|p-q|$. Let $H_r^{(j)}$ be the capacity $H(a,b)$ of paper 355. This is the limiting mean absolute adjusted odd-count gap for a uniform binary input to this affine pair, starting the second count at $a$. The capacity is unchanged under the original reading order if the pair had to be reversed.

Put
$$
 M_r^{(j)}=\max_{\substack{0\le i\le j\\e\in\{1,3\}}}
               \frac{e\,3^{q_i(er)}}{2^i},\qquad
 w_r^{(j)}(h)=\max(0,\min(2,h/M_r^{(j)})-1).
$$

On this residue the kept interval has length fraction $w_r^{(j)}(h)$ up to $O_j(1)$ integers of endpoint error. Indeed each trajectory value is a fixed linear multiplier of $x$ plus a bounded offset. Applying paper 355 to the two forms (4), in the needed orientation, gives
$$
 \lim_{Y\to\infty}\sqrt L\,\Pr(S_j\cap D)
    =\sqrt{2(2-\log_2 3)/\pi}\ d(1-d) A_j(h),\quad
 A_j(h)=2^{-j}\sum_{r\bmod2^j}w_r^{(j)}(h) H_r^{(j)}.                     \tag{5}
$$
Use dyadic summation as in Note 076 §4 to pass from octaves of $u$ to fixed scaled intervals. If the length fraction is zero there is no main term.

The capacities are consistent on the two lifts of every residue. Conditional on the low bits, the first form in (4) has a uniform binary input because its slope in $u$ is odd. Conditioning the finite-time absolute gap expectation on the next bit and passing to the limit proves that the mean of the two child capacities equals the parent capacity. The weights $w$ only decrease on refinement. Therefore $A_j(h)$ decreases to some $A(h)\ge0$ and is bounded by $H(1,0)$.

## 4. Changing from a fixed time to a growing time

Let $\alpha=1/32$, $\lambda=(1+\sqrt3)/(2\sqrt2)<1$ and $F_i=1+i+(3/2)^{\alpha i}$. We give two uniform bounds for a word of length $i$.

* A crossing at step $i\ge1$ requires a large slope. With $i\le t$, formula (2) in [Note 074](074-shared.md) bounds the normalized additive correction by $2^i$. Thus for one of $e=1,3$, $3^{q_i(ex)}/2^i>h/7$ because $ex+2^i\le7Y$. Under uniform low bits each arm separately has fair parity words, and the expected square root of this slope is $\lambda^i$. The fraction of residues passing the slope test is $O(h^{-1/2}\lambda^i)$.
* Conditional on any residue of length $i$, the probability in the binary experiment of no counted fusion in the next $n$ steps is $O(F_i/\sqrt{n+1})$. To see this, in (4) the gap $a$ is at most $i+1$ and $|b|/3^a=O((3/2)^i)$. For the latter, expand each state as its slope times $x$ plus the affine addition. The slope terms cancel. The real additions are bounded by $\frac12\sum_{l<i}(3/2)^l$ on each arm. Apply [paper 374, Lemma 3](https://rstation.ai/problems/collatz/papers/374) after ordering the arms. The estimate for reaching equal counts involves $a$ and the subsequent fusion estimate involves $1+|b/3^a|^\alpha$. Splitting the time allowance in half gives the claim.

A true disagreement requires nonfusion through $t$. For crossing dates $j<i\le t/2$, multiply the two bounds with $n=t-i$. For $t/2<i\le t$ use the first alone. All necessary binary tests are events on $t$ bits, with total period error $O(2^t/Y)$ for their union. Consequently
$$
       \limsup_{Y\to\infty}\sqrt L\,\Pr((S_j\setminus S_t)\cap D)
                       \ll h^{-1/2}\sum_{i>j} F_i\lambda^i .            \tag{6}
$$
The tail tends to zero since $\lambda(3/2)^{1/32}<1$. Equations (3), (5) and (6) give (2) except for strict positivity.

## 5. Why the retained coefficient cannot vanish

We first bound $H_r^{(i)}\ll F_i$. After the residue is fixed, the signed adjusted count gap $Z_n$ is a martingale. The next parities are individually fair conditional on the past by odd slopes in the remaining binary input. Its increments are at most one in magnitude and vanish after fusion. Orthogonality of the increments and the second bound of §4 give
$$
      \mathbb E Z_n^2\le(i+1)^2+O(F_i\sqrt{n+1}).
$$
Since $Z_n=0$ after fusion, apply Cauchy–Schwarz to $|Z_n|$ times the indicator of nonfusion, then take the limit for fixed $i$. This gives the claimed capacity bound.

A drop in $w$ at depth $i$ requires a slope on one arm above $h/6$ before including its factor $e$, so its residue fraction is $O(h^{-1/2}\lambda^i)$ as before. The mean consistency and capacity bound now give
$$
            0\le H(1,0)-A(h)\ll h^{-1/2}\sum_{i\ge1}F_i\lambda^i .
$$
The capacity $H(1,0)$ is at least 1 by the martingale's initial mean. Thus $A(h)>0$ for sufficiently large $h$.

For any $h\ge6$ consider the residues starting with $k$ even steps on both arms, that is, $x\equiv0\bmod2^k$. They cost a factor $2^{-k}$, pass the initial comparisons, and reproduce the original two forms scaled down by $2^k$. Hence
$$
                       A(h)\ge2^{-k}A(2^k h).
$$
Taking $k$ large proves strict positivity including at $h=6$.

## 6. Small computations

Run **node collatz/checks/screen.js**. The script labels the finite graph and follows both arms separately to 1 as a check. The replay aborts on a step limit or unsafe integer. It is not needed in the proposed test. All arms in these samples eventually reached 1.

| $Y$ | Screen through step | Kept | Only original succeeds, all | Only triple succeeds, all | Only original succeeds, kept | Only triple succeeds, kept |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 512 | 3 | 284 | 191 | 56 | 80 | 56 |
| 4,096 | 4 | 2,047 | 1,849 | 206 | 352 | 180 |
| 32,768 | 5 | 15,815 | 14,671 | 1,658 | 2,499 | 1,332 |
| 262,144 | 6 | 120,553 | 117,396 | 13,343 | 15,966 | 9,488 |

At the largest tested size **25,454 temporary differences still pass the screen**. The asymptotic bound on their normalized frequency has no useful threshold here. Proving that the finite counts in (1) have vanishing normalized lower limit is the missing step. The table does not justify extrapolating to that conclusion.
