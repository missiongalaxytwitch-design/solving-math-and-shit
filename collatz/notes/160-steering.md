# Choosing the low bits to merge a whole block

1 January 2027 · Working proof · [Constructor and verifier](../checks/steer.js) · [Log](../LOG.md)

A block of $D$ consecutive positive integers can be placed so that all its paths meet, with the same number of odd steps, in **$O(\log D)$ shortcut steps**. The placement can be chosen below a fixed power of $D$. In fact we can move several blocks at different scales together.

For the particular shifts used to certify convergence in [Note 158](158-shifted-blocks.md), a deliberately chosen shift needs a number of free bits comparable to the **longest original stopping time**. To make half the shifts work takes a number comparable to its **square**.

The two applications have different constraints. The freely placed block always exists. A shift in the second experiment has a prescribed long string of low zeros. Our construction for that experiment covers all starts within a given stopping-time budget. We do not know that every start has a finite budget.

## 1. Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on signed integers and let $J_t$ count odd departures during the first $t$ steps. Fix an integer $R\ge1$. Consider any nonempty subfamily of
$$
             3^j u+b,\qquad 0\le j\le R,\quad |b|\le2^R              \tag{1}
$$
with integral parameters. There exist $t=O(R)$ and $0\le r<2^t$ such that on substituting $u=2^t v+r$, **all** paths in the family have the same value after $t$ steps, as an identity in the unread integer $v$. Equivalently their final formulas are identical, including the adjusted exponents $j+J_t$. One can choose the bits deterministically in time polynomial in $R$ and the number of listed formulas. The full family may take exponential time in $R$ to list.

The minimum $t$ for the full family satisfies
$$
              (1+2\log_2 3)R-O(1)\ \le\ t\ \le\ C R .              \tag{2}
$$
We make no attempt to optimize the upper constant.

**Background.** [Paper 287, Theorems 1–2](https://rstation.ai/problems/collatz/papers/287) treats the minimum horizon for two starts and the largest block possible with a fixed number of odd departures. [Paper 374](https://rstation.ai/problems/collatz/papers/374) and [paper 124](https://rstation.ai/problems/collatz/papers/124) treat random shifts. We use the fair-bit viewpoint for part of the construction and actively choose bits for the rest. The pair estimates needed here are proved in [Note 157 §2](157-mixtures.md) and [Note 158 §3](158-shifted-blocks.md). We give the details of their use, including the dependence on offsets. No external density theorem or assumption about convergence is used.

## 2. Reducing the number of formulas

After $s$ low bits $r$ of $u$ have been chosen, write $u=2^s v+r$. Every current site is a formula $3^p v+a$ with $p=j+J_s$. Call these rows. Discard duplicates throughout. To choose a bit $e$, replace $v$ by $2w+e$ and take one shortcut. The new intercept is $T(3^p e+a)$ and the exponent increases by the parity $\xi$ of $3^p e+a$.

We adapt the integer spacing and fractional moment argument in [paper 374, equations (7)–(9)](https://rstation.ai/problems/collatz/papers/374). To measure the size of the offsets, subtract a common location scaled to each row:
$$
        z=a-3^p r/2^s,\qquad S=\sum_{\text{distinct rows}}
                                       \lceil\sqrt{|z|}\rceil .
$$
In this formula the low prefix includes all bits read so far, including any bits chosen deliberately. Under the next bit the exact update is
$$
                   z'=(3^\xi z+\xi)/2.
$$
For a fair next bit each parity separately is fair. Before discarding duplicates,
$$
 \mathbb E\lceil\sqrt{|z'|}\rceil
       \le \kappa\lceil\sqrt{|z|}\rceil+2,\quad
        \kappa=\frac{1+\sqrt3}{2\sqrt2}<0.97.
$$
Write $N$ for the current number of rows. At fixed $p$, different $z$ differ by nonzero integers, so for any positive integer $A$,
$$
        N\le (2A+1)(R+s+1)+S/\sqrt A.
$$
Take $A=40000$. The better of the two bits satisfies
$$
        S_{\rm next}\le 0.98 S+C_0(R+s+1).                           \tag{3}
$$
Initially $S\le 2^{O(R)}$. Thus $O(R)$ greedy steps leave $S,N=O(R)$. This part works even when the list initially has exponentially many members.

## 3. Leaving few ties to deal with

For two ordered rows $X=3^p v+a$, $Y=3^{p+d}v+b$ with $d\ge0$ put
$$
       I=b-3^d a,\qquad G=\sqrt{\frac{|I|}{1+3^d}} .
$$
This is unchanged on interchanging the rows and using the reciprocal slope ratio. For the signed exponent difference $D_i$ after $i$ more fair bits and the first date $\sigma$ at which the rows become identical, we use
$$
 \mathbb E|D_i|\le d+C(1+G),\qquad
 \Pr(\sigma>n)\ll (1+d+G)/\sqrt n.                                  \tag{4}
$$

For clarity, [Note 157 §2](157-mixtures.md) gives the first inequality and bounds the expected number of dates at zero before identity by $O(1+G)$. For the second inequality, the expected number of moves out of each integer level $l$ before $n$ equals
$\mathbb E|D_n-l|-|D_0-l|\le 2d+C(1+G)$.
Each stay at a nonzero $l$ has conditional mean length at most $2+\nu_2(3^{|l|}-1)$, where $\nu_2$ counts factors of two. Indeed staying for $j$ steps requires identical parities, hence equality of the two sites modulo $2^j$. With lower exponent first, the lower site is uniform modulo $2^j$ at entry. The resulting congruence has probability at most $\min(1,2^{\nu_2(3^{|l|}-1)-j})$. The valuation is 1 for odd $|l|$ and $2+\nu_2(|l|)$ otherwise, by successive factorization.

The sum of the stay bounds through $1\le|l|\le h$ is $O(h)$, by counting multiples of each power of two. Including one possible initial entry at each level, the expected time spent before identity in $|D_i|\le h$ through $n-1$ is $O(h(1+d+G))$. By the maximal inequality for the submartingale $|D_i|$, the chance of ever exceeding $h$ by time $n$ is $O((1+d+G)/h)$. Choose $h=\lceil\sqrt n\rceil$ and use the occupation bound divided by $n$ on paths that survive without exceeding $h$. This proves (4).

Now order all remaining rows by exponent. On neighboring pairs the sum of the gaps is $O(R)$. Also
$$
         G\le\sqrt{|z_X|}+\sqrt{|z_Y|}
$$
because the common location cancels in $I$. Thus the sum of $1+d+G$ over consecutive pairs is $O(R)$. Run another $R$ fair bits. By (4) the expected number of adjacent pairs in the original ordering still different is $O(\sqrt R)$. The number of distinct rows is at most this count plus one. By the expectation version of (3) we also have $\mathbb E S=O(R)$. We can choose a word with both quantities at most three times their respective bounds.

For the length proof $O(\sqrt R)$ rows suffice. The deterministic variant in §5 leaves $O(R/\log(R+2))$ rows and $S=O(R)$, which also suffice. The exponent range has width $O(R)$ at this point.

## 4. Steering the two extremes

Write $h=\lceil\log_2(R+2)\rceil$ and $L=A_1 h$ with a sufficiently large absolute integer $A_1$. Work first for sufficiently large $R$. We use stages which begin with $S\le2^{4h}$. All rows then have $|z|\le2^{8h}$. A stage has two parts.

**First part.** While all exponents are distinct, direct the unique extreme pair inward until the width drops $L$ or any two exponents coincide. Stop this part early also if a duplicate row is discarded. The order cannot change without a tie since increments are zero or one.

At width $d>0$, the extremes satisfy $Y=3^d X+I$. Within $1+\nu_2(3^d-1)$ bits we can make their parities differ. Indeed choose the unread integer to be 0 or 1 so that $Y-X$ is nonzero modulo $2^{1+\nu_2(3^d-1)}$. These two choices change $X$ by an odd amount. Identical parities throughout that time would contradict the chosen difference. Follow the trial bits up to the first differing step. At that step either bit still gives opposite parities, so take the bit making the lower exponent increase and the higher stay fixed. The width drops one unless we have already stopped for a tie or duplicate.

Provisionally suppose the width at the beginning of a stage is at most $R^2$. The sum of the above costs over at most $L$ consecutive positive widths is at most $4L+2h$, since each power $2^j\le R^2$ divides at most $L/2^j+1$ of them. The same budget covers a final partial attempt within those widths. Thus at most $5L$ bits are needed.

If we have a tie and no row was discarded, force the two tied rows together. For every bit, $1+|z'|\le 2(1+|z|)$. At the tie, the intercept difference $a$ in absolute value is therefore at most $2^{6L}$ for $A_1$ sufficiently large. It is an integer because the slopes agree. An even $a$ can be halved in one step. For odd $a$, take the smaller site even, then halve the new intercept $(3a+1)/2$ as long as it is even by choosing the left site even. Finally take the left site odd. As in [Note 157 §2](157-mixtures.md), the new equal-slope difference is
$$
                  a'=\frac{\operatorname{oddpart}(3a+1)-1}{2}.
$$
The cost is $\ell=1+\nu_2(3a+1)$ bits. When $a'>0$,
$$
       a'<3a/2^\ell\le 2^{-\gamma\ell}a,\qquad
                  \gamma=1-\tfrac12\log_2 3>1/5
$$
because $\ell\ge2$.
 The last reduction costs at most $\log_2 a+3$ bits at its own starting difference. Thus the entire first part takes at most $50L$ bits, allowing for the initial steering. It either drops the width by $L$ or removes at least one row. Stop the whole construction whenever only one row remains.

**Second part.** Restore small residuals with $K L$ fresh bits, for a large fixed integer $K$. After the first part each $|z|$ is at most $2^{52L}$. The one-row expectation estimate of §2 shows that for sufficiently large $K$ the expected $\lceil\sqrt{|z|}\rceil$ after these bits is bounded by an absolute constant per row. Thus the probability of $S>2^{4h}$ is $o(1)$.

For each row the number of odd steps on the fresh bits has the binomial law with parameters $K L,1/2$, since every current slope is odd. The probability **any** row deviates from $K L/2$ by more than $L/4$ is at most
$$
                     2N\exp(-L/(8K)).
$$
Choose $A_1$ sufficiently large **after** fixing $K$. Since $N=O(R)$ this tends to zero. We can therefore restore $S\le2^{4h}$ while increasing the width in this part by at most $L/2$.

**Budget.** Every stage that does not eliminate a row decreases the width by at least $L/2$. A stage that eliminates a row adds at most $51L$ to the width. There are at most $O(R/h)$ stages of the latter kind. Starting from width $O(R)$ the total possible increase is $O(R)$, validating the provisional $R^2$ bound by induction for large $R$. Hence there are $O(R/L)$ stages in all, each costing $O(L)$ bits. This proves the claimed length. For bounded $R$ simply steer until the first tie or duplicate, perform the finite tie reduction if necessary, and repeat. Each such round removes a row, so the finite set of small parameters can be absorbed in the constant.

## 5. Making the choices deterministic

This section provides a polynomial-time construction in the explicit input size and $R$. It is enough to establish the order bound. The example program below uses a faster heuristic for small cases.

In §2 compare the integer costs for both choices each time. In §4 the second part can be found even by exhaustive search over $2^{K L}$ words, which is polynomial in $R$ with a very large degree. To avoid any need to specify the finite exceptional range in an implementation, one can stop an unsuccessful search and fall back to the tie procedure at the end of §4. For example $K=2048$ and $A_1=2^{18}$ satisfy the displayed large-parameter estimates since $0.97^{2048}2^{26}<1$ and $A_1/(8K)=16$.

For §3 replace the random prefix of length $R$ by $n=h^2$ bits. Score an adjacent pair as a loss if either of the following happens.

* It is still distinct at time $n$.
* At any time through $n$ its exponent gap exceeds $h$ in magnitude or its normalized offset $G^2$ exceeds $2^{8h}$.

The expected number of losses is $O(R/h)$. For the first test use (4). For the gap test use the maximal inequality as in §3. For the offset test, [Note 157 §2](157-mixtures.md) gives $\mathbb E[G_{\rm next}\mid\text{past}]\le\kappa G+1$, so a union bound and Markov's inequality give $O((n+1)(G+1)2^{-4h})$ per pair in terms of initial $G$. All three estimates sum as claimed.

Conditional loss probabilities for each pair can be computed by a finite recursion. Orient with lower exponent first. Until a threshold is exceeded the state is the remaining time and the integers
$$
       0\le d\le h,\qquad |I|\le (1+3^h)2^{8h},\qquad Y=3^d X+I .
$$
The pair is identical at $(d,I)=(0,0)$. Each parity $p$ of $X$ has probability $1/2$ and $q=(p+I)\bmod2$ is the parity of $Y$. The successor has
$$
        d'=d+q-p,\qquad I'=(3^q I+q-3^{d'}p)/2 .
$$
For $d'=-1$ swap the rows, getting gap 1 and integral intercept $(1-3I)/2$. There are polynomially many states and probabilities have denominators dividing $2^n$.

For each next common bit use the actual row parities under that choice, and minimize the sum of conditional loss probabilities. Its average over the two choices is the previous sum, regardless of dependence between pairs. Keep tracking the original neighboring pairs, including duplicates if necessary. This leaves $O(R/h)$ rows. During the $h^2$ bits the residuals can grow by at most an exponential factor in $h^2$. Another $O(h^2)$ greedy bits from (3) restore $S=O(R)$, and no removed row can reappear. This gives the promised starting conditions for §4. Rational operations and integer comparisons, including ceilings of square roots, have polynomial bit cost.

## 6. Lower bounds and consecutive blocks

For any signed input $X$ with $J$ odd departures over $s$ steps write
$$
                T^s X=3^J 2^{-s}(X+C_X),\qquad
                C_X=\sum_{i=1}^J 2^{t_i}/3^i ,
$$
where $t_i$ are the increasing odd departure dates starting at date zero. Placing all odd dates last gives
$$
             0\le C_X\le 2^{s-J}(1-(2/3)^J)\le 2^s/6 .
$$
For the last bound check $J=0,1,2$ directly and use $2^{-J}\le1/8$ thereafter. If $Y=3^d X-I$, $I>0$, and the paths merge in $s$ steps with $J_s(X)=d+J_s(Y)$, then $C_Y=I+3^d C_X$ and $2^s\ge6I$.

Take the full family (1). A merging word needs at least $R$ bits just to close the initial exponent difference. Fix $l=R-1$. For the selected input $u$, choose $b_x\in[2^l,2^{l+1})$ so that $u+b_x$ starts with $l$ even steps. Choose $b_y\in[-2^l,-1]$ so $3^R u+b_y\equiv-1\bmod 2^l$, giving $l$ odd steps.
 At that date the sites satisfy
$$
 Y=3^{R+l}X-I,\qquad
 I=3^{R+l}b_x/2^l-3^l(b_y+1)/2^l+1 \ge 3^{R+l}+1 .
$$
Apply the preceding inequality with $s=t-l$ to get (2).

For **$D$ consecutive starts**, use $j=0,\ 0\le b<D$ in (1) with $R=\lceil\log_2 D\rceil$. The placement $u=2^t+r$ is positive and polynomial in $D$. All larger lifts by multiples of $2^t$ work as well. At this common slope, equal adjusted exponents mean equal counts of odd steps, hence also equal elapsed times for the ordinary rule with the extra halving counted separately.

Conversely any such counted merger has
$$
                t\ge (1+\log_2 3)\log_2 D-O(1).
$$
Indeed $D\le2^t$, since two inputs differing by $2^t$ cannot have the same endpoint at time $t$. For $D\ge3$ take $l=\lfloor\log_2(D-1)\rfloor-1$. Choose $x$ divisible by $2^l$ at a zero-based offset in $[2^l+1,2^{l+1}]$, and let $y=x-2^l-1$, also in the block. After $l$ steps $X=x/2^l$ and $Y=3^lX-(3^l+1)$, with odd counts 0 and $l$. Apply $2^{t-l}\ge6(3^l+1)$.

**Fixed odd-step budget.** In the terminology of [paper 287, Theorem 2](https://rstation.ai/problems/collatz/papers/287), let $D_{\max}(q)$ be the maximum block length for a common endpoint and exactly $q$ odd departures per start over all horizons. We get
$$
            2^{c q}\le D_{\max}(q)\le 2^{q+1}-1
                 \qquad\text{for all sufficiently large }q          \tag{5}
$$
with an absolute $c>0$. For the lower bound take $R$ a sufficiently small positive constant times $q$, rounded down.
 The resulting block of width $2^R$ merges by time $q$. Prescribe odd steps on the common path until the desired count is attained, using one new bit per step because the common slope is odd. For the upper bound a block of length $2^{q+1}$ needs at least $q+1$ steps and contains an integer congruent to $-1$ modulo $2^{q+1}$, already using $q+1$ odd steps. This also recovers the stated exponential upper bound directly.

## 7. The specific shifts that test convergence

Given any integer budget $B\ge1$, construct a word of length $s=O(B)$ for the $2(B+1)$ rows in (1) with $R=B$ and $b=1,2$. Call the selected residue $w$. Choose $m=\max(10,B,s)$ and $u\in[2^m,2^{m+1})$ such that
$$
                    3^{10m-\lfloor B/2\rfloor}u\equiv w\bmod 2^s .
$$
There is such a choice since the multiplier is odd. The choice uses $B$ alone.

Write $E_m(u,x)=T^{21m}(2^{20m}u+x)$. Simultaneously for every $1\le x\le2^m$,
$$
       \tau(x)\le B
        \quad\Longrightarrow\quad E_m(u,x)=E_m(u,1)
        \quad\Longrightarrow\quad \tau(x)\le20m .                   \tag{6}
$$
The second implication is [Note 158 §2](158-shifted-blocks.md). For the first, after $20m$ steps any such shifted input has the form
$$
       3^{10m+d}u+c,\qquad c\in\{1,2\},\quad
       -\lfloor B/2\rfloor\le d\le\lceil B/2\rceil .
$$
This follows by counting odd departures up to $\tau(x)$ and then alternating. The choice of $u$ makes these formulas agree after another $s$ steps, with agreement persisting for the remaining $m-s$ steps. Every $x$ with $\tau(x)\le B$ is covered since $x\le2^B$.

For $H\ge2$, put $R(H)=\max_{1\le x\le H}\tau(x)$ and let $m_{\min}(H)$ be the least admissible $m$ in Note 158 with even one passing shift for that width. Using infinity for no pass,
$$
                         m_{\min}(H)\asymp R(H).                     \tag{7}
$$
The lower bound follows from the certificate. For the upper bound take $B=R(H)$ when finite. This is an existence argument. One can also run (6) with doubling budgets, without first knowing $R(H)$, and stop on the first pass. We cannot guarantee that this search terminates for every $H$.

## 8. Reproduction

Run `node collatz/checks/steer.js`. The script takes greedy choices for the first $2R$ bits, then uses tie reductions and inward steering. It omits the averaging and restoration stages used to guarantee the asymptotic length. This quicker variant is for finding specific witnesses. It independently replays every original formula on two concrete lifts and checks the exponents and endpoints.

| Family | $R$ | Initial rows | Chosen bits | Final common exponent |
|---|---:|---:|---:|---:|
| Full signed range | 4 | 165 | 179 | 88 |
| Full signed range | 6 | 903 | 173 | 91 |
| Full signed range | 8 | 4,617 | 280 | 146 |
| Full signed range | 10 | 22,539 | 366 | 179 |
| Intercepts 1 and 2 | 32 | 66 | 293 | 149 |
| Intercepts 1 and 2 | 64 | 130 | 468 | 256 |
| Intercepts 1 and 2 | 128 | 258 | 915 | 499 |
| Intercepts 1 and 2 | 256 | 514 | 1,707 | 940 |

For the Note 158 experiment the script uses $B=50$. It finds 405 bits, rounds $m$ up to 416 for 16-step verification, and constructs $u$ by the congruence in §7. It then replays **all 262,144 shifted starts** independently of the budget argument. There are 61 different sites at date 8,320 and one at date 8,736. This particular shift catches many starts with $\tau>50$ as well. The earlier example used $m=1024$. Neither value is claimed minimal.

The main open question is whether there is a reason for the passing widths in (6) to be unbounded that does not already require control of the individual stopping times. A freely placed block as in §6 has no such implication. Indeed the proof makes no claim about the eventual destination of its common path.
