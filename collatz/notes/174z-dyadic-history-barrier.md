# Dyadic inverse-history barriers and an exact excess-depth sieve for energy roots

1 January 2027 · [Exact checker](../checks/dyadic-history-barrier.py) · [Log](../LOG.md)

[Note 174y](174y-component-energy-frontier.md) gives a compactified maximizer in a hypothetical escaping component. If the maximum over ordinary rays is attained, its earliest vertex must be a multiple of 3. We now give necessary tests for those finite roots. We also prove a limitation of finite tests: explicitly **convergent** positive integers can have arbitrarily long initial histories that are uniquely optimal even among histories arbitrarily *deeper* than the observed prefix.

Notation and finite row optimization are from [Wang, *Optimal Inverse Histories and Component Energies for the Collatz Map*, v1, 27 December 2026](https://hexagonmath.org/2612.09500v1), §§2, 5.3, 8, and [*Digit Laws for Record Inverse Histories*, v1](https://hexagonmath.org/2612.08529v1), §2. Their current v1 records were inspected. We use the elementary affine-word and periodic-row facts, not the digit asymptotics. The dyadic surrogate argument, explicit long-lived convergent examples, and excess-depth root reduction below are separate working deductions; no priority claim. The linked Lean project for Wang's numbered results was reviewed in the previous increment, not rebuilt here.

## 1. A dyadic surrogate bound for arbitrary inverse rows

Write $U(x)=(3x+1)/2^{a(x)}$ on positive odds. For a positive gap word $w=(a_1,\dots,a_k)$ write its forward affine map as $g_w x+h_w$, where $g_w=3^k/2^{S_w}$ and $S_w=\sum a_i$. Its empty word has intercept zero. For any positive odd target $y$ put
$$
 H_n(y)=\max_{\substack{w\text{ legal into }y\\ |w|\le n}}h_w,
 \qquad M_d=(3/2)^d-1 .
$$
All $h_w\le M_k$, by monotonicity of the positive affine maps and $a_i\ge1$; equality occurs only for the all-one word. A legal inverse word at a positive odd target depends only on its target's residue modulo $3^k$: the predecessor $(2^a y-1)/3$ is a positive odd integer whenever the numerator is divisible by 3. Subsequent congruences divide the precision by one ternary digit. This yields the known period $3^n$ of $H_n$ (use the odd lift of a residue).

**Dyadic barrier.** Suppose a nonnegative dyadic rational $q$ is written with reduced denominator $2^d$, and
$$
 q\ge M_d,\qquad y\equiv q\pmod{3^n}\quad\text{in }\mathbb Z[1/2].
$$
Then
$$
 \boxed{H_n(y)\le q.} \tag{1}
$$
For $q>M_d$ all intercepts of legal words of length at most $n$ are strictly below $q$. When $q=M_d$ and $d\le n$, the all-one word of length $d$ is legal at $y$, uniquely achieves equality, and $H_n(y)=M_d$.

**Proof.** Let a legal word $w$ ending at $y$ have length $k\le n$ and $h_w\ge q$. Apply its inverse maps to the formal dyadic target $q$. Each inverse intermediate belongs to $\mathbb Z[1/2]$, because the actual intermediates at $y$ are integers and the difference after $i$ inverse steps is a power of 2 times $(y-q)/3^i$. If the reversed cumulative exponent $S_i<d$, the intermediate has reduced denominator $2^{d-S_i}$: multiplication by $2^{a}$ and subtraction of 1 preserve its odd numerator as long as the denominator is nontrivial. Once $S_i\ge d$, all subsequent intermediates are integers.

If $S_k<d$, then $k<d$ and $h_w\le M_k<M_d\le q$, a contradiction. Otherwise let $i_0$ be the first inverse index with $S_{i_0}\ge d$ (take $i_0=0$ if $d=0$). Then $i_0\le d$. The last inverse source is nonpositive because $h_w\ge q$ and $g_w>0$. Consequently the integer intermediate at $i_0$ is nonpositive as well: a forward affine step $t\mapsto(3t+1)/2^a$ from a negative integer is negative; from zero it is positive but **not an integer**, so zero cannot be followed by another integral intermediate. The forward segment from the intermediate at $i_0$ to $q$ has at most $d$ steps. Starting at a nonpositive real, each successive value is bounded above by the corresponding all-one iteration from zero (monotonicity, and all those comparison values are nonnegative). Therefore $q\le M_{i_0}\le M_d$. Equality requires $q=M_d$, the integer intermediate at $i_0$ equal to zero, $i_0=d$ and all its subsequent forward gaps equal to one. No inverse of zero belongs to $\mathbb Z[1/2]$, since it would be $-1/3$. Thus $k=i_0=d$ and the word is exactly all ones (including the empty case $d=0$). Its legality at $y$ follows from its formal word at $M_d$ with source zero and the congruence modulo $3^n$: the actual inverse yields an odd integer and is positive, as are all inverse steps from a positive odd target. This proves (1) and the uniqueness assertion. ∎

This supplies a cheap explicit row envelope. For each $0\le d\le n$, take the least integer $b\ge3^d-2^d$ congruent to $2^d y$ modulo $3^n$. Then $q=b/2^d\ge M_d$ (if the denominator reduces, the barrier only becomes weaker). Hence
$$
 H_n(y)\le
 \min_{0\le d\le n}\left[M_d+
 \frac{(2^d(y+1)-3^d)\bmod 3^n}{2^d}\right]. \tag{2}
$$
Include the ordinary all-word bound $M_n$ if desired. In particular the $n+1$ residue classes $y\equiv M_d\pmod{3^n}$, $0\le d\le n$, have exactly known unique optima, even when the optimum is much shorter than $n$. The classes are distinct by the valuations of $M_d+1$, including residue $-1$ at $d=n$. The bound is a finite-precision certificate, not an estimate uniform in the infinite-depth limit at a fixed target.

## 2. Arbitrarily long-lived, genuinely convergent optimal histories

Let $x$ be positive odd with $3^R\mid x$ and first $J$ odd gaps all one. Then
$$
 y_j=U^j x=(3/2)^j x+M_j\equiv M_j\pmod{3^{R+j}},\qquad 1\le j\le J .
$$
Equation (1) now proves simultaneously
$$
 \boxed{H_{j+R}(y_j)=h_j(x)=M_j,
 \quad\text{the history from }x\text{ uniquely wins},\quad 1\le j\le J.} \tag{3}
$$
Thus even when allowing $R$ *extra* odd steps for competing histories at every tested endpoint, there is no improvement. This is stronger than merely setting a record at each length $j$, which is immediate from the all-one word. Both $J$ and $R$ are arbitrary.

There are explicit *convergent* $x$ of this type; no Collatz assumption or use of the numerical verification floor is needed. Choose an even exponent $a\ge2$ satisfying
$$
 2^a\equiv3^{J+1}2^{-J}-2\pmod{3^{J+R+1}}. \tag{4}
$$
The right side is 1 modulo 3. Powers of 2 run through every unit modulo $3^k$ (order $2\cdot3^{k-1}$): starting with order 2 at modulus 3, the binomial expansion of $2^{2\cdot3^{k-1}}=(1+3)^{3^{k-1}}$ shows its difference from 1 has valuation exactly $k$, proving the inductive order lift. Thus an even exponent exists and may be increased by the order. Put
$$
 x=\frac{2^J(2^a+2)}{3^{J+1}}-1 .
$$
Equation (4) ensures integrality and divisibility of $x$ by $3^R$. The numerator after factoring $2^J$ has binary valuation one (for $a\ge2$), so $v_2(x+1)=J+1$. Hence the first $J$ odd steps have gap one, and their last value is $(2^a-1)/3$, which goes to 1 in the next odd step. Increasing $a$ enough makes $x$ arbitrarily large. This is an explicit negative result for any uniform lookahead/depth test based only on the absence of better finite inverse histories along a fixed number of observed prefixes. It does not refute Wang's infinite permanent-winner criterion; all these examples become nonpermanent.

## 3. An exact excess-depth reduction for a finite energy root

Assume the maximal escaping-component energy $F_D$ of Note 174y is attained at $x$. Then $3\mid x$. At $y=Ux$, its immediate predecessor must use the minimal legal gap $a=1$ if $y\equiv2\pmod3$ and $a=2$ if $y\equiv1\pmod3$: otherwise a smaller positive odd predecessor of $y$ gives strictly larger energy on its one-step history, contradicting the maximum after attaching the same future. More generally,
$$
 H_n(y)=2^{-a}\quad\text{for every }n\ge1 \tag{5}
$$
is necessary, because any larger intercept gives higher finite past energy $\log(y/(y-h))$, and hence greater total forward energy after adding the common escaping future. These necessary restrictions apply only if the supremum is attained on a forward ray, not to a maximizing two-sided path.

Write $r=v_3(x)\ge1$, $x=3^r u$, $3\nmid u$. The other immediate predecessors of $y$ are exactly
$$
 p_k=4^k x+t_k,\qquad t_k=(4^k-1)/3,\qquad k\ge1 ,
$$
with gaps $a+2k$. Among histories via $p_k$, an intercept larger than $2^{-a}$ exists precisely when the intercept of its past into $p_k$ exceeds $t_k$, since
$$
 (3h+1)/2^{a+2k}>2^{-a}\iff h>t_k .
$$
The branch via $x$ is a leaf and cannot be lengthened. Because $p_k\equiv t_k\pmod{3^r}$, an inverse history of length at most $r$ into $p_k$ has the same intercept as an actual history into the positive odd number $t_k$ (whose intercept is strictly below $t_k$). Thus any improving history must have more than $r$ inverse steps before its final edge to $y$.

More precisely, for an excess depth $s\ge0$, set $n=r+1+s$. In any competing history with past into $p_k$ of length greater than $r$, retain the last $r$ of those steps. At target $t_k$ they form a legal word of length $r$ from a positive odd $z$, so necessarily $U^r z=t_k$; write their division count as $S_r(z)$. At target $p_k$ its actual source is
$$
 z'=z+2^{S_r(z)+2k}u .
$$
If the common word has gain $g$ and intercept $h_r$, then $t_k=g z+h_r$. Prepending a history of length at most $s$ changes the full intercept to $h_r+g h$. Hence it beats $t_k$ iff $h>z$. Since $H_s\le M_s$, only positive odds $z<M_s$ can serve. Conversely every such $z$ with $U^r z=t_k$ and $H_s(z')>z$ produces a legal improvement by appending the transported last $r$ steps and the final edge. We have the exact reduction
$$
\boxed{
 H_{r+1+s}(y)>2^{-a}\iff
 \exists\ z\text{ odd},\ 1\le z<M_s,\ k\ge1:
 \quad U^r z=t_k,\quad H_s(z+2^{S_r(z)+2k}u)>z .
} \tag{6}
$$
The right side enumerates only the small positive starts below $M_s$, independent of the valuation $r$, and determines $k$ from each actual endpoint, rather than enumerating a depth-$r$ ternary tree. The bounded-depth comparison on the right depends only on $u\bmod3^s$. Neither (5) nor (6) assumes arbitrary convergence.

Some exact consequences:

* For $s\le1$, $M_s<1$ and no improvement is possible. Every minimal-gap leaf has $H_{r+2}(y)=2^{-a}$.
* For $s=2$, the only candidate is $z=1$, necessarily $k=1$ with $S_r(1)=2r$. The only length-at-most-two word with $h>1$ is the two-gap-one word (intercept $5/4$), legal in residue $5/4\equiv8\pmod9$. Consequently the **first** improving depth is exactly $r+3$ iff
$$
 \boxed{4^{r+1}u\equiv7\pmod9.} \tag{7}
$$
Otherwise even that depth does not improve. This excludes one of the six unit residues for each valuation.
* Without restricting $r$, the full depth-13 row table excludes $68,262$ of the $177,147$ equally represented classes of $x$ divisible by 3 modulo $3^{12}$, for either permitted minimal-gap case: 38.53% (decimal display). Indeed $H_n((3x+1)/2)=2H_n((3x+1)/4)$ as congruence rows, since shifting the last exponent from odd $a\ge1$ to even $a+1\ge2$ transports the same predecessor classes and divides the intercept by two. The fractions of surviving root residues at depth $4,8,12,13$ are respectively $8/9,505/729,36914/59049,108885/177147$. Those are exact finite-depth exclusions, not an infinite-depth density or escape theorem.

### Stabilization at fixed excess depth as root valuation grows

For a fixed $s$, suppose the finitely many odd $z<M_s$ have each been followed to 1, with first hitting odd time $t(z)$ and cumulative exponent $A(z)$. For $r\ge\max_z t(z)$, each $U^r z=1$, so $k=1$ is the only possible sibling in (6), and $S_r(z)=A(z)+2(r-t(z))$. Writing $V=4^r u\bmod 3^s$, (6) therefore simplifies to the fixed-depth, valuation-independent family
$$
 \boxed{\exists\ z\text{ odd},\ 1\le z<M_s:
 H_s(z+c_zV)>z,\qquad c_z=2^{A(z)-2t(z)+2} \pmod{3^s}.} \tag{8}
$$
Negative exponents in $c_z$ are modular inverses. The row notation on the right uses the positive odd lift where needed. Multiplication by $4^r$ permutes the unit classes, so the proportion of surviving unit classes at depth $r+1+s$ is **exactly** independent of $r$ once the finite hitting threshold is met. The checker replays all relevant small starts through $s=12$ and exhausts the normalized unit residues. Selected results:

| Excess $s$ | Surviving units | Total units | Sufficient $r$ (max first-hit odd time) |
|---:|---:|---:|---:|
| 2 | 5 | 6 | 0 |
| 4 | 39 | 54 | 2 |
| 6 | 326 | 486 | 6 |
| 8 | 2733 | 4374 | 6 |
| 10 | 23286 | 39366 | 41 |
| 12 | 200539 | 354294 | 43 |

The surviving proportion at $s=12$ is about 0.566. This table concerns roots of arbitrarily high valuation, not just those in an enumerated integer range. It illustrates the difficulty of proving (5) impossible by depth alone; the finite test still leaves many classes and the explicit examples in §2 are convergent. We have no lower/upper limiting density assertion as $s\to\infty$, and no proof that surviving 3-adic classes contain any actual globally maximizing root. Increasing $s$ without a new uniform estimate is not a resolution.

## 4. Reproducible checks and open issue

Run `python collatz/checks/dyadic-history-barrier.py`. The exact dynamic program uses a single dyadic denominator at each depth. For every nonzero ternary residue, legal last exponents $a$ beyond $n+4$ give $h\le(3M_{n-1}+1)/2^a<1/4$, below the one-step optimum; this bounds the optimization without discarding any maximizer. The checker uses integer shift arithmetic for the full tables through depth 13 (all $3^{13}$ residues at the last depth) and a separate direct Fraction recursion with a looser exponent cap for the small-row comparisons. It checks 149 exact all-one cylinder/explicit CRT controls (including 45 constructed convergent sources), 48 direct row and uniqueness comparisons, 38,403 dyadic-envelope inequalities, 1,950 independent suffix-reduction comparisons, and 720 stabilized-sieve comparisons. All exact assertions passed. The finite normalized sieve's small candidate lists are replayed to 1, with maximum odd hitting time 43 through excess 12. These are not independent human or Lean mathematical verification.

Next possible targets are a genuine uniform infinite-depth obstruction on the normalized unit classes of (8), or a different restriction on the infinite maximizing path allowed by Note 174y. (1)–(8) do not show that any escape or additional cycle exists or that every component reaches 1. They provide exact finite exclusions and a reproducible obstruction to interpreting even very deep finite optimality as evidence of divergence.
