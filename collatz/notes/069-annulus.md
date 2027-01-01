# Directed comparisons connect a whole interval of units

1 January 2027 · Working proof · [Finite path certificate](../checks/annulus.js) · [Log](../LOG.md)

The visit-5 control in [Note 067](067-routing.md) raised a question. How much does our tripling test use exact invariance at very small inputs? We can force both orientations of a disagreement using a finite interval of ordinary edges far from 1. This extends the argument to labels with finitely many defective edges, with a necessary exception for multiples of three.

## 1. A finite statement

Use the shortcut $T(2m)=m$, $T(2m+1)=3m+2$. Call a positive integer a unit if it is coprime to three. Fix an integer $D\ge1$. Take all integers in
$$
                   I_D=[D/30000,\ 2000000D].
$$
Include both directions of every ordinary shortcut edge whose endpoints are in $I_D$. Also include the directed edges
$$
      3v\longrightarrow3v+1,\qquad
      v\equiv5\pmod6,\qquad D/3000<v<400000D. \tag{1}
$$
These edges represent tests, not steps in a Collatz orbit.

**Theorem.** Every two units in $[3D+1,6D+2]$ are connected in **both directions** within this graph.

Here is a consequence for binary labels $f$ equal at both ends of each included ordinary edge. If two units in that smaller interval have different labels, there are arguments $v_+,v_-$ in (1) such that
$$
\begin{aligned}
 f(v_+)&=1,\quad f(3v_+)=0,\\
 f(v_-)&=0,\quad f(3v_-)=1.
\end{aligned} \tag{2}
$$
Indeed use one route each way between the two labels. Each required change must occur at a directed edge. For all arguments in (1), $v$, $3v+1$ and their common shortcut image $(3v+1)/2$ are in $I_D$. Thus $f(v)=f(3v+1)$.

The proof has two parts. A finite word certificate supplies the connections within each pair $3b+1,3b+2$. An integer argument then connects different pairs without leaving the specified range.

## 2. Two path tables

All bounds in this section apply for every positive input in the indicated residue class. In the first table, tests may be traversed only in the direction (1). In the second, both test directions are provisionally allowed. A test location $y$ always means the lower endpoint $3v$.

| Input | From | To | Vertex bounds | Bounds on $y$ |
| --- | --- | --- | --- | --- |
| $x\equiv15\bmod18$ | $x+1$ | $x$ | $[x/1536,440x]$ | $[x/55,289x]$ |
| $x\equiv1\bmod3$ | $x$ | $x+1$ | $[x/288,440x]$ | $[x/49,195x]$ |

For the second row, one may also reverse the entire path since both test directions are allowed there. Next replace every backwards test on either route by the first table with input $y$. All remaining tests are now forward. The resulting paths in both directions between $x$ and $x+1$ have
$$
   \text{vertices in }[x/(49\cdot1536),\ 195\cdot440x],
   \qquad
   \text{test locations in }[x/(49\cdot55),\ 195\cdot289x].
$$
For $x=3b+1$ with $D\le b\le6D$, we have $3D<x\le19D$. The vertex bounds lie in $I_D$, and the bounds on $v=y/3$ lie strictly inside the limits in (1).

### Checking the tables

Run **node collatz/checks/annulus.js**. A row $[M,r,w]$ handles $x=Mk+r$ for all $k\ge0$. Each site is $ak+b$. Initially and after every operation, divide both coefficients by two as long as they are both even. These traversals and the final reversal of the target normalization use ordinary edges. A capital letter encodes its position $j$ in the alphabet, starting at 1.

| Code | Before removing common twos | Guard |
| --- | --- | --- |
| **o** | $(3z+1)/2$ | $z$ odd throughout |
| Capital | $(2^jz-1)/3$ | numerator divisible by three throughout |
| **q** | $z+1$ | $z\equiv15\bmod18$ throughout |
| **z** and a capital | $2^jz-1$ | $2^jz-1\equiv15\bmod18$ throughout, second table only |

The last operation doubles $j$ times and traverses one test backwards. For a capital alone, the odd predecessor has first image $2^{j-1}z$ followed by halvings back to $z$. Checking the extreme vertices of a doubling or halving run bounds every intermediate vertex. Congruences are checked on the stride and constant. Inequalities are checked separately on both coefficients. The normalized endpoint must equal the normalized target.

| Table | Period | Rows | Operations | Forward tests | Backwards tests |
| --- | ---: | ---: | ---: | ---: | ---: |
| First | 3,359,232 | 632 | 15,361 | 2,135 | 0 |
| Second | 7,776 | 307 | 3,319 | 428 | 321 |

Search proceeded from both ends, splitting unresolved progressions when a search bound was exhausted. The proof needs only the displayed rules and the two lists of words. As an extra check, a separate implementation replayed adjacent lifts starting at $k=0,1,2^{87}+25$ in each row. All 2,817 replays agreed with the targets.

## 3. A boundary cannot persist

Write $C_b$ for the strongly connected component containing $3b+1$ and $3b+2$ for $D\le b\le6D$. The following component equalities hold whenever all the indicated indices belong to that range.

* $C_{2b}=C_b$ by halving $6b+2$.
* $C_{2b+1}=C_b$ by halving $6b+4$.
* $C_{3b}=C_{2b}$ since $T(6b+1)=9b+2$.
* $C_{3b-1}=C_{2b-1}$ since $T(6b-1)=9b-1$.

Suppose there is a boundary $C_{k-1}\ne C_k$ with $D<k\le2D$. Then there is a boundary at $3k$, because
$$
          C_{3k-1}=C_{2k-1}=C_{k-1},\qquad C_{3k}=C_{2k}=C_k.
$$
Whenever a boundary is at $2D<j\le6D$, the index $j$ must be even. For $j=2a+1$ the first two equalities would give $C_{j-1}=C_a=C_j$. For $j=2a$ those equalities give $C_{j-1}=C_{a-1}$ and $C_j=C_a$, so there is a boundary at $j/2$.

Starting at $3k$, halve the boundary index until it is at most $2D$. The resulting boundary lies in $(D,2D]$ again. At least one halving was required, and multiplication by three left the exponent of two unchanged. Each repetition therefore strictly decreases the nonnegative integer $\nu_2(k)$. This is impossible. There is no boundary, proving the theorem. The argument needs neither an asymptotic limit nor an irrational rotation.

## 4. Consequences and the exceptional case

Suppose $f$ is a binary label with $f(n)=f(T(n))$ for all sufficiently large $n$. If the label is nonconstant on arbitrarily large units, choose two opposite-label units above the defect threshold. For every sufficiently large $D$, repeatedly double each until it first exceeds $3D$. Each resulting unit lies in $(3D,6D]$ with its label unchanged. The whole graph interval $I_D$ is then above the threshold. By (2), both orientations occur in the indicated range for **every** sufficiently large $D$.

Conversely, if $f$ is eventually constant on units, both $v$ and $(9v+1)/2=T(3v)$ are large units for all sufficiently large eligible $v$. Both orientations disappear. In this case $f$ differs from a constant, outside a finite set, only on finitely many rays $2^j a$ rooted at odd multiples of three. Indeed every sufficiently large odd input has a larger unit as its image. The remaining odd parts form a finite list. On each doubling ray the label stabilizes, and rays rooted at units have the common tail value.

For example the indicator of $\{3\cdot2^j:j\ge0\}$ fails invariance only at 3. It has no disagreements on the tested pairs. Thus a statement about arbitrary nonconstant labels with a finite set of defects would be false.

For an **exact** invariant, constancy on large units implies constancy everywhere. Double every unit into the constant range and send the odd part of any remaining number to a unit. In particular a genuine Collatz counterexample forces both orientations in (2). In the positive orientation the successful arm actually reaches 1, and in the opposite orientation the triple reaches 1. [Note 068](068-weights.md) then applies separately to the label and its complement.

**Sources and scope.** [Plasma L5050](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/L5050_eventual_unit_section_rigidity/_index.md) proves rigidity from eventual equality on the two unit sections using binary and ternary prefixes. Our finite interval argument uses its section idea. [Weaver, paper 232 §§6–7](https://rstation.ai/problems/collatz/papers/232) gives directed routes and witnesses in both orientations for odd unit cofactors. The tables here use just $5\bmod6$ and stay away from the small integers as $D$ grows.

This also explains the limits of large-scale comparisons. The visit-5 label has a single defective edge and takes both values on arbitrarily large units. It passes the same two-orientation conclusion. The argument has not ruled out a nonconstant label invariant even at that last edge.
