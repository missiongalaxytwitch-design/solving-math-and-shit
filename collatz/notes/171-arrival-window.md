# Six missing arrival times and a threshold at every scale

1 January 2027 · Working proof · [Exact checks](../checks/arrival-window.py) · [Log](../LOG.md)

Suppose a start reaches 1 in exactly $N$ shortcut steps, eight of them odd. Ignoring all the added ones predicts a start of $2^N/3^8$. Look just below that prediction, within $2^{20}/3^8$ (about 160 integers). Require the start to be prime to three and the arrival to be the first.

For $N=22,\dots,13143$ exactly **six dates** fail this test. The list repeats forever with period 13,122.

$$
     3396,\quad 6294,\quad 9714,\quad 10530,\quad 10638,\quad 12468.
$$

Double the width and every $N\ge23$ works, with at least three starts per date. The example has an infinite analogue. For a growing number of odd steps we locate the exponential scale of the width needed to cover every late date. We can also count how often dates work below that scale.

## 1. The result

Use $T(x)=x/2$ on evens, $(3x+1)/2$ on odds. Let $J_N$ count odd departures. Write *unit* for a positive integer prime to three. Take any unit target $y$, integers $j\ge1$, $L\ge j$, and $N\ge L+2$. Count the unit starts $x$ satisfying

$$
\begin{aligned}
   &T^N x=y,\quad J_N(x)=j,\quad T^i x>y\quad(0\le i<N),\\
   &0<2^N y/3^j-x<2^L/3^j .
\end{aligned}                                                       \tag{1}
$$

Call the count $A(N)$. In ordinary Collatz time the arrival is at $N+j$ steps. The test depends on $L,j,y$, suppressed in the notation. The count is periodic in $N$ with $P=2\cdot3^j$ a period. The full list of counts over one period is the same up to rotation for **every** unit $y$.

Let $\mu$ be the mean, $f$ the fraction of dates with a positive count and $m$ the minimum in one period. Use binary logarithms and put

$$
 \theta=\log 3,\quad B(a)=a\log a-(a-1)\log(a-1),\quad
 B(\kappa)=\theta,\qquad \kappa=1.6417941207\ldots .
$$

The root is unique for $a>1$ by strict increase. Fix $a>\theta$ and take $L=\lfloor aj\rfloor$. As $j\to\infty$, with $E=B(a)-\theta$,

| Quantity | Estimate | Input |
|---|---|---|
| Mean, all $a>\theta$ | $\mu\asymp_a j^{-1/2}2^{Ej}$ | Elementary, §3 |
| Fraction, $\theta<a<\kappa$ | $f=2^{Ej+o(j)}$ | Inverse block bound, §4 |
| Fraction, $a=\kappa$ | $2^{-o(j)}\le f\ll j^{-1.06861}$ | Inverse blocks and signature count, §4 |
| Minimum, $a>\kappa$ | $m=2^{Ej+o(j)}$, hence $f=1$ eventually | Uniform inverse entropy, §5 |

At the boundary the mean tends to zero, yet **on dates that work**, the mean count $\mu/f$ grows at least as fast as $j^{0.56861}$. Counting paths and counting dates give different answers here.

Thus the threshold for the width in (1) is $2^{(\kappa-\theta+o(1))j}$ on the exponential scale, where $\kappa-\theta=0.05683162\ldots$. In fact there is a necessary polynomial factor as well, given in §4. We do not determine the exact threshold.

**Context.** [Note 161](161-land-blocks.md) constructs whole blocks of neighboring starts with prescribed arrivals. Here we vary the arrival date and follow a narrow interval tied to the affine prediction. The estimates use earlier work credited below. They have not been formally checked, and no claim of priority is intended.

## 2. Why one period covers every target

Read the inverse steps from $y$, doubling on a zero and taking $v\mapsto(2v-1)/3$ on a one when integral. If the ones occur at positions $1\le l_1<\cdots<l_j\le N$, substitution gives

$$
          3^j x=2^N y-b,\qquad b=\sum_{i=1}^j3^{i-1}2^{N-l_i}.      \tag{2}
$$

Integrality of the final value implies integrality at every stage. Indeed, reducing (2) modulo $3^i$ and cancelling the excess power of two gives the required prefix congruence. The inverse of an odd step produces an odd number. Positive intermediate integers stay positive. Distinct legal words give distinct starts by forward determinism.

The size restriction is exactly $b<2^L$. Thus $l_1>N-L$. Drop the initial $N-L$ doublings from the word, leaving positions $s_i=l_i-(N-L)$ in the last $L$ bits. The coefficient is now $b=\sum_i3^{i-1}2^{L-s_i}$, independent of $N$.

Strict arrival follows for free. Write $W_t=2^t/3^{k_t}$ with $k_t$ ones through reverse time $t$. The reverse site equals

$$
 W_t\left(y-\sum_{l_i\le t}\frac{1}{3W_{l_i}}\right).
$$

The entire sum is $b/2^N<2^{L-N}\le1/4$. At each one we have $W_t>4/3$, so the site exceeds $(4/3)(y-1/4)\ge y$. Every zero doubles the preceding site.

Finally the requirement that $x$ be a unit amounts to

$$
         2^N y\equiv b+3^j\quad\text{or}\quad b+2\cdot3^j
                                      \pmod{3^{j+1}}.                \tag{3}
$$

Both residues are units. The order of 2 modulo $3^{j+1}$ is $2\cdot3^j$. Indeed $4-1$ contains just one factor of three and cubing a number congruent to 1 modulo three increases the valuation of its difference from 1 by exactly one. Thus $2^N y$ visits all units once per period, proving both the period and the rotation statement.

## 3. The mean needs no inverse entropy theorem

Write $C_{L,j}$ for the number of $L$-bit words of weight $j$ with $b<2^L$. Each contributes at exactly two positions by (3). Hence

$$
                \mu=C_{L,j}/3^j,\qquad C_{L,j}\le\binom Lj .       \tag{4}
$$

In fact $C_{L,j}\gg_a\binom Lj$. Fix $\theta<c<a$ and reserve $g$ leading zeros for a sufficiently large constant $g$. On the remaining $n=L-g$ bits, at least a fraction $(n-cj)/n$ of words of weight $j$ have $t-ck_t\ge0$ at every prefix $t$, now counting from the end of the reserved zeros.

To see this, repeat a word cyclically and let $S_t=t-ck_t$. Then $S_{t+n}=S_t+n-cj$ with $n-cj>0$ for large $j$. The future minimum $M_t=\min_{u\ge t}S_u$ increases by at most one per step and by $n-cj$ over a period. Each positive increase gives a starting position with $S_t=M_t$, hence a good cyclic shift. Count all rotations with multiplicity to get the fraction.

For a good shift $s_i\ge g+ci$. Therefore

$$
        b/2^L\le 2^{-g}\sum_{i\ge1}3^{i-1}2^{-ci}<1
$$

for fixed $g$ large enough. Since $\binom{L-g}j\asymp_a\binom Lj$, this proves the lower bound. Stirling's formula in (4) gives the stated mean.

## 4. Scarcity below the threshold

The upper bound $f\le\mu$ suffices below $\kappa$. To sharpen it at $\kappa$, use [Note 059 §§2–4](059-signatures.md), including the curved barrier argument credited there to [Lyapunov Weaver](https://rstation.ai/problems/collatz/papers/150). The number $R_L$ of pairs $(J_L(r),T^L r)$ on $0\le r<2^L$, extending $T(0)=0$, satisfies

$$
 R_L\ll 2^{\beta L}(L+1)^{-\eta},\qquad
 \beta=\theta/\kappa,\qquad
 \eta=\frac{3\theta}{2(\theta+\log(1/(\kappa-1)))}=1.06861969\ldots .
$$

For a legal suffix, reduce its starting value modulo $2^L$. This preserves the word and changes the endpoint by a multiple of $3^j$, by (2). Thus each occupied residue of $2^{N-L}y$ modulo $3^j$ occurs among these signatures. Each has three lifts to the next modulus, so

$$
                   f\le \frac{3R_L}{2\cdot3^j}.                   \tag{5}
$$

This proves the boundary upper bound. For **any** $L\ge j$ giving full coverage, (5) requires

$$
 L\ge\kappa j+(\eta/\beta)\log j-O(1),\qquad
 2^L/3^j\gg 2^{(\kappa-\theta)j}j^{1.10693}.
$$

For the lower bound on $f$ take $\theta<b_0<a\le\kappa$ and a large fixed integer $J$. Use reverse blocks of length $e=\lfloor b_0 J\rfloor$ with exactly $J$ ones, taking all $\binom eJ$ choices. We have $e>\theta J$ and $\binom eJ<3^J$ for large $J$, by $B(b_0)<\theta$.

Concatenate $\lfloor j/J\rfloor$ such blocks and a fixed word of $j\bmod J$ ones. Reserve $g$ leading zeros and pad the end with zeros to reach length $L$. The available slack grows linearly in $j$. For any block of length $e$ with $J$ ones, its local contribution to $b/2^L$ before scaling is at most $C_J=\sum_{i=1}^J3^{i-1}2^{-i}$. Each preceding complete block multiplies it by $\rho=3^J2^{-e}<1$. The shorter last word obeys the same local bound. Choose $g$ fixed so $2^{-g}C_J/(1-\rho)<1$.

By [Note 155 (2)](155-entropy-split.md), the maximum number of these words at any one root modulo $3^j$ is $2^{o(j)}$. This is the unweighted maximum estimate, developed there from [Plasma L14301](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index.md). The count cap $J$ stays fixed and each block contributes a factor $\max(1,\binom eJ/3^J)=1$. The fixed zeros and remainder add no factor. Legality at the root $2^{N-L}y$ is equivalent to the congruence in (2) modulo $3^j$.

Each word still supplies two lifts in (3). Thus

$$
              f\ge 3^{-j}2^{-o(j)}\binom eJ^{\lfloor j/J\rfloor}.
$$

First take $j\to\infty$, then $J\to\infty$, then $b_0\uparrow a$. This proves the lower exponent, including at $a=\kappa$.

## 5. Coverage above the threshold

Here we use the uniform inverse entropy argument of [Skryl](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md), also developed in [Notes 050 §§2–3](050-abundance.md), [053](053-carry.md) and [054](054-reserve.md). For $b_0>\kappa$ and $\epsilon>0$, arbitrarily large fixed $J$ are available such that every unit admits at least

$$
                 2^{J(B(b_0)-\theta-\epsilon)}
$$

legal lists of $J$ positive labels $u\mapsto(2^d u-1)/3$ ending at a unit and of total cost at most $(b_0+\epsilon)J$. This is the count before the tilted-minimum application in Note 050. Its restriction $b_0<16\theta/15$ is needed only for that application. Note 054 supplies the entropy input for every $b_0>\kappa$. The transfer and bounded subblock argument in Note 050 use the mean and entropy bounds, with errors chosen small enough after conversion to bits. The starting unit can be even, since legality and the output unit condition depend only on ternary residues.

Choose $\kappa<b_0<b_0+\epsilon<a$ and $e=\lceil(b_0+\epsilon)J\rceil<aJ$. Turn each list into a block of $e$ bits, using $d-1$ zeros and a one per label followed by enough zeros to fill the block. The positions of the ones recover the labels. Padding preserves the unit condition. As in §4, put $g$ leading zeros before all blocks, choosing them so the geometric error bound is less than one. For the last $j\bmod J$ labels use any unit-preserving choices of cost at most six each. These exist since 2 generates the units modulo nine. The same $C_J$ bounds their contribution. Fill all leftover places with zeros.

Starting at $2^{N-L}y$, each complete block offers the stated number of choices at the actual current root. Each final word gives a different unit $x$ in (1). Hence

$$
 \liminf_{j\to\infty}\frac{\log m}{j}\ge B(b_0)-\theta-\epsilon.
$$

Let $b_0\uparrow a$ with $\epsilon\downarrow0$. The mean upper bound finishes the proof.

## 6. What this gives on the infinite set of integers

Fix $a>\kappa$ and sufficiently large $j$. At **each** $N\ge L+2$, put $Q=2^N/3^j$ and $D=2^L/3^j$. For every unit $y$, put its starts from (1) in increasing order. Taking the $i$th start for each $y$ gives a map $S_i$ defined on **all** positive units for $1\le i\le m$. These maps have disjoint images and satisfy

$$
               T^N S_i(y)=y,\qquad Qy-D<S_i(y)<Qy .
$$

Each map is strictly increasing because $D\le Q/4$. They can be composed arbitrarily often. In particular for any fixed sequence of indices, if $y_0=y$ and $y_t=S_{i_t}(y_{t-1})$, then $Q^{-t}y_t$ converges within $D/(Q-1)$ of $y$ by the geometric series. Distinct initial units remain separated in the limit, since the errors are one-sided and $D/(Q-1)<1$ for large $j$.

Every copy preserves the future of its destination. This is also the limitation. A hypothetical failing unit would receive the same supply of predecessors as a successful unit in the sense of the uniform minimum. The argument does not show that two different destinations meet. A sharper question is whether the *first* width giving full coverage differs from the necessary lower bound in §4 by only a bounded factor.

## 7. Reproduction

Run **python collatz/checks/arrival-window.py** with assertions enabled. The script enumerates coefficients and compares 78 tables to an independent forward enumeration on 131,070 binary inputs through length 16. It tests 6,960 actual dates by scanning the open intervals and following the trajectories. It also replays all six missing dates above for $y=1$.

| $j$ | $L$ | Dates per period | Occupied dates | Minimum | Maximum |
|---:|---:|---:|---:|---:|---:|
| 3 | 5 | 54 | 8 | 0 | 1 |
| 8 | 13 | 13,122 | 40 | 0 | 1 |
| 8 | 16 | 13,122 | 5,632 | 0 | 5 |
| 8 | 20 | 13,122 | 13,116 | 0 | 33 |
| 8 | 21 | 13,122 | 13,122 | 3 | 49 |
| 10 | 20 | 118,098 | 62,579 | 0 | 8 |

The finite checks test the counting formula and examples. They do not verify the entropy inputs, estimate their onset, or decide convergence.
