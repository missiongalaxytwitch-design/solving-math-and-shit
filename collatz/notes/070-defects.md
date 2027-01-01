# Detecting a missing edge with pairs that meet

1 January 2027 · Working proof and finite certificate · [Exact check](../checks/defects.js) · [Log](../LOG.md)

A difference on visiting 5 can survive all the tripling tests in [Note 069](069-annulus.md). But two orbits that meet must agree on **reaching 1**. Looking for differences only among pairs with a certified meeting separates an exact invariant from the visit-5 control. We give a quantitative version with a height limit and a time limit.

## 1. Three outcomes

Use $T(2m)=m$ and $T(2m+1)=3m+2$. Call $z$ a unit if $3\nmid z$. Suppose $f$ takes values 0 and 1 and
$$
                    f(x)=f(Tx)\qquad(x>D)
$$
for some integer $D\ge1$. Call an edge defective for a label if its two endpoint labels differ. Set
$$
                  g(n)=\lim_{j\to\infty} f(2^j n).
$$
This limit stabilizes, $g(2n)=g(n)$ everywhere, and $f(n)=g(n)$ for $n>D$. Thus the defects of $g$ can occur only at odd inputs at most $D$.

For an integer $Y\ge2$ let $M_f(Y)$ be the maximum number of pairs of starts in $(Y,2Y]$ with these properties.

* The two starts have opposite $f$ labels and meet at a common shortcut site. The clocks can differ.
* Each arm uses at most $72\log_2 Y$ steps and stays in $[1,2Y]$ up to the meeting.
* Every starting number occurs in at most one pair. Paths are allowed to share later sites.

**Theorem.**

1. If $g$ is invariant on every edge, $M_f(Y)=0$ for $Y>D$.
2. If $g$ has exactly $k>0$ defects and all are at multiples of three, $M_f(Y)=k$ for all sufficiently large $Y$.
3. If $g$ has a defect on a unit, put $R=\max(512,64(D+1))$. For every $Y\ge4096R$,
$$
               M_f(Y)\ \ge\ \frac1{13}
                        \left(\frac{Y}{4096R}\right)^{3/4}. \tag{1}
$$
In the third case all the pairs used in the proof can meet at the **same** site.

This detects defects that remain after stabilizing the doubling rays. It cannot detect arbitrary changes to finitely many small labels from observations at infinity. In particular the first case says nothing about whether $g$ is constant on different components.

## 2. A supply of starts reaching one specified unit

Here is the finite construction used below. Fix a unit $Z\ge512$ with $Z\ge32a$, where $a$ is its odd part. For every $Y\ge2048Z$, at least
$$
                    \frac1{13}\left(\frac{Y}{2048 Z}\right)^{3/4} \tag{2}
$$
distinct units in $(Y,2Y]$ reach $Z$. Their paths up to $Z$ stay above $Z/20$ and at most $2Y$. Their length is at most $\log_2(2Y)+21\log_{5/4}(Y/Z)$.

### Inverse steps and blocks

From a unit $z$ take a step
$$
               I_e(z)=\frac{2^e z-1}{3},\qquad 1\le e\le12,
$$
only when the result is an integral unit. It is positive and odd and reaches $z$ in $e$ shortcuts. For a word of $j$ such steps let $E$ be the sum of its exponents. Its affine slope is $A=2^E/3^j$. End a block at the **first** $j$ with $A\ge4/3$, retaining only blocks that end by $j=7$. There is no assumed convergence of an infinite inverse process.

For a block starting at $z\ge Z$, the endpoint $z'$ satisfies
$$
               \frac54z\le z'<Az<2048z,\qquad E\le21.
$$
Indeed the slope immediately before the last step is less than $4/3$, so the preceding exponent sum is at most 9 since $2^9< (4/3)3^6<2^{10}$. The final step multiplies the slope by at most $2^{12}/3$. If $A_i$ denotes the slope of the first $i$ steps, the affine formula gives
$$
        \frac{z'}{A}=z-\sum_{i=1}^j\frac{1}{3A_i}
              \ \ge\ z-\big((3/2)^7-1\big).
$$
Together with $z\ge512$ this proves the stated lower bound. Any intermediate inverse value after $i\le7$ steps is at least $(2/3)^i(z+1)-1>z/20$. Before the final step it is at most $4z/3$.

### Integer weight certificate

For a unit $z$, let $h(z)$ be the entry at $z\bmod243$ in the [verifier's table](../checks/defects.js). Every unit entry lies between 1000 and 13000. We use the finite inequality
$$
                \sum_{\text{blocks from }z} h(z') A^{-3/4}\ge h(z). \tag{3}
$$
Each inverse step spends one ternary digit of precision. The unit and integrality guards and the final residue modulo $3^5$ are determined by $z\bmod3^{12}$ through seven steps. For each of the 354,294 unit residues the script enumerates all retained blocks. It rounds each factor **down** to $c/10^6$ using the greatest integer $c$ satisfying
$$
                     c^4 2^{3E}\le 10^{24}3^{3j}.
$$
Even with this rounding, the smallest difference between the sum of $c\,h(z')$ and $10^6h(z)$ is 8,907,604. There are 2,467,584 block occurrences over the residue table, with at least four at every unit input.

For an independent check, generate first-crossing exponent words before selecting an input. There are 812 such words. After a prefix with accepted input $z=r+3^j t$ and output $b+2^E t$, the next integrality condition selects one digit of $t$ modulo three. A multiple-of-three output cannot pass another inverse step. Discard final nonunits explicitly. Summing by word instead of by input reproduced the total and the minimum at residue 565.

The weights were found by repeatedly replacing each entry by the smallest left side of (3) over its lifts and rescaling, then rounding to integers. Only the integer table and finite inequalities enter the argument.

### No repeated starting numbers

From $Z$ grow all retained blocks, stopping along each branch when the value first exceeds $Y/2048$. This ends after finitely many blocks by the factor $5/4$. Each leaf $v$ lies in $(Y/2048,Y]$. No two leaves coincide. To see this, for each odd inverse value $s$ recover its predecessor's odd part by stripping twos from $3s+1$. All inverse values after the root are odd and greater than $Z/20>a$. Hence the first recovery of $a$ marks the original root unambiguously. At that step the actual root is the specified $Z$. The exponents are determined by the predecessor and current value, and the first-crossing rule recovers the block boundaries. This does not assume absence of other Collatz cycles.

By (3) and $z'<Az$, the total weight $h(v)v^{-3/4}$ cannot decrease at a branching. Divide the root's weight by the upper bound $13000(Y/2048)^{-3/4}$ on a leaf weight to get (2). Double each odd leaf into $(Y,2Y]$. The results remain distinct by their odd parts. The doublings cost at most $\log_2(2Y)$ steps on the return path. There are at most $\log_{5/4}(Y/Z)$ blocks, with at most 21 shortcuts per block. Every inverse value used is at most $Y$, since the input to any expanded block is at most $Y/2048$. The first odd shortcut is at most $(3Y+1)/2\le2Y$, followed by halvings. This proves the height and time bounds.

## 3. Proof of the three cases

If $g$ is invariant, starts that meet have the same $g$ label. Above $D$ this is also their $f$ label, giving case 1.

Suppose first that a unit $n$ has $g(n)\ne g(w)$ for $w=T(n)$. The input $n$ must be odd. Both $n$ and $w$ are units smaller than $2(D+1)$. Double each into $[R,2R)$, obtaining roots $Z_1,Z_2$ with distinct $g$ labels. Both meet the size and odd-part requirements in §2. All paths there stay above $R/20>D$ and therefore preserve their respective $f$ labels all the way to the roots.

From $Z_1$ halve to $n$ and take one more step to $w$. From $Z_2$ halve to $w$. Thus every start in the first family meets every start in the second at $w$. The two families are disjoint by their opposite initial labels. Use each member of the smaller family once with a different member of the larger family. Since both roots are below $2R$, (2) gives (1). The extra paths cost at most $\log_2 Y+1$ steps each. The total on either arm is bounded by
$$
       \log_2(2Y)+21\log_{5/4}Y+\log_2Y+1\le72\log_2Y .
$$
This proves case 3.

Finally suppose $g$ is invariant on units. Extend its unit restriction to a fully invariant label $g_*$ by following each nonunit until its first unit. Such a site is reached by removing twos and taking an odd shortcut. For an odd multiple of three $a$, $g(a)$ differs from $g_*(a)$ exactly when the edge out of $a$ is defective for $g$. The disagreement then extends to precisely the doubling ray of $a$. The $k$ defective rays contain exactly $k$ starts in $(Y,2Y]$ for large $Y$. Opposite labels on a meeting pair require exactly one of these starts since $g_*$ agrees on the pair. This proves the upper bound in case 2.

For each such start, descend along its ray to $a$ and then to the unit $w=T(a)$. Take a fixed high doubling $Z$ of $w$ meeting the conditions of §2. For all sufficiently large $Y$, (2) supplies at least $k$ unit starts in the band that reach $Z$ and then $w$ within the limits above. Their labels equal $g(w)$, opposite to $g(a)$. Choose one different unit partner for each defective ray. This proves the matching lower bound.

## 4. Control experiment

For the label of ever visiting 5, $g=f$ and the sole defect is at 5. Use $Z_1=640$ and $Z_2=512$. The two families visit 8 by way of 5 and directly by halving from 512, respectively. The [script](../checks/defects.js) reconstructs both families, follows each actual start to 8 and checks both its label and its path bounds.

| $Y$ | Via 5 | Avoiding 5 | Distinct pairs available | Longest arm to 8 |
| ---: | ---: | ---: | ---: | ---: |
| 2,097,152 | 7 | 22 | 7 | 26 |
| 16,777,216 | 34 | 206 | 34 | 56 |
| 134,217,728 | 220 | 1,200 | 220 | 69 |

Run **node collatz/checks/defects.js**. These counts are lower bounds on the maximum matching, with no claim of optimality.

**Context.** [Plasma L15660](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_index.md) constructs families of inverse starts by branching on ternary units. [Note 054](054-reserve.md) studies a stronger asymptotic inverse-path problem. Here we use a small block certificate to keep the height and time explicit. [Plasma's discussion of sparse defects](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/research/models_computation/tao_power_rate/sparse_defects.md) explains the importance of counting a defect through its predecessors.

**Open gap.** A true nonconstant invariant would give zero opposite-label meeting pairs, just like a constant label. The result separates finite defects from exact invariance. It supplies no reason yet for two different components of the actual Collatz graph to meet.
