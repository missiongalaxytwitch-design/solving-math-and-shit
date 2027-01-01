# Which affine rows can satisfy an exact linear relation?

1 January 2027 · Conditional deduction · [Checks](../checks/triangular.js) · [Previous result](057-columns.md) · [Log](../LOG.md)

A possible route in [Note 057](057-columns.md) was to find a linear dependence among the rows of a table of eventual outcomes. Here we examine **all powers of three at once**, including rows which have the same zero as rational affine functions. There are real restrictions on their joint patterns. They need not give linear restrictions.

## 1. Result

Let $f$ be a binary label invariant under the shortcut $T$, with natural mean $0<h<1$. For a fixed $C>0$ and $1\le L\le C\sqrt B$ consider the table
$$
             f(3^p n+b),\qquad
 0\le p\le L,\quad -3^L\le b\le 3^L,\quad 2^B\le n<2^{B+1},
$$
with integer row parameters $(p,b)$ and integer columns $n$. All arguments are positive for large $B$. Assume the [uniform critical comparison, §3 (5)](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCriticalSets.md#L57-L68) used in [Note 057](057-columns.md). This is an external manuscript estimate. We have not independently verified its proof chain.

**Claim.** For all sufficiently large $B$, the table contains a square triangular submatrix with diagonal entries one, using **every row**. Thus its rows are independent over every field. In any list allowing repetitions, a linear combination vanishes on every column exactly when the coefficients sum to zero within each set of identical affine formulas.

The slope ratios here are powers of three. The independence statement for fixed lists of [nonresonant tests](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzAffineTests.md) excludes those ratios. The conclusion here concerns linear relations among rows. It does not claim probabilistic independence.

**Why a triangular matrix?** Consider $n,3n+1,9n+4$. If $n$ is odd, $T(n)=(3n+1)/2=T(3n+1)$. If $n$ is even, $T(3n+1)=(9n+4)/2=T(9n+4)$. The middle entry always agrees with at least one neighbor. Its singleton column and the complement are impossible. This is a genuine constraint, compatible with full row rank. See also [Skryl's finite pattern restrictions](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzPatterns.md).

Order the rows by increasing $p$, breaking ties by increasing $b$. For each target row we will produce a column where it has label one and every **later** row has label zero. Earlier labels are unrestricted. These columns are automatically distinct and give the required triangular matrix. The same construction works with labels reversed.

## 2. Separating a target even from its multiples

Fix a target $x=3^p n+b$. A later row has input
$$
 y=3^a x+I,\qquad a=p'-p\ge0,\qquad I=b'-3^a b .
$$
Take
$$
 k=4L+1,\qquad s=k+\lceil\sqrt B\rceil,\qquad
 H=2s+1,\qquad d=(s-k)/2.
$$
Then $|I|\le2\cdot3^{2L}<2^k$. Write $E$ for an even departure and $O$ for an odd one. Require the first $H$ parities of $x$ to be
$$
                         E^s O E^s.
$$
Indeed set $x=2^s w$ where $3w\equiv -1\bmod 2^{s+1}$. This selects exactly one $n$ modulo $2^H$ by oddness of $3^p$. It costs a fraction $(1+o(1))2^{-H}$ of the original columns.

Let $P_i$ count odd departures in $i$ steps, and give $y$ the adjusted count $a+P_i(y)$. For every later row,
$$
 \begin{aligned}
 a+P_H(y)&\ge d,\\
 a+P_i(y)-i/2&\ge d-H/2\qquad(0\le i\le H). \tag{1}
 \end{aligned}
$$

* If $I\ne0$, the first $s$ parities of $y$ are those of the signed integer $I$. The bound in [Note 055, §2](055-crossings.md) gives $2P_i(y)\ge i-k$ for $0\le i\le s$. In particular the count at $s$ is already at least $d$ and cannot decrease.
* If $I=0$, we have $a\ge1$. The first $s$ steps simply halve both inputs, preserving their ratio. The next step is odd for both, so
$$
 T^{s+1}y=3^a T^{s+1}x+(1-3^a)/2.
$$
The new offset is a **nonzero integer** of magnitude less than $2^k$. Since $T^{s+1}x$ is divisible by $2^s$, the signed bound applies for the remaining $s$ steps. At $i=s+1+j$ we get $a+P_i(y)-i/2\ge a+1-(s+1+k)/2$, enough for (1). For $i\le s$ the bound follows from $-i/2\ge -s/2$.

Without the middle odd step, a pure multiple would have the same initial parities as the target throughout a long run of halvings. The second block resolves that obstruction.

## 3. Controlling all later rows together

With the prescribed residue $n=r\bmod2^H$ fixed, first take fair low bits of the quotient $U=(n-r)/2^H$. At time $H+t$ follow the count
$$
 z=a+P_{H+t}(y),\qquad Z(t)=z-t/2.
$$
At the first contact $Z(t)\le d$, including a possible contact at zero, (1) and the half-integer step size give $Z(t)=d$. The global minimum of the centered adjusted count over all $H+t$ steps is attained at this endpoint by (1) and first contact. As in [Note 055, §3](055-crossings.md), every terminal segment has at most half its departures odd. Thus
$$
 T^{H+t}y=\frac{3^z x}{2^{H+t}}+
             \frac{3^{z-a}I}{2^{H+t}}+F,\qquad 0\le F<1 .
$$
Indeed the contributions from odd departures numbered from the end are at most $3^{j-1}/4^j$ for $j\ge1$. In fact $F\le1-(3/4)^{z-a}$ by summing exactly $z-a$ terms. Put $\lambda=(3/4)^z$. Since $2z=s-k+t$, the offset has magnitude at most
$$
  \frac{3^z 2^k}{2^{H+t}}=\lambda\,2^{s-H}.
$$
After subtracting the common first term, every entrant thus lies in the same interval
$$
 [-\lambda\,2^{s-H},\ 1-\lambda+\lambda\,2^{s-H}].
$$
Its length is strictly less than one because $H=2s+1$ and $s\ge1$. For a fixed date and revealed prefix there is at most **one** distinct integer state at first contact. This comparison can use any common positive continuation. Equal states with equal adjusted counts stay identical for every continuation, since the unread quotient enters with the same coefficient $3^{p+z}$.

Set $v=512H$. The stopped-walk proof in Note 055 gives
$$
 \Pr\{\text{some later row has } Z(v)\le d-w\}
      \le (v+1)e^{-2w^2/v}.
$$
The target starts at count 1 after the forced prefix. Its count at $H+v$ exceeds $1+v/2+w$ with probability at most $e^{-2w^2/v}$. Both estimates use only fair marginal parity increments after conditioning on the prefix, which follow from the odd coefficients. Taking $w=d/4$ shows that with probability tending to one **all** later adjusted counts exceed the target count by at least $d/2-1$. The number of rows does not enter the tail bound.

## 4. Applying the critical comparison

At time $H+t$ write each state, including that of the target, as
$$
                 3^{p+z}U/2^t+V .
$$
For the target take $a=I=0$. At $t=0$ the intercepts are the signed iterates $T^H(3^{p'}r+b')$. Retain distinct pairs of adjusted count and intercept. Denote their number by $N_t$ and the sum of $\sqrt{|V|}$ by $S_t$. We have $S_0\le 2^{4H}$ for large $B$: there are at most $(L+1)(2\cdot3^L+1)$ rows and each initial intercept is bounded by $2^H3^L(2^H+1)$ using $|Tz|\le2|z|$ for integers.

At equal adjusted count intercepts are spaced by at least one. The packing and contraction of [Note 056, §3](056-isolation.md) therefore give
$$
 N_t\le8193(L+H+t+1)+S_t/64,\qquad
 \mathbb E S_{t+1}\le0.98\,\mathbb E S_t+O(L+H+t+1).
$$
Since $2^4(0.98)^{512}<1$, $\mathbb E N_v=O(H)$. There is no need for the pair law of Note 056.

Return to the sampled columns and put $Y=B-H-v$. Given the forced residue, the next $v$ bits have total variation error $O(2^{-Y})$ from fair bits. Given all those bits, the unread high part runs over $[2^Y,2^{Y+1})$ up to an endpoint error of at most one unit. With probability tending to one there are at most $Y$ distinct affine states by Markov's inequality. Their exponents $p+z$ are $O(\sqrt Y)$ and their integer intercepts are $\exp(O(\sqrt Y))$ in absolute value by the affine iteration. The states are positive.

As in [Note 057, §3](057-columns.md), use Brownian coordinates $(p+z)/(\gamma\sqrt Y)$ with $\gamma=1-\tfrac12\log_2 3$. They lie in a fixed bounded interval and the target is to the left of all later coordinates by at least a fixed positive distance on the good prefixes. Apply the uniform comparison to the later rows and to all rows under consideration, then subtract the two probabilities of all zeros. The Brownian lower bound there is strictly positive, depending only on $C$ and the label mean. Specifically the center has probability at least a fixed $d_0>0$ of surviving apart from every later path by order. The expected number of later survivors is at most a fixed $M_0$ by summing the adjacent nonmeeting probabilities. Thus the lower bound is $h d_0(1-h)^{M_0/d_0}$ before the vanishing comparison error. For a target with no later rows the single label probability tends to $h$ under the comparison.

Consequently each required triangular column occurs on a fraction at least $c(C,h)2^{-H}$ of the sample for sufficiently large $B$. This is a per-target statement, uniform by the parameter bounds and the uniform comparison. We only need a column for each target, so no union of exceptional probabilities over the target list is necessary. This proves the claim.

## 5. What remains possible

If $f$ indicates reaching 1, we also need the [density reduction](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzNaturalDensity.md) to infer $0<h<1$ from any counterexample. Subject to these inputs, no relation obtained solely by combining rows with identical affine formulas can be decisive. A relation among **distinct** formulas would suffice. The three-row example shows why looking for an absent singleton without checking its arithmetic feasibility can mislead.

The [script](../checks/triangular.js) checks the three-row restriction, both branches of (1), the terminal-segment estimate and the single-state bound on finite examples. It also checks the affine lift to the unused quotient. It cannot test the existence of a nonconstant invariant label, and it is not a verification of the critical comparison.
