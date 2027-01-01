# Can a terminal remainder distinguish a path that misses 1?

1 January 2027 · Conditional proof and independent finite examples · [Integer witnesses](../checks/reach.js) · [Previous question](048-windows.md) · [Log](../LOG.md)

**Follow-up.** [Note 053](053-carry.md) proves B, and [Note 054](054-reserve.md) derives A. [Note 052](052-holes.md) also gives a finite alternative using A alone.

**Finite result.** Each of the 54 classes prime to three modulo 81 contains a positive number greater than one that is a genuine tilted minimum and reaches 1. The script supplies all 54 integers and checks them directly.

**Conditional general result.** Assuming the two inverse-path results specified below, fix **any** head $z$. In every unit residue modulo every fixed power of three there are arbitrarily large heads that eventually reach $z$. This includes $z=1$. It would also apply to a head in any other component, if one exists.

This changes the interpretation of the last few notes. Under the same assumptions, **every class counted in [Note 047](047-strips.md) has arbitrarily large realizations even with the entire future checked**, and those realizations can be required to reach 1. The potentially different outcomes of two infinite paths cannot be separated by this particular finite residue test.

## 1. Definitions and inputs

Write $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs. A head is a positive integer $z$ prime to three with $2^{t/16}T^t z\ge z$ for every $t\ge0$. It is odd. See [Note 044](044-heads.md) for the definitions adapted from Plasma and the reduction from any start to a head.

Write $U$ for the ternary units. Concretely, a point specifies compatible residues modulo all $3^d$, with first digit 1 or 2. A cylinder fixes finitely many initial digits, starting with the least significant. Use uniform probability $\lambda$ on $U$, with equal first-digit probabilities and the remaining digits independent and uniform. Cylinders are open and closed, and $U$ is compact.

A legal inverse label at $x\in U$ is an integer $e\ge1$ such that
$$I_e(x)=(2^ex-1)/3\in U.$$
Equivalently $2^ex\equiv4,7\bmod9$. At an odd positive integer this gives an odd positive predecessor that reaches $x$ in $e$ shortcuts, first an odd step and then halvings. A list of $n$ labels is legal or illegal according to the starting residue modulo $3^{n+1}$.

We use these inputs from a fixed revision of the Skryl research repository.

* **A.** For arbitrarily large $n$, every unit admits $n$ successive legal labels of sum at most $5n/3$. This follows from the [uniform slope result](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFiniteSlope.md), with limiting worst cost per label below 1.642. The repository includes [Lean source for the uniform threshold and root bounds](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/formal/Collatz/CarryUniform.lean). We inspected the statements without rebuilding the formal project.
* **B.** Choose a finite cap $M\ge6$. At each state give positive probability to every legal label at most $M$, the probabilities depending only on the residue modulo $3^{D+1}$ for fixed $D\ge1$. The resulting chain has a unique stationary law with strictly positive locally constant density relative to $\lambda$. From every initial unit the Cesàro averages of the laws converge weakly to that law, uniformly for each fixed continuous test function. This is the proposition in [Uniform inverse pressure, §1](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCarryTransfer.md).

The argument below is conditional on A and B. The construction of the rule follows the finite flow argument in §§2–3 of the latter manuscript. The closure argument is supplied here. No claim of independent formal verification or priority is intended.

## 2. Turning cheap words into positive average gain

Use natural logs. Give each inverse label the score
$$
g(e)=\ln3-\tfrac{15}{16}e\ln2,\qquad
a_c=\frac{16\ln3}{15\ln2}=1.6906\ldots .
$$
A rule with stationary mean label below $a_c$ has positive stationary mean score. We build such a rule satisfying B.

Take large $n$ from A and start uniformly on the class 2 modulo 3. Choose a cheap list of length $n$ as a function of the initial residue modulo $3^{n+1}$. On each such cylinder the terminal map has the form
$$
x\longmapsto (2^s x-b)/3^n \tag{1}
$$
for fixed integers $s,b$. It carries the uniform cylinder law to the uniform law on one unit class modulo 3. At the terminal state $u$, append the unique $1\le e\le6$ with $2^eu\equiv7\bmod9$. Its output is uniform on the class 2 modulo 3. This returns the *law* to its starting value.

Average the $n+1$ joint distributions of state and departing label. Its initial and final state marginals coincide by telescoping. All edge densities are locally constant since the decisions use finitely many digits and each inverse step removes one digit and multiplies by a unit. The mean label is at most
$$
(5n/3+6)/(n+1)<a_c
$$
for large $n$. Choose $M$ covering the labels and at least six. Mix in a sufficiently small positive fraction of the stationary joint law of the rule choosing uniformly among all legal labels through $M$, which exists by B. The marginals still coincide, the mean stays below $a_c$, and all legal edges now have positive densities. Conditional label probabilities give a rule covered by B. Its stationary law $\mu$ is the common marginal. Write $d>0$ for its stationary mean score.

## 3. Record endpoints occupy a positive fraction

From any fixed $u\in U$ let $R$ be the closure of the endpoints of all nonempty legal lists with
$$
S_n>\max_{0\le i<n}S_i,\qquad S_i=\sum_{j=1}^i g(e_j),\quad S_0=0.
$$
Call such lists strict records. They concatenate. Also $R$ is closed under any legal strict-record extension from a point in $R$. Approximate the point by record endpoints, use that legality of a given list is locally constant and pass to the limit by (1).

Run the rule from §2 at $u$. Each new running maximum increases the maximum by at most $g(1)>0$. Thus at least $S_n/g(1)$ of the first $n$ visited states belong to $R$. By B applied to the conditional mean score, $\mathbb E S_n/n\to d$. For any union of cylinders containing $R$ at a fixed depth the indicator is continuous. Apply B and then shrink these neighborhoods to the closed set $R$. This gives
$$
\mu(R)\ge d/g(1)>0,\qquad \lambda(R)>0.
$$
The second conclusion uses absolute continuity. The initial unit $u$ was arbitrary.

## 4. From positive measure to every unit

At every $x\in R$ choose an infinite legal path with unbounded score. Indeed take one sufficiently large fixed block length from A and use a cheap block repeatedly, each time from the new state. Each block adds at least the same positive amount since $5/3<a_c$. This path has arbitrarily late strict-record dates $n$.

At such a date, the depth $n+1$ cylinder $B$ about $x$ maps by (1) bijectively onto one unit class modulo 3, preserving uniform probabilities conditional on those two sets. The list is legal and a strict record throughout $B$, so the image of $R\cap B$ lies in $R$.

Suppose $R$ misses an entire cylinder $C$ at depth $m\ge1$. From either possible image class a short strict record can reach **every** prescribed terminal unit as the input varies in that class.

| Input class modulo 3 | Inverse list | Reason |
|---|---|---|
| 2 | $(1)$ | $g(1)>0$ |
| 1 | $(2,1)$ | $g(2)<0$ and $g(2)+g(1)>0$ |

To see the surjection, pull the desired terminal unit back through the list in reverse order by $F_e(v)=(3v+1)/2^e$. This is a unit with $I_e(F_e(v))=v$. The first label fixes the required initial class. The pullback of $C$ is a cylinder of depth $m+1$ or $m+2$, respectively.

That cylinder cannot meet $R$ by closure under record extensions. Therefore every $x\in R$ has arbitrarily small surrounding cylinders $B$ with
$$
\lambda(R\cap B)\le (1-3^{-m-1})\lambda(B).
$$
For any $l$ cover $R$ by such cylinders of depth at least $l$. Compactness gives a finite cover, and discarding contained cylinders makes it disjoint. Its union lies in the union of depth-$l$ cylinders meeting $R$. Summing the inequality and letting $l\to\infty$ contradicts $\lambda(R)>0$. Since the complement of $R$ is open, we have proved $R=U$.

A useful uniform version follows. Fix a target cylinder $C$. From **every** root a finite strict record enters $C$, since $C$ is open and the record endpoints are dense. Each such list works in a neighborhood of its root. Compactness of $U$ gives a finite menu of lists working for all roots, so both their lengths and costs are bounded in terms of $C$ alone.

## 5. Returning to positive integers

Now take a genuine head $z$ as root. Apply a strict-record list to obtain positive odd integers $x_0=z,x_1,\ldots,x_n$. From $x_n$ to each $x_i$ with $i<n$ the forward tilted slope is $\exp(S_n-S_i)>1$. The additions at odd inputs only increase the true ratio. Within each segment the intermediate halvings strictly reduce the tilted value as they proceed to the next odd site. All later comparisons after $z$ follow from its head property. Thus $x_n$ is a genuine head reaching $z$.

For any target cylinder, choose successively smaller subcylinders avoiding all positive integers up to a desired bound. Section 4 supplies a strict record into each. Hence the resulting positive heads are unbounded in the target.

**Application to Note 047.** Each eligible class in $U_k$ admits a fixed list of $k$ moves with every nonempty boundary prefix slope greater than one and the strict tilted comparisons there. Choose arbitrarily large genuine terminal heads in its ternary class reaching $z$. Each is automatically $3\bmod4$ by [Note 045, §1](045-rises.md). For sufficiently large lifts the inverse gives all earlier comparisons by strictness, and the genuine terminal head supplies every future comparison. This proves the asserted inclusion even with infinite observation.

In particular under A and B the exact equality through 2,183 moves in [Note 048](048-windows.md) extends to infinite observation. The error estimate there for larger $k$ still uses the stated linear-form bound. The conclusion concerns the availability of a witness in each class. It does not say that every integer in a passing class is a witness.

## 6. Checks independent of the two manuscript inputs

Run **node collatz/checks/reach.js**. Starting with [the earlier head list](044-heads.md), we looked for missing classes using inverse steps and a forward search including starts of the form $128u-1$. The script needs only the supplied witnesses. It compares $2^t(T^t x)^{16}$ to $x^{16}$ with integers at every step through the first 1. This suffices forever because later values are at least one and the factor $2^t$ only increases.

All 54 classes pass. The largest supplied head is 5606939647. The longest replay takes 600 shortcuts. For the 18 terminal classes admitting the one-step rise and the six admitting the three-step rise, the code also reconstructs the earlier head and verifies it by replay.

**Limit.** Even if both outside inputs hold, every hypothetical component has these same residue witnesses. Distinguishing the components would require controlling how the starting height, the number of digits and the position on a *single* path grow together. How many witnesses can one guarantee below a prescribed height?
