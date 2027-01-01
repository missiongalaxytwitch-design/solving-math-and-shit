# A tighter product bound by packing distinct odd units

1 January 2027 · Accelerated odd map, residue counts and bootstrap · [Exact certificate](../checks/odd-unit-packing.py) · [Log](../LOG.md)

[Note 170a](170a-distinct-score.md) bounds the distinct-visit product for a hypothetical failed Collatz orbit. Here we use the absence of *all* sites below the verified range, count only odd units, and move by a fixed number of odd departures rather than a fixed number of shortcut steps. The resulting recurrence can improve its own correction constant. This gives a materially tighter uniform bound, not a proof that such an orbit exists or is impossible.

## 1. Result

Write $T(2v)=v$, $T(2v+1)=3v+2$, and let $\mathcal O(x)=\{T^i x:i\ge0\}$, taking each distinct site once. Define

$$
 R(x)=\prod_{\substack{v\in\mathcal O(x)\\v\text{ odd}}}\frac{3v}{3v+1}.
$$

Use Barina's [published verification below $2^{71}$](https://doi.org/10.1007/s11227-025-07337-0). The [project page](https://pcbarina.fit.vutbr.cz/) currently states a slightly larger verified interval; we retain the published power-of-two bound, and the boundary power itself converges. With this input,

$$
 \boxed{\quad x\text{ fails to reach 1}\quad\Longrightarrow\quad
       -\ln R(x)<1/12,\qquad R(x)>23/25.\quad}                     \tag{1}
$$

Success still implies $R(x)\le3/4$. The new upper bound on logarithmic loss is certified to be less than $0.083027$, compared to $0.214$ in Note 170a. The proof applies to both escape and entry into any hypothetical nontrivial cycle. It uses no density, pair law or distribution of future parity beyond a finite residue count. We do not reproduce the large published verification or a Lean formalization.

For attribution, compare the uniform distinct-trajectory packing lemma in Valbuena's [basin-density manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/tao-basin-densities.tex), and the elementary packing and tail bound developed in [Notes 107](107-density.md) and [170a](170a-distinct-score.md). We retain the latter's coarse analytic bound for the very far tail. The finite part below uses a different count.

## 2. Odd departures with a fixed number of steps

An odd unit is a positive odd number prime to 3. After the first odd departure, all subsequent sites are units (prime to 3), including all the odd ones. Thus a distinct list has at most one odd nonunit. Use the odd-to-odd map

$$
 S(v)=\frac{3v+1}{2^{a(v)}},\qquad a(v)=\nu_2(3v+1)\ge1
$$

on positive odds. If we follow $j$ odd departures starting at $v$, write $e$ for the sum of the valuation exponents. The exact identity is

$$
 S^j(v)=\frac{3^j}{2^e}v
             \prod_{i=0}^{j-1}\left(1+\frac1{3S^i(v)}\right).      \tag{2}
$$

Fix a distinct list of consecutive sites entirely above a positive even barrier $B$. Suppose the product at distinct odd sites in the list is bounded above by $C$ in the convention of the product in (2). We apply this to the preperiod and one lap for an eventual cycle (not repeating the final landing), or every finite prefix for escape. Let $U(X)$ count its odd unit sites at most $X$. For $X>B$, choose an integer valuation budget $h$, a number $1\le j<h$ of odd steps and a lower target height $B\le Y<X$ such that

$$
                         C3^j X\le2^h Y.                           \tag{3}
$$

Discard at most the last $j$ odd unit sites of the list to permit $j$ further odd steps within the list. Every other counted odd unit with $e\ge h$ has odd unit image at most $Y$, and these images are distinct because the list itself is distinct and the odd-index shift is fixed. For the remaining counted odds, their total valuation is less than $h$. Unlike a varying hitting-time map, this comparison does not create an extra multiplicity at the output.

## 3. Exact unit-word upper count in an interval

Given an odd start, the first $h-1$ shortcut parity bits **after** its initial odd bit determine whether its $j$th subsequent odd site occurs before shortcut date $h$. Equivalently $e<h$ exactly when at least $j$ of these $h-1$ bits are odd. The triangular parity-word bijection modulo $2^h$ therefore gives precisely

$$
                 A(h,j)=\sum_{k=j}^{h-1}\binom{h-1}{k}
$$

odd residue classes modulo $2^h$ with $e<h$. This can also be counted by compositions of the total valuation: a fixed composition of $e$ into $j$ positive parts specifies one odd class modulo $2^{e+1}$.

Set $X-B=q2^h+r$ with $0\le r<2^h$. For each such residue, the interval $(B,X]$ contains either $q$ or $q+1$ representatives. Consecutive representatives differ by $2^h$, a unit modulo 3, so at most $u(q)=q-\lfloor q/3\rfloor$ of $q$ representatives are prime to 3. At most $\min(A(h,j),\lceil r/2\rceil)$ of the eligible odd residues can obtain the extra occurrence (the extra residues occupy a consecutive cyclic interval of length $r$ modulo the even modulus). Consequently the unit exceptional count satisfies

$$
 D(B,X;h,j)=u(q)A(h,j)
  +[u(q+1)-u(q)]\min(A(h,j),\lceil r/2\rceil)                     \tag{4}
$$

as an upper bound. This uses the modulus-three restriction without assuming independence of parity words and residues modulo three.

Combining the good-image injection, exceptional count and discarded suffix proves

$$
 \boxed{U(X)\le U(Y)+j+D(B,X;h,j)\quad\text{whenever (3) holds}.}   \tag{5}
$$

The bound is valid for any finite distinct segment with the stated barrier and correction bound. It passes to infinite distinct rays by taking the supremum over finite prefixes. For an odd nonunit start we exclude that one site from $U$ and count its possible loss separately. In particular no condition on average growth or on the spacing of the low sites was used.

## 4. A finite grid with an analytic infinite tail

Take $B=2^{71}$ by the verified bound. The input $C=5/4$ follows from the weaker uniform product bound in Note 170a, whose integer tail calculation the new checker also reproduces. For any failing orbit the correction of every distinct subsegment is at most $1/R(x)<C$, so (5) applies.

For integers $K\ge1$ and $m=72,\ldots,512$, use grid points

$$
 X=i2^{m-K},\qquad 2^{K-1}<i\le2^K.
$$

There are $2^{K-1}$ subdivisions per dyadic interval. Start with the bound $U(B)=0$. At each new point initialize its upper bound by $X/2$ and minimize the right side of (5) over a finite collection of choices. Specifically, the checker tries $\max(2,m-K-4)\le h\le m$, the largest $j$ with $C3^j<2^h$ and up to nine smaller positive values. Round $C3^j X/2^h$ upward to the least earlier grid point $Y$ at least that large, taking $B$ when the value is smaller, and omit the choice if no such earlier point exists. All rounded-height comparisons and bounds use exact integers. There is no need to assert these choices are optimal. Let $G(X)$ be the resulting certified upper values.

With the grid listed in increasing order as $X_0=B,\ldots,X_n=2^{512}$, summation by parts gives

$$
 \begin{aligned}
 \sum_{\substack{v\in\mathcal O(x)\\v\text{ odd unit}}}\ln(1+1/(3v))
 &\le \frac13\int_B^\infty\frac{U(t)}{t^2}\,dt\\
 &\le\frac13\sum_{i=1}^n G(X_i)
          (1/X_{i-1}-1/X_i)
   +\frac{8}{3}\frac{(39/40)^{513}}{1-39/40}.                      \tag{6}
 \end{aligned}
$$

For the last term we used the all-site bound $N_m\le8(39/20)^m$ from Note 170a for levels $m>512$. An odd nonunit, if present, adds at most $1/(3\cdot2^{71})$ to the logarithmic loss. Define the resulting full upper bound to be $H(C,K)$.

Importantly, $H(C,K)$ can now replace the initial product constant. If $H(C,K)<\ln C'$ for a rational $C'>1$, then every failing orbit has correction product $1/R(x)<C'$ and all distinct segments again satisfy the hypotheses of (5) with $C'$.

Here are the three passes of the certificate. Displayed decimals merely summarize the exact rational comparisons.

| Input $C$ | Subdivisions per octave | Grid points including barrier | Upper $H(C,K)$ | Certified new $C'$ |
| --- | ---: | ---: | ---: | --- |
| $5/4$ | 8 | 3529 | 0.092108599488 | $10/9$ |
| $10/9$ | 16 | 7057 | 0.084934682978 | $12/11$ |
| $12/11$ | 64 | 28225 | 0.083026367264 | $25/23$ |

For each comparison with $\ln C'$ the checker uses the rational lower bound $t-t^2/2+t^3/3-t^4/4$, with $t=C'-1\in(0,1)$. It also checks $H(12/11,7)<1/12<\ln(25/23)$ by the same lower bound on the latter. This proves (1). The bootstrap is a finite series of valid implications, not an extrapolation of its numerical improvements.

## 5. Consequences and remaining gap

For an additional cycle with $J>0$ odd departures and $t$ shortcut steps in one lap, all its orbit sites are distinct over the lap. The return identity gives $R=3^J/2^t$. Equation (1) therefore imposes an absolute (not proportional to $J$) restriction

$$
                 0<t-J\log_2 3<0.121.                             \tag{7}
$$

The rational comparison uses the upper loss from the last pass and the lower bound $\ln 2>2(1/3+1/(3^3\cdot3)+1/(3^5\cdot5))$. In particular $t=\lceil J\log_2 3\rceil$ and the fractional part of $J\log_2 3$ is greater than $0.879$. For small or moderately large $J$ much stronger restrictions can follow from the minimum-height bound alone. The benefit of (7) is uniformity for arbitrarily large $J$; it does not exclude all integer possibilities.

For the moments $L_k$ and failure density $b$ of Note 170a, the same density inputs as there now give

$$
               b(23/25)^k\le L_k\le (1-b)(3/4)^k+b .
$$

The exponential separation factor for the scaled moments rises from $16/15$ to $92/75$. The existence of these moment limits still uses the basin-density input, and we have no upper bound on $L_k$ adequate to force $b=0$. This packing recurrence controls possible visits, not the existence of a failing orbit.

## 6. Reproduction

Run `python collatz/checks/odd-unit-packing.py` with assertions enabled. The script reconstructs the initial packing certificate, independently compares Pascal rows with the binomial coefficient formula, computes the grid recurrences over integers and checks the rational logarithm bounds. It also:

* Enumerates the actual parity histories for every odd residue through modulus $2^{12}$, checking the exceptional word count. It compares (4) against direct odd-unit interval counts in 1,584 small cases, including partially covered periods and wrapping residues.
* Extracts 35 finite high segments from seven ordinary trajectories, including $2^{127}-1$, tests their exact accelerated odd transitions, and checks 1,811 cumulative grid inequalities at smaller barriers. It does not assume those trajectories fail; all reach the known cycle.

All assertions passed. The tail calculation is independent of the sample trajectories. No simulation of a genuinely failing orbit, formal Lean build or independent reproduction of Barina's full verification is claimed. We have strengthened a deterministic necessary condition for failure, while the classical problem remains open.
