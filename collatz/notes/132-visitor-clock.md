# A finite visitor clock with a uniform error bound

1 January 2027 · Bounding two search parameters · [Integer checks](../checks/visitor-clock.js) · [Log](../LOG.md)

[Note 131](131-offsets.md) used three potentially unbounded quantities. We can bound two of them, the visitor's clock and the number of ternary digits to prescribe. The observation time on the original orbit remains unrestricted. The resulting bounds are large, and their main use is to state the quantifiers exactly.

## 1. A deadline

Write $T(2v)=v,\ T(2v+1)=3v+2$. Let $p_{R,t}(b)$ be the relative natural density of $n=b+2^t3^R k$, $k\ge1$, for which a smaller positive integer reaches $T^t n$. All parameters are integers, $b,R\ge1$, $t\ge0$. Write $p^{[L]}_{R,t}(b)$ when the visitor must arrive by clock $L$. The latter is an exact rational obtained by a finite search. For $s\ge1$ take
$$
                 L(t,R,s)=20(t+\lceil R\log_2 3\rceil+s+5).
$$
Then for every $b,R,t$,
$$
              0\le p_{R,t}(b)-p^{[L]}_{R,t}(b)\le 2^{-s}.          \tag{1}
$$

**Proof.** Write $J$ for the odd departures through $t$ steps from $b$, $G=3^J/2^t$. For $G<1$ the endpoint itself is smaller for all sufficiently large $k$. Assume $G\ge1$. A visitor word of length $l$ with $j$ odd departures requires $3^j/2^l\ge G$ by comparing slopes. Its legality costs at most $3^{J+R-j}$ in relative density since the endpoint varies in a progression of step $3^{J+R}$ and the word is legal in one class modulo $3^j$. This inequality remains true when the bound exceeds one. Equal slopes may be included.

Thus the cost for length $l$ is bounded by
$$
 3^R 2^t \, 2^{-l}\sum_{3^j\ge 2^l}\binom lj
 \le 3^R 2^t \rho^l,\qquad \rho=\frac{1+\sqrt3}{2\sqrt2}.
$$
The inequality weights the indicator by $(3^j/2^l)^{1/2}$. We have $\rho<96593/100000$, $\rho^{20}<1/2$ and $\rho/(1-\rho)<32$. Sum over $l>L$ to get (1), first at a finite cutoff and then by [Note 004 §1](004-third.md). No uniformity of the original natural-density limit in $t$ is needed.

## 2. A bounded list of ternary depths

Set $A_b=2^{48}b$ and $K_b=4(A_b+1)$. Consider the following condition on one start:
$$
 \exists R\in[1,K_b]\quad\forall t\ge0,\qquad
                      p^{[L(t,R,3)]}_{R,t}(b)\le 1/2.             \tag{2}
$$
An escaping positive orbit exists **if and only if** some $b$ satisfies (2).

Indeed, for the minimum selected in an escaping component in Note 131, the charge in that note uses only odd $w$. With $W(b)\le A_b$, it gives
$$
 \sum_{R\ge1}\sup_t p_{R,t}(b)
   \le\sum_{w\ {\rm odd}}\min(1,A_b^2/w^2)\le1+A_b.
$$
For the last inequality use decreasing rectangles of width two after the first term and integrate on the positive half-line. At least half the listed depths have $\sup_t p_{R,t}\le1/2$. Conversely if $b$ is eventually periodic then $G<1$ at some date, forcing probability one even with visitor clock zero at every depth. This gives the equivalence. By (1), every passing depth in (2) also has unrestricted probability at most $5/8$ uniformly in $t$.

The budget in (2) eliminates one infinite search without eliminating the unbounded time quantifier. The equivalence alone would also hold for shorter clocks by the direct descent on a periodic orbit. The purpose of (1) is to preserve a quantitative guarantee for visitors with no clock restriction.

## 3. A sublinear budget with ineffective constants

In fact a selected $b$ in an escaping component satisfies
$$
                     \sum_{R\ge1}\sup_t p_{R,t}(b)\ll b^{0.909}.   \tag{3}
$$
To see this, let $E$ be its entire component. Every $w\in E$ satisfies $2^{48}w\ge W(w)\ge W(b)\ge b$ and its entire forward orbit belongs to $E$. For all $X\ge1$ we claim
$$
                       \#(E\cap[1,X])\ll X b^{-0.091}.
$$
Use the constants $C,\epsilon$ of [Note 126 (1)](126-climbs.md). Fix a rational $0<d<\min(\epsilon/C,1/9)$. From each start $w$ take the earliest site $z$ minimizing $2^{di}T^i w$ over $i\ge0$. This minimum exists because $T^i w\ge1$. The number of arrivals through $X$ for fixed $z$ is $O_d(X/z)$ by [Note 108 §3](108-slopes.md). Here $z\ge b/2^{48}$ and $T^i z\ge2^{-di}z$ for all $i$. On $2^k\le z<2^{k+1}$ this implies the test of Note 126 through $Ck$ steps, giving $O(2^{0.909k})$ such targets. Summing the geometric series proves the claim.

Sum $\min(1,A_b^2/w^2)$ only over $E$, first through $A_b$, then in doubling intervals above it. The claim gives $O(A_b b^{-0.091})$ in total, proving (3). Hence any fixed exponent above $0.909$ suffices for the size of the list in (2) for sufficiently large selected $b$. We have no effective threshold for this improvement.

## 4. Checks and limit

Run **node collatz/checks/visitor-clock.js**. Each reverse branch tracks an affine site and the corresponding congruence for $k$. Equal slopes are resolved by their intercepts. Reversing the order of ternary digits turns the residue classes into intervals so their union can be counted exactly.

The program checks the radical and tail bounds by integer inequalities. It reproduces the eight finite-clock fractions in [Note 130](130-arrival-mass.md) and checks five deadline calculations. Three full-deadline examples are settled by the preliminary test, including $(b,t,R,s)=(31,5,2,12)$ at deadline 520. For $(27,4,1,8)$ the guaranteed deadline is 380. The computed fraction $566/6561$ there is only for clock 20. We have not exhaustively enumerated the long deadlines on the nontrivial examples. The full search can grow exponentially.

There is no finite upper bound here for the last observation time one would have to check. In particular, passing an initial segment of (2) is compatible with a later return to 1.
