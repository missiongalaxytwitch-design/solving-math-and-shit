# The exact binary rank test and a bound on distinct rows

1 January 2027 · Finite identities, a counting proof and a conditional application · [Code](../checks/signatures.js) · [Log](../LOG.md)

Split a binary input into high and low digits. How much can the low digits change its eventual outcome as the high digits vary? We count the different formulas left after the low digits have been processed. This count is finite and independent of any conjecture about eventual convergence. Under the comparison in [Note 058](058-triangular.md), it would equal the actual rank of the table of answers if even one start failed to reach 1.

## 1. Exact row count before testing the labels

For $0\le r<2^m$ define its signature by
$$
            (j,b)=(P_m(r),T^m r).
$$
Here $T$ is the shortcut, $T(0)=0$ and $P_m$ counts odd departures. This is the formula for the entire row because
$$
                 T^m(2^m n+r)=3^j n+b. \tag{1}
$$
The offset satisfies $0\le b<3^j$. Indeed lifting the negative integer $r-2^m$ by $2^m$ adds $3^j$ to its final value, and negative integers stay negative. When $j>0$, $b$ is a unit modulo three after the last odd departure.

Let $A_m(j)$ count distinct signatures with count $j$ and let $R_m=\sum_j A_m(j)$. For any invariant binary label $f$, over any field,
$$
  \operatorname{rank}(f(2^m n+r))_{r,n}\le R_m.
$$
**Conditional equality.** Assume the comparison of Note 058 and $0<h<1$ for the natural mean of $f$. For columns $2^B\le n<2^{B+1}$ and $1\le m\le C\sqrt B$, equality holds for all sufficiently large $B$ by applying that note with $L=m$ to the distinct formulas in (1). The row relations consist exactly of combinations whose coefficients sum to zero within each signature. With the [density reduction](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzNaturalDensity.md), the basin of 1 would therefore have rank either 1 everywhere if Collatz holds, or exactly $R_m$ in this range if it fails.

The same statement works for any selected list of offsets $0\le r<2^m$ with its own signature count. A repeated signature is harmless. A dependence that survives deleting duplicates would be decisive for the basin along a sequence with $B\to\infty$ in the stated range.

## 2. Size of the finite table

Let $\kappa>1$ solve $\kappa\ln\kappa-(\kappa-1)\ln(\kappa-1)=\ln3$. Define
$$
 p=1/\kappa,\qquad \alpha=\log_2 3,\qquad
 \lambda=\log_2(p/(1-p)),\quad D=\alpha+\lambda,\qquad
 \beta=\alpha p,\qquad \eta=\frac{3\alpha}{2D}.
$$
Here $1/2<p<1$, $\beta=0.96538444\ldots$ and $\eta=1.06861969\ldots$. We will show
$$
 R_m\ll \frac{2^{\beta m}}{(m+1)^\eta},\qquad
 \lim_{m\to\infty}\frac{\log_2 R_m}{m}=\beta. \tag{2}
$$
The upper bound has a self-contained counting proof below. The matching exponential rate uses the uniform inverse cost bound in §5. There is no claim of a matching polynomial factor.

**Prior work.** [Lyapunov Weaver, *Critical barriers and memory costs in Collatz inverse dynamics*, Theorem 3 (7)](https://rstation.ai/problems/collatz/papers/150) gives the corresponding curved-barrier estimate for the least cost of an inverse word from a random unit. That estimate also leads to the upper bound by reversing a signature and dropping the last inverse move, whose child may be a nonunit. Below we give a direct proof on forward binary prefixes, using the same three-part walk principle. The counting argument needs no independence assumption about the eventual labels.

## 3. Counting paths with a prefix constraint

Keep only the **least** residue $r$ giving each signature at each length. The retained words, read from low bit to high bit, are closed under taking prefixes. If the low $t$ bits could be replaced by a smaller residue with the same signature, (1) would give the same state and count at $t$ with all higher bits unchanged. This contradicts minimality at length $m$.

The binary parity word through time $m$ is in bijection with the residue modulo $2^m$. At each step the two lifts have next states of opposite parity because the coefficient of the unread part in (1) is odd. We may therefore count retained **parity** words, again a prefix-closed family.

Give the parity symbols independent probabilities $p$ for an odd step and $1-p$ otherwise. This is just a weighting of a finite tree. If $j$ of the first $t$ symbols are odd, write $S_t=j-pt$. The defining equation for $\kappa$ says the binary entropy of $p$ is $\beta$, so a given prefix has probability
$$
                 p^j(1-p)^{t-j}=2^{-\beta t+\lambda S_t}.
$$
At most $3^j$ retained prefixes have this count. Consequently for every real $u$,
$$
 \Pr(\text{retained at }t,\ S_t\le u)
 \le \sum_{j\le pt+u}2^{D(j-pt)}
 \ll 2^{Du}. \tag{3}
$$

### A walk estimate used below

For this centered walk or its negative and any fixed $K\ge0$, the probability of staying above $-b-K\log_2(i+1)$ through times $1\le i\le n$ is
$$
                     O_K((1+b)/\sqrt{n+1})\qquad (b\ge0). \tag{4}
$$

For a constant barrier first suppose $b\le\sqrt n$, $n\ge1$. Stop on exiting $[-b,\sqrt n]$ or at time $n$. The stopped value has mean zero and lies in $[-b-1,\sqrt n+1]$. The chance of exit at the top is at most $(b+1)/\sqrt n$, and its second moment is at most $(b+1)(\sqrt n+1)$ by multiplying out the interval bounds. The mean stopped time is this second moment divided by $p(1-p)$, by the centered square martingale. Thus the chance of still being inside through time $n$ is $O((1+b)/\sqrt n)$. Larger $b$ needs only the trivial bound.

For the curved barrier let $\tau$ be the first time strictly below it and $u_i=\Pr(\tau>i)$. Stop at $\tau\wedge l$ for $l=\lfloor n/2\rfloor$. By the unit bound on overshoot,
$$
 \mathbb E[S_l\,1_{\{\tau>l\}}]\le
 b+1+K\mathbb E\log_2(1+\tau\wedge l)
 \le b+1+C_K\sum_{i=1}^l u_{i-1}/i .
$$
The same reasoning uses the reflected walk when needed. Conditional on survival to $l$, bound further survival by replacing the remaining barrier with its final, lowest value. Applying the constant case and using $u_l\log_2(n+1)\ll1+\sum_{i=1}^l u_{i-1}/i$ gives
$$
 \sqrt{n+1}\,u_n\le C_K\left(1+b+\sum_{i=1}^l u_{i-1}/i\right).
$$
Writing $w_n=\sqrt{n+1}\,u_n$, the summands become $w_{i-1}/i^{3/2}$. Iteration is bounded by a constant times $(1+b)\prod_{i\ge1}(1+C_K/i^{3/2})$, finite by summability. This proves (4).

## 4. A last-contact argument for the upper bound

Fix the final length $m$. Use the following barrier for $0\le t\le m$:
$$
 b_t=-\frac{3}{2D}\log_2\frac{m+1}{m-t+1}
      -\frac{2}{D}\log_2(1+\min(t,m-t)).
$$
It starts at zero, ends at $-r$ with $r=\frac{3}{2D}\log_2(m+1)$, and satisfies
$$
 |b_i-b_j|\le K\log_2(1+|i-j|)
$$
for an absolute $K$. Indeed the two variable log arguments $m-t+1$ and $1+\min(t,m-t)$ are positive, at least one and change by at most the time increment.

Consider a retained path ending at $S_m=-r+x$ with $x\ge0$. Let $t$ be its last date with $S_t\le b_t$. There is always such a date since $S_0=b_0$. Its prefix must be retained, costing probability at most $O(2^{Db_t})$ by (3). Given that prefix, write $l=m-t$. The remaining probability is bounded by
$$
                         O((1+x)(l+1)^{-3/2}). \tag{5}
$$
To see this, ignore any subsequent retention constraint. Split the remaining symbols into three consecutive pieces as equal in length as possible.

1. In the first piece, increments relative to $S_t$ must stay above $-K\log_2(i+1)$ at distance $i$ from $t$, since $S_t\le b_t$ and all later positions are above the barrier.
2. Read the last piece backwards with reversed increment signs. Its partial sums must stay above $-x-K\log_2(i+1)$, using the specified endpoint. These two tests use disjoint sets of symbols. Apply (4) to both.
3. For fixed outside pieces, the middle piece must give one exact sum. Its largest point probability is $O((l+1)^{-1/2})$ by the binomial formula and Stirling's bounds with $p$ fixed.

This proves (5), enlarging the constant for $l<3$. Multiplying and summing over the last dates uses
$$
 \frac{2^{Db_t}}{(m-t+1)^{3/2}}
 =\frac{1}{(m+1)^{3/2}(1+\min(t,m-t))^2}.
$$
We get a bound $O((1+x)(m+1)^{-3/2})$ for the retained probability at this exact endpoint.

Set $j_*=pm-r$. For $j=j_*+x$ with $x\ge0$, divide by the individual word probability to find
$$
 A_m(j)\ll 2^{\beta m-\alpha r}(1+x)2^{-\lambda x}.
$$
For $x<0$, the elementary bound $3^j$ gives $A_m(j)\le 2^{\beta m-\alpha r}2^{\alpha x}$. Summing both geometric tails, with the linear factor on the first one, proves the upper bound in (2). The pivot need not be an integer.

## 5. Matching the exponential rate

For every $a>\kappa$ and all large $j$, every ternary unit admits $j$ legal inverse odd moves of total cost at most $aj$. This is the uniform bound from [Skryl, finite inverse slope](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFiniteSlope.md). It also follows from the construction in [Note 054](054-reserve.md). In its §4 use a slope strictly between $\kappa$ and $a$, leaving room for the final correction and the small positive mixture in §5. The mean stays strictly below $a$, so the uniform average over sufficiently many steps supplies a word of cost at most $aj$ at every root.

Take $j=\lfloor m/a\rfloor$ and any unit $1\le b<3^j$. Each inverse move replaces $y$ by $(2^e y-1)/3$ for a positive integer cost $e$. The resulting positive odd input reaches $y$ in $e$ steps with exactly one odd departure. After $j$ moves of total cost $l\le m$ the input is strictly less than $2^l b/3^j<2^l$. Multiply by $2^{m-l}$ to insert initial halvings. This gives a residue with signature $(j,b)$. Hence $R_m\ge2\cdot3^{j-1}$. Taking the lower limit and then $a\downarrow\kappa$ proves (2).

## 6. What low-bit restrictions can and cannot certify

Here is a more local consequence of §1. Pick $t\le C\sqrt B$, $D_0\le2^t$ and $0\le r<2^t$. Use the $D_0$ rows $f(2^t n+r+i)$ for $0\le i<D_0$. Their rank under the same assumptions is exactly
$$
 \#\{(P_t(r+i),T^t(r+i)):0\le i<D_0\}.
$$
Indeed if $r+i$ crosses the binary block boundary the count stays the same as for the reduced residue and the intercept increases by $3^{P_t(r+i)}$. All intercepts are less than $2\cdot3^t$, covered by Note 058 with $L=t+1$.

Thus a prefix forces agreement on all high parts if the trajectories have merged in both state and count. Conversely, under the comparison and positive variance, even one pair still distinct in this sense forces some high part in the indicated octave to give different outcomes. For $f$ equal to the basin of 1, a way to finish would be to find infinitely many such unmerged prefixes on which all the outcomes can be proved equal throughout the corresponding octave. No such family is proved here.

## 7. Reproducing the counts

The [script](../checks/signatures.js) computes the signatures directly and by reversing parity words. For the latter start with a target $1\le b<3^j$ coprime to three and try every positive composition of total cost at most $m$ into $j$ parts. Require integrality at each move. The final child may be divisible by three, since the original input need not be a unit. Pad with initial halvings. Conversely every positive residue has this unique description by the positions of its odd departures, reading backwards. The zero residue supplies the only $j=0$ case.

For efficient enumeration the code takes the positions $1\le s_1<\cdots<s_j\le m$ of the odd steps counting from the **end**, then computes the unique $0\le b<3^j$ satisfying
$$
                  b\equiv\sum_{i=1}^j3^{i-1}2^{-s_i}\pmod{3^j}.
$$
This follows by successively undoing the inverse moves of cost $s_i-s_{i-1}$, starting with $s_0=0$. The code compares the entire multiplicity of each signature in both enumerations. It also checks prefix minimality and (1) on lifted inputs.

| Low bits | Inputs | Distinct signatures |
| ---: | ---: | ---: |
| 4 | 16 | 12 |
| 8 | 256 | 127 |
| 12 | 4,096 | 1,535 |
| 16 | 65,536 | 19,275 |

These are counts of formulas. Reading them as actual ranks needs the hypotheses in §1. The code verifies all 131,070 inputs over lengths one through sixteen. Its numerical values of the limiting constants are illustrative. Finite examples do not verify the asymptotic estimates or the rank of the unknown basin label.
