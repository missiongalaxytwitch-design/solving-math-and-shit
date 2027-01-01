# Two starting numbers that add to the same total

1 January 2027 · Working proofs with an integer certificate · [Code](../checks/parity.cs) · [Log](../LOG.md)

Fix an integer $S$ and an interval $I$ of $D\ge1$ consecutive integers. For each $x$ in the interval, pair it with $S-x$. Count only pairs of positive integers, in order. We use the shortcut map $T(x)=x/2$ for even inputs and $(3x+1)/2$ for odd inputs.

[Note 024](024-blocks.md) used the length of the path and the size of $S$. Here we work locally. The bounds hold no matter where the interval sits or how large $S$ is.

## 1. Two questions about the same pairs

**Can both numbers avoid falling below their own starts?** Put $d=\lceil\log_2 D\rceil$. Call a positive integer $z$ a survivor through $d$ if $T^j(z)\ge z$ for every $1\le j\le d$. Then

$$\#\{x\in I:x,\ S-x\text{ both survive through }d\}\ \le\ 9D^{0.9038}.$$

This counts starts without any restriction on whether they occur in a particular trajectory. It also applies to the smaller set of starts that never descend. The proof uses the finite certificate in §2.

**How often do both numbers occur on specified trajectories?** Take two sets $\mathcal X,\mathcal Y$, which may coincide. Each may be the distinct states of a simple finite or infinite trajectory, or the union of all positive periodic states. Put

$$R_I(S)=\#\{x\in I\cap\mathcal X:S-x\in\mathcal Y\}.$$

We obtain the following bounds, uniform in $S$, $I$ and both sets.

| Bound for $R_I(S)$ | Inputs |
|---|---|
| $O(D^{0.9261})$ | The certificate and the elementary interval argument in §4 |
| $O(D^{0.90487})$ | The certificate and an interval estimate claimed in Plasma L15440 |

The second row is conditional on the cited research manuscript. All three estimates use the same joint count of odd steps. Taking $I=[1,S-1]$ for $S\ge2$ bounds the number of representations of the entire sum.

A least positive counterexample, if one exists, can never fall below itself. The first estimate requires a **pair** of survivors, and still permits many such pairs. It gives no reason for that least counterexample to be absent.

## 2. Counting pairs of parity words

Write $P_d(x)$ for the number of odd departures in the first $d$ steps from $x$. We will prove, with absolute implied constant,

$$
\sum_{x\bmod 2^d} b^{P_d(x)+P_d(S-x)}\ \ll\ \rho^d,
\qquad b=\frac{13}{8},\quad \rho=\frac{1381}{400}=3.4525. \tag{1}
$$

The initial residues run over a whole interval modulo $2^d$, including residues that need not represent a pair of positive states. The first $d$ parities depend only on this residue, since each step loses at most one bit of precision.

After following the two words for some steps, their current variables $X,Y$ satisfy $Y=A-BX$, starting with $A=S$, $B=1$. We allow rational numbers with odd denominator in this calculation. Their residues modulo powers of two use the inverse of that denominator. Parity and each shortcut step are then well-defined.

If $X$ has parity $u\in\{0,1\}$, the parity of $Y$ is $v=(A-u)\bmod 2$, since $B$ is always a power of three with integer exponent, possibly negative. Substituting $X'=(3^uX+u)/2$ and $Y'=(3^vY+v)/2$ gives

$$
Y'=A'-B'X',\qquad
B'=3^{v-u}B,\qquad
A'=\frac{3^vA+v+B'u}{2}. \tag{2}
$$

For fixed $u$, writing $X=2z+u$ shows that $z\mapsto X'$ has odd slope $3^u$. Thus this branch maps the $2^{d-1}$ residues of the specified parity bijectively onto all residues of $X'$ modulo $2^{d-1}$. The two branches in (2) give the exact recursion for the weighted sum with $S-x$ replaced by $A-Bx$.

### A finite upper bound for the recursion

Set $M=4096$ and $Q=M/2=2048$. Keep the state $(a,j)$ with $a=A\bmod M$ and $j$ the exponent of $B$ modulo $Q$. Write $B_j=3^j\bmod 2M$. The check verifies $3^Q\equiv1\bmod 2M$, so these classes suffice even for negative exponents.

The actual value of $A\bmod 2M$ is one of $\widetilde A=a,a+M$. For either lift compute, for $u=0,1$,

$$
v=(a-u)\bmod2,\qquad j'=(j+v-u)\bmod Q,\qquad
a'=\left(\frac{3^v\widetilde A+v+B_{j'}u}{2}\right)\bmod M.
$$

The numerator is even. The lift is the same for both branches of a given row. For a nonnegative vector $V$ on the $MQ$ states define

$$
(\mathcal T V)(a,j)
=\max_{\widetilde A\in\{a,a+M\}}
  \sum_{u=0}^1 8^{2-u-v}13^{u+v} V(a',j'). \tag{3}
$$

The integer weights are $64,104,169$. Division by $64$ recovers the parity weights $b^{u+v}$ from (1). Maximizing over lifts only increases the available bound at each step.

The [integer certificate](../checks/parity.cs) constructs a positive integer vector $V$ and checks every row of

$$
\mathcal T V\le 64\rho V. \tag{4}
$$

For any admissible $A,B$ in state $(a,j)$ the weighted sum of depth $d$ is at most $\rho^d V(a,j)/\min V$. This follows by induction, starting from the sum 1 at depth zero and using (2), (3) and (4). The same check gives $\max V<2\min V$, so (1) holds with the explicit constant 2.

## 3. Survivors

Take $D\ge2$, $d=\lceil\log_2 D\rceil$ and $\lambda=\log_2 3$. There are at most $2(d-1)$ choices with $x<d$ or $S-x<d$ among positive pairs. For any other surviving input $z$ all preceding values up to date $d$ are at least $z\ge d$. Multiplying the step ratios gives, for $p=P_d(z)$,

$$
1\le\frac{T^d(z)}z
=\frac{3^p}{2^d}\prod_{\substack{0\le j<d\\ T^j(z)\ \mathrm{odd}}}
\left(1+\frac1{3T^j(z)}\right)
\le\frac{3^p}{2^d}\exp(1/3)<\frac{2\cdot3^p}{2^d}.
$$

Thus both odd counts exceed $(d-1)/\lambda$. Distinct integers of $I$ have different residues modulo $2^d$. By (1) their simultaneous survivor count is at most

$$
2(d-1)+2\rho^d b^{-2(d-1)/\lambda}
\le 2(d-1)+2\rho\cdot 2^{e(d-1)},\qquad
e=\log_2\rho-\frac{2\log_2 b}{\lambda}<0.9038.
$$

We used the exact logarithm comparisons in §6. Now $d-1\le2^{0.9038(d-1)}$ for $d\ge1$, $2^{d-1}<D$ and $2+2\rho<9$. This proves the stated bound, also immediate for $D=1$.

## 4. A bound on visits to an interval

Let $F(D)$ be the largest number of members of an allowed set $\mathcal X$ in any $D$ consecutive integers. We first show $F(D)\ll D^{0.95}$ without external assumptions.

For $D\ge2$ set $d=\lceil\log_2 D\rceil$ as before. On a finite trajectory discard the last $d$ states, or the whole trajectory if shorter. On the remaining set $T^d$ is injective and its image lies in the original set. This also holds without discards on an infinite simple trajectory or on all periodic sites, since the map permutes each cycle.

For fixed $p=P_d(x)$ write the odd dates as $0\le i_1<\cdots<i_p<d$. Direct composition gives

$$
T^d(x)=\frac{3^p x+C}{2^d},\qquad
C=\sum_{r=1}^p 2^{i_r}3^{p-r},\qquad 0\le C<2^d3^p.
$$

Even when the dates differ, all outputs with that $p$ from one input interval lie in an interval of at most $2\cdot3^p+2$ integers, by $D\le2^d$ and the common slope. There are at most $F(2\cdot3^p+2)$ such inputs after the discard.

Set $\eta=6309/10000$. The $d$ parities run through all binary words once modulo $2^d$, by the branch bijection in §2. Inputs with $p\ge\eta d$ therefore number at most

$$
\sum_{p\ge\eta d}\binom dp\ \le\
\left(\frac{2.71}{1.71^\eta}\right)^d=2^{\gamma d},\qquad \gamma<0.95.
$$

Consequently

$$
F(D)\le d+2^{\gamma d}+\sum_{0\le p<\eta d}F(2\cdot3^p+2).
$$

Since $\eta\lambda<1$, for sufficiently large $D$ every interval in this sum is smaller than $D$. Under the induction hypothesis $F(L)\le K L^{0.95}$ for $L<D$, the geometric sum is $O(K D^{0.95\eta\lambda})$. It is at most $K D^{0.95}/2$ above an absolute threshold. The first two terms together are at most $D^{0.95}/2$ above another absolute threshold. Choose $K\ge1$ to cover the remaining finite initial range. This proves the estimate. The small margin in $\eta\lambda<1$ makes this an asymptotic argument.

## 5. Applying both counts to orbit pairs

Assume $F(L)\ll L^h$. The preceding section supplies $h=0.95$. We also record the implication of a stronger external estimate below.

For $D\ge2$ discard at most $2d$ pairs involving the last $d$ states of either finite trajectory. For $0<\theta<1$, count inputs with $P_d(x)<\theta d$ by the common-slope interval argument in §4. Their number is at most

$$
\sum_{0\le p<\theta d}F(2\cdot3^p+2)\ll 3^{h\theta d}.
$$

Apply the same calculation to $S-I$ for $P_d(S-x)<\theta d$. Every remaining pair contributes at least $b^{2\theta d}$ to (1). Thus

$$R_I(S)\ll d+2^{h\theta\lambda d}
+2^{(\log_2\rho-2\theta\log_2 b)d}.$$

For each row below the certificate verifies that both exponents are strictly smaller than the last column. Since $2^d<2D$ this proves the bounds in §1.

| Interval exponent $h$ | Cutoff $\theta$ | Pair exponent |
|---:|---:|---:|
| 0.95 | 0.61503 | 0.9261 |
| 0.905947 | 0.63017 | 0.90487 |

**External assumption for the second row.** [Plasma L15440, §8, equation (17) and the next paragraphs](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_proof.md#8-visits-and-high-orbits), specialized to offset one, states a visit bound on arbitrary intervals for simple segments and the union of all periodic sites. The [statement](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index.md) gives an exponent strictly below $0.905947$. The second row uses only $F(L)\ll L^{0.905947}$. We checked the stated scope of this manuscript. Its chain of lemmas and computations has not been independently verified here.

For comparison, [Plasma L14648](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14648_late_first_descents_on_every_interval/_index.md) studies individual starts avoiding descent for a longer horizon. The survivor estimate in §3 concerns two starts related by a prescribed sum. No priority claim is intended.

## 6. Reproducing the certificate

The program checks these integer inequalities, which provide the logarithm bounds used above.

$$
3^{306}<2^{485},\qquad
1381^{1149}<400^{1149}2^{2054},\qquad
13^{464}>2^{1717}.
$$

In particular $\lambda<485/306$, $\log_2\rho<2054/1149$ and $\log_2 b>325/464$. For §4 it also checks $271^{10000}<171^{6309}100^{3691}2^{9500}$ and $6309\cdot485<10000\cdot306$.

Use PowerShell 7 from the repository root. In a fresh session run

~~~powershell
Add-Type -Path ./collatz/checks/parity.cs -CompilerOptions '/optimize+'
[ParityCertificate]::Main()
~~~

The program uses one thread and two arrays of 32 MiB each. No input data or third-party libraries are needed. The construction starts with the constant vector $V_0=10^8$ and applies $V_{r+1}=\lfloor\mathcal T V_r/221\rfloor$ componentwise 179 times. The divisor keeps the entries in a convenient range. There is no assumption of convergence. A separate loop using the direct branch formula verifies positivity and (4) on the resulting vector. The check uses integer arithmetic with overflow checks and arbitrary precision for the logarithm comparisons.

The expected output is

~~~
States checked = 8388608
Witness range = [67662620, 127312072]
Ceiling of maximum ratio times 1000000 = 3452463
PASS
~~~

The displayed ratio is the maximum over states of $(\mathcal T V)(a,j)/(64V(a,j))$. Its certified upper bound $3.452463$ is smaller than the $\rho$ used in (1).

**Limit.** The certificate controls a weighted count of residue classes for every depth. It cannot rule out a single exceptional residue at every depth. Can the two paired outputs be used together when one of the two odd counts is small?
