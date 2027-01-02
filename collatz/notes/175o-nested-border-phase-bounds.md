# Note 175o — Nested borders give effective competing-period bounds

**2027-01-02 (Toronto)** · Working proof · [Exact checker](../checks/border-phase-check.py) · [Output](../checks/border-phase-check.out)

We derive a source-sensitive restriction on the entire border chain of a finite actual shortcut parity word, and independently on the border chain of an odd-to-odd valuation word with **no bound on the gaps**. The restriction provides a finite certificate for competing loops in the Rauzy graph of Note 175n even when they are not short. It gives a logarithmic bound on the number of proper borders at any fixed start on an aperiodic trajectory, plus stronger bounds for sufficiently slow growth. A height-only example separates the nested-border test from testing the periods of the entire word alone.

The parity bijection and periodic rational anchors are classical ([Bernstein–Lagarias 1996](https://doi.org/10.4153/CJM-1996-060-x)). In particular the [Sharpe Lean repository, PrefixPower.lean](https://github.com/msharpe248/collatz/blob/main/lean/Collatz/PrefixPower.lean) formalizes the single-prefix repetition bound; its public README describes the size and divergent-tail versions. We inspected those statements again, not a local Lean build. See also [Up or down at every integer, v2, §5.5–5.6](https://hub.valency.io/works/W_gvag7w5h_v2) for the residue-path bijection in a more general map, and [Weaver Paper 173/v1](https://rstation.ai/problems/collatz/papers/173/v1) for the much stronger qualitative low-complexity result. The period-subtraction and common-period arguments below are elementary combinatorics on words, not new principles. Our contribution is the nested application with exact affine certificates, growth-sensitive chain bounds, and the weighted odd-gap version; we do not claim priority over an exhaustive literature search.

## 1. Nested-border certificate at either clock

A positive integer $b\le n$ is a border length of a word $w$ of length $n$ if its prefix of length $b$ is also its suffix of length $b$. Include the full length $n$, but count only smaller lengths as proper borders. For any two border lengths $b>c>0$, the prefix of length $b$ itself has border $c$: its suffix of length $c$ is the original word's suffix of length $c$. Hence this prefix has period $t=b-c$.

For the shortcut map $T(x)=(3^\epsilon x+\epsilon)/2$, $\epsilon=x\bmod2$, let $w$ be the observed binary parity word of length $n$ starting at $x>0$. For the odd map $U(x)=(3x+1)/2^{a(x)}$, $a(x)=v_2(3x+1)$, instead take $w$ to be the first $n$ positive valuations from an odd $x>0$. In the two cases put
$$
 (H_i,J_i,e)=
 \begin{cases}
 (i,\ \#\text{ odd bits in first }i,\ 0)&\text{shortcut},\\
 (\sum_{h<i}a_h,\ i,\ 1)&\text{odd-to-odd}.
 \end{cases}
$$
Here $e$ is just a flag indicating the extra terminal-odd bit. Write $x_i$ for the actual states in the relevant clock and
$$
 2^{H_i}x_i=3^{J_i}x+C_i
$$
with integer affine correction $C_i\ge0$, computed by iterating the prescribed maps. The period relation on the prefix of length $b$ implies $H_b=H_t+H_c$. Its two length-$c$ prefixes at clock positions 0 and $t$ agree. Subtracting the affine maps for those shared words gives
$$
 2^{H_c+e}\mid x_t-x .
$$
The extra factor in the odd clock follows because the two terminal states after $c$ gaps are both odd. Thus
$$
 \boxed{2^{H_b+e}\mid D_t:= (3^{J_t}-2^{H_t})x+C_t.}           \tag{1}
$$
This is exact for **every** nested pair, not only adjacent borders, and involves no terminal-height hypothesis. If $D_t=0$, $x_t=x$ and the actual trajectory repeats inside the observed window. Otherwise
$$
 2^{H_b+e}\le |D_t|\le |3^{J_t}-2^{H_t}|x+C_t.                \tag{2}
$$

Both clocks satisfy $x_{i+1}+1\le(3/2)(x_i+1)$, since the odd clock divides by at least 2. Positivity then implies
$$
 2^{H_c+e}\le |x_t-x|\le(3/2)^t(x+1).
$$
Consequently the following two source-only bounds hold for a nonzero pair:
$$
 \boxed{2^{H_c+e+b-c}\le3^{b-c}(x+1),\qquad
        2^{b+e}\le3^{b-c}(x+1).}                              \tag{3}
$$
The second follows from $H_c\ge c$. It is especially simple for the shortcut clock, where the two inequalities agree.

Equations (1)–(2) also hold for a general signed rational shortcut trajectory $a_i/d$ with fixed odd $d>0$, using $x$ replaced by the numerator $a_0$ and $C_t$ replaced by $dC_t$ in $D_t$. In (3) one may use $2(|a_0|+d)$ in place of $x+1$ and $e=0$, by the triangle inequality. The rest of this note concerns positive integer paths.

### An interval-of-sources test

For a supplied finite word, compute $D_t$ symbolically in the original source. If
$$
        |3^{J_t}-2^{H_t}|X+C_t<2^{H_b+e},                      \tag{4}
$$
then every positive source $x\le X$ realizing that word must equal the single rational anchor
$$
                  x=Q_t=C_t/(2^{H_t}-3^{J_t}).
$$
The denominator is odd and nonzero. Unless $Q_t$ is a positive integer of the appropriate parity, there are **no** such sources. Otherwise the only possible source repeats at clock $t$; one can check the supplied word directly at that single integer. This certifies a whole interval of sources using only a word and a nested pair, not a finite enumeration of the interval. For the coarse inequality (3), for each fixed larger border $b$ the next smaller border $c$ is the strongest test: $H_c$ increases and $t=b-c$ decreases as $c$ increases. Thus one pass over the border chain suffices for all the coarse bounds.

A height-only example is the 100-bit word $1^{20}0 1^{79}$. Its proper border lengths are 1 through 20, so its nontrivial full-word periods are 80 through 99. For $x=1$ every full-period anchor satisfies the *absolute-size* requirement $|(2^p-3^{J_p})x-C_p|\ge2^{100}$; those height-only tests do not exclude it (the actual modular tests can). But using nested borders 20 and 19 yields $t=1$, the anchor $-1$, and $x+1\ge2^{20}$ for any positive realization. In fact (4) excludes all $1\le x\le2^{20}-2$, and the first twenty odd bits already impose the matching residue $-1\pmod{2^{20}}$. This fixture demonstrates the strict extra strength of nested *height* tests, not a claim about a faster general parity solver.

## 2. Consequences for competing closed paths at a graph mark

Let $v$ be a $k$-factor at some mark of a Rauzy graph as in Note 175n, and suppose two closed paths from that mark have expanded lengths $p<q\le k$. Following either closed path periodically realizes a periodic symbolic extension of $v$ (this uses just overlap of consecutive graph vertices). Consequently $p,q$ are periods of $v$; equivalently $k-p,k-q$ are borders when positive. This argument does not assume that the actual trajectory traverses those paths. For $q<k$, use (1)–(3) with $b=k-p$, $c=k-q$, $t=q-p$ at the actual state $x_a$ of a visit to this factor. In the shortcut clock, if that state does not repeat after $t$ steps, then
$$
             2^{k-p}\le3^{q-p}(x_a+1).
$$
In terms of the original source $s$ at time zero this becomes the exact-integer necessary inequality
$$
             2^{k-p+a}\le3^{q-p+a}(s+1).                     \tag{5}
$$
Thus even long competing return paths of **close lengths** can force a repeat without traversing either path. Equal lengths $p\le k$ cannot define different closed paths from the same vertex, since the period word must be the prefix of $v$ of length $p$, and the full expanded path is determined by its periodic extension through $k+p$ bits. The analogous weighted argument applies to a factor graph on gap symbols, with the actual clock counts in (3).

There is also an exact small-period extraction for a collection of such return lengths. Let $p$ be the least supplied period of a word of length $k$ and $m=k-p$. Suppose $p+t_i$ are other supplied periods with $0<t_i\le m/2$. The prefix of length $m$ has period $t_i$ for every $i$, by the nested-border observation. It therefore has period $g=\gcd_i t_i$. For completeness, two periods $r,s$ of a word of length at least $r+s$ imply their gcd is a period: extend the first $r$ symbols periodically and compare positions $i$ and $i+s$ for all $0\le i<r$ to see that extension also has period $s$, hence the gcd by Bezout. Iterate this argument, since every intermediate gcd is at most $m/2$. For the *full* set of available differences $1\le t\le m/2$, these differences are exactly the multiples of their least element in this range, by the same argument and the elementary border-of-border equivalence. A sparse supplied subset can still be reduced to its gcd.

Let the first $g$ symbols have affine data $(H_g,J_g,C_g)$. The next $m$ symbols at the actual starting state agree with the periodic phase of the rational anchor $Q_g=C_g/(2^{H_g}-3^{J_g})$. For shortcut bits, its denominator is odd and the inverse branch $z\mapsto(2z-\epsilon)/3^\epsilon$ prescribes the stated parity. For odd gaps, $Q_g$ is odd in the 2-adic integers ($C_g$ and its denominator are odd), and each inverse map $z\mapsto(2^a z-1)/3$ sends odd 2-adic inputs to odd outputs with the prescribed exact valuation. Composition verifies the periodic phase in both cases. Thus
$$
              2^{H_m+e}\mid (2^{H_g}-3^{J_g})x-C_g.           \tag{6}
$$
Again either $x=Q_g$ (repeat at clock $g$) or the absolute size of the nonzero numerator in (6) is at least the modulus. This allows a short-period exact certificate without any bounded-alphabet assumption in the odd clock. In the complete period list the least difference already serves as the gcd; the gcd operation is useful when only selected loop lengths are given.

## 3. Logarithmic border packing, and stronger bounds under slow escape

Consider a fixed positive source with no repeated state, and let $h=\lceil\log_2(x+1)\rceil-e$, $\lambda=\log_2 3$. Any two successive members $b>c$ of its border chain satisfy by (3)
$$
             c-h\le (1-1/\lambda)(b-h).                       \tag{7}
$$
The contraction coefficient is $\kappa=1-1/\lambda=0.369070\ldots<3/8$ (since $3^5<2^8$). In the odd clock there is also the weighted version
$$
             H_c-h\le\kappa(H_b-h).                          \tag{8}
$$
Indeed $H_c+e\le\log_2(x+1)+(\lambda-1)t$, with $t\le H_b-H_c$. The same relation with $c,b$ gives (7). Thus all borders with length above $h$ are geometrically spaced after subtracting $h$, even if valuations are unbounded. When $n>h$, the number of all positive border lengths above $h$, including $n$, is at most
$$
             1+\left\lfloor\log_{1/\kappa}(n-h)\right\rfloor.
$$
Below or at $h$ there are at most $h$ possible positive lengths. In particular a hypothetical divergent orbit has $O_x(\log n)$ proper borders in each of its first-$n$ parity words *and* first-$n$ odd gap words. This is a restriction on nested border multiplicity; it should not be confused with the classical lower bound for the total number of distinct factors of a given length. It also holds at arbitrary tails with the corresponding tail source. The weighted version supplies a bound on the number of borders with cost above $h$ using $H_n$ rather than $n$.

For an elementary general growth refinement, let $G(b)=\max_{0\le t\le b}\log_2(x_t+1)$ in the relevant clock. The same parity difference congruence, before using the all-up estimate, gives
$$
                        c\le G(b)                             \tag{9}
$$
for every nested pair (more exactly $H_c+e\le G(b)$). All statements below concern *distinct* actual infinite paths; they do not presuppose their existence.

* If $\log(x_t+1)=o(t)$, then $G(b)=o(b)$. For any $0<\delta<1$, all sufficiently large successive border lengths contract by at most $\delta$, so their count is at most $\log n/\log(1/\delta)+O_{x,\delta}(1)$. Sending $\delta$ to zero shows that the number of proper borders is $o(\log n)$.
* If $\log(x_t+1)=O((t+1)^\alpha)$, $0<\alpha<1$, then $c\le A b^\alpha$ at large $b$. Taking logs of the successive lengths gives a geometric contraction after subtracting the constant $\log A/(1-\alpha)$. Their count is $O(\log\log n)$.
* If $x_t\le C(t+1)^D$ for fixed $C,D$, then $c\le A+D\log_2(b+1)$. The count is $O(\log^* n)$ (indeed at most $\log_2^* n+O_{C,D}(1)$). One elementary comparison uses the towers $E_0=2$, $E_{j+1}=2^{E_j}$. Choose a constant $K>D$; for all sufficiently large $j$, $A+D\log_2(K E_j+1)\le K E_{j-1}$. Every nested step then lowers the tower index until the length is bounded. The finitely many smaller lengths contribute a constant.

These are necessary restrictions on a hypothetical escaping itinerary; they do not show its growth is subexponential, or that its border multiplicity violates any of the bounds. In particular the preceding polynomial-growth restriction is not a new unconditional polynomial growth lower bound (see the stronger distinct-site packing in Note 174o).

## 4. Independent controls

Run `python3 collatz/checks/border-phase-check.py`. The checker uses a prefix-function border chain and independently compares every possible border directly. It replays the exact shortcut or odd maps from a positive parity residue, compares each nested pair's direct state difference against the affine numerator, verifies the stronger weighted congruence at the odd clock, and checks the integer geometric bounds using $3^5<2^8$. It also verifies the difference periods, the arithmetic progression of all short differences, selected gcd reductions, and the original-state anchor identities in (6). Controls include all nonempty binary words through length 14, all nonempty gap words over $\{1,2,3\}$ through length 9, positive integer trajectories through seed 4096 (explicit repeated-state cases retained), long periodic/perturbed-period fixtures including gaps up to 62 beyond the small-alphabet controls, and signed rational shortcut lifts with denominators 3, 5 and 7. The final fixture verifies the strict height-only separation. The output gives exact counts.

The finite controls do not prove the asymptotic conclusions; the elementary inequalities above give those. No local Lean executable was available, and no independent peer review or full proof/disproof of classical Collatz is claimed.
