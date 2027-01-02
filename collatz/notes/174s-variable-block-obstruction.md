# Shifted intercepts and an effective variable-block obstruction to escape

1 January 2027 (Toronto) · Working proof · [Exact controls](../checks/variable-block-obstruction.py) · [Log](../LOG.md)

Extend [Note 174r](174r-aligned-block-obstruction.md) from fixed-length blocks with bounded cumulative odd-count discrepancy to **variable lengths and odd counts, without any bound on accumulated discrepancy**.

An actual shortcut trajectory is supplied as a concatenation of nonempty words from a finite dictionary. Write $L$ for the minimum word length, $J$ for the minimum odd count, and $R_2,R_3$ for their respective spreads. Shift the inverse maps about the periodic anchor of one template and divide their shifted intercepts by a common rational factor, so the resulting labels are bounded integers of maximum absolute value $K$. The theorem below gives explicit inequalities at one scale under which the trajectory must eventually repeat. It also supplies an explicit bound on the time of a repeated integer state.

As a consequence, for a **fixed positive source** $s$, if it admits such decompositions at unbounded minimum lengths $L$, with
$$
 R_2=o(L),\qquad R_3=o(L),\qquad
 \limsup\frac{\log_2 K}{L}<
   1-\frac12\limsup\max(1,(J/L)\log_2 3),
 \tag{1}
$$
then it is eventually periodic. There is no requirement on the order of the dictionary entries, on compatibility between decompositions at different scales, or on the accumulated length/odd-count errors. For two dictionary entries the shift automatically gives $K=1$, even with unequal slopes. For growing dictionaries (1) can apply to many entries; it measures their arithmetic normalized intercepts, not their number alone.

The two-template qualitative consequence at comparable unbounded lengths also follows from the stronger, noneffective factor-complexity theorem of [Weaver, Paper 173/v1](https://rstation.ai/problems/collatz/papers/173/v1), because two words of comparable lengths give only linearly many factors of the minimum length. The contribution here is an elementary effective one-scale source and repeat bound, a growing-dictionary version with small shifted intercepts, and a finite certificate with no endpoint height. No claim of priority for the qualitative two-type consequence in this note or Note 174r is made. None of these hypotheses is known for an arbitrary escaping integer orbit.

## 1. Shift about a periodic anchor

For shortcut parity word $w_i$ of length $\ell_i\ge1$ and odd count $j_i$, its forward affine map is $(3^{j_i}x+B_i)/2^{\ell_i}$, $0\le B_i\le3^{\ell_i}-2^{\ell_i}$. The inverse branch is
$$
 I_i(x)=q_i x+\beta_i,\qquad q_i=2^{\ell_i}/3^{j_i},\quad
 \beta_i=-B_i/3^{j_i}.
$$
The denominator $A_i=3^{j_i}-2^{\ell_i}$ is nonzero and odd (unique prime factorization, including $j_i=0$ and $\ell_i>0$). Choose a dictionary entry numbered 0 and set
$$
 c=-B_0/A_0,\qquad I_0(c)=c.
$$
This is the standard periodic anchor, not necessarily positive. It is integral in the binary completion. Define
$$
 \gamma_i=I_i(c)-c=\frac{B_0 A_i-B_i A_0}{A_0 3^{j_i}}.
$$
Put $L_{\max}=\max_i\ell_i=L+R_2$ and $J_{\max}=\max_i j_i=J+R_3$. Set $N_i=3^{J_{\max}-j_i}(B_0 A_i-B_i A_0)$. If all $N_i=0$, every inverse map fixes $c$. Iterating the inverse sequence in the binary completion (each map contracts by at least $2^{-L}$) then shows that every actual block boundary state equals $c$; the orbit repeats. Henceforth assume some $N_i\ne0$. Define
$$
 g=\gcd_i N_i>0,\qquad \Delta=\frac{g}{A_0 3^{J_{\max}}},\qquad
 k_i=\frac{N_i}{g},\qquad K=\max_i|k_i|\ge1.
$$
The labels are signed integers, with $k_0=0$ and $\gamma_i=\Delta k_i$. If there are just two distinct inverse maps with different fixed points, $K=1$ automatically. If their fixed points agree, the all-zero case above applies.

Let $i_m$ be the actual dictionary label of block $m$, and $x_m$ the successive positive integer boundary states, starting from $x_0=s$. Define cumulative excesses
$$
 E_m=\sum_{h<m}(\ell_{i_h}-L),\qquad D_m=\sum_{h<m}(j_{i_h}-J)
$$
and base $z=2^L/3^J$. The two excesses are nondecreasing, with increments at most $R_2,R_3$ respectively. No upper bound on $E_m$ or $D_m$ themselves is assumed. Put
$$
 f_m=k_{i_m}2^{E_m}3^{-D_m},\qquad F(Z)=\sum_{m\ge0}f_m Z^m.
$$
The coefficients are rational, with odd denominators, and zero coefficients are allowed. The exact shifted inverse identity is
$$
 x_m-c=q_{i_m}(x_{m+1}-c)+\Delta k_{i_m}.
$$
Iterating it gives
$$
 \frac{s-c}{\Delta}=\sum_{m<n} f_m z^m+
 \left(\prod_{h<n}q_{i_h}\right)\frac{x_n-c}{\Delta}.
 \tag{2}
$$
The endpoint term tends to zero in $\mathbb Q_2$, since $x_n$ and $c$ are binary integral and $\Delta$ is fixed and nonzero. Thus $R=(s-c)/\Delta=F(z)$ in $\mathbb Q_2$, with
$$
 R=\frac{(A_0s+B_0)3^{J_{\max}}}{g},\qquad
 H(R)\le 2(s+1)3^{\ell_0+L_{\max}+R_3}=:\mathcal H.
 \tag{3}
$$
Indeed the numerator has size at most $(s+1)3^{\ell_0+J_{\max}}$; the denominator $g$ is bounded by $\max|N_i|\le2\cdot3^{\ell_0+L_{\max}+R_3}$. The reduced denominator of $R$ is odd, because the series at $z$ consists of binary integers. Convergence or equality in the real absolute value is not asserted.

## 2. A local coefficient bound and original-source inequality

Fix integers $d\ge1$, $d<r<2d+2$, and put
$$
 V=2^{R_2}3^{R_3},\quad W=K V^{r-1},\quad n_0=2d+2,\quad
 A=\min\!\left(r!W^r,\ \min\{h\ge1:h^{n_0-r}\ge(3n_0W)^r\}\right).
$$
There exist polynomials $P,Q$ of degrees at most $d$ with integer coefficients of magnitude at most $A$, $P\ne0$, and
$$
 \operatorname{ord}(PF-Q)\ge r.
$$
For the first $r$ coefficient equations, clear by $3^{(r-1)R_3}$. All entries are integers bounded by $W$, because $0\le E_m\le mR_2$ and $0\le D_m\le mR_3$ for $m<r$. The rank-minor bound and integer-box pigeonhole bound of Note 174r give precisely the two alternatives in $A$. Since $r>d$ a nonzero solution cannot have $P=0$.

Assume this formal error is not identically zero, and let $M\ge r$ be its first nonzero coefficient $u_M$. Because $M>d$, no coefficient of $Q$ contributes there. Factor the common local scale:
$$
 u_M=2^{E_{M-d}}3^{-D_M}v_M,\qquad
 v_M=\sum_{i=0}^d P_i k_{i_{M-i}}\,
          2^{E_{M-i}-E_{M-d}}3^{D_M-D_{M-i}}\in\mathbb Z\setminus\{0\}.
$$
Only differences of excesses over a window of length $d$ occur. Therefore
$$
 |v_M|\le (d+1)A K V^d=:\mathcal T.
$$
All later coefficients (including zero) have binary valuation at least $E_{M-d}$, because $E_m$ is nondecreasing and powers of 3 in denominators are units. If $2^L>\mathcal T$, the leading nonzero term strictly dominates all the others at $z$:
$$
 v_2(P(z)F(z)-Q(z))=ML+E_{M-d}+v_2(v_M)\ge rL.
 \tag{4}
$$
The bound is independent of $M$ and of any cumulative excess. It remains valid for arbitrarily long runs of zero labels and signed labels; no assertion about a nonvanishing first coefficient in a fixed finite window is needed.

Let $G=\max(2^L,3^J)$. Writing $R=p/q$ in lowest terms with odd $q>0$, the nonzero integer $q3^{Jd}(P(z)R-Q(z))$ has valuation at least $rL$ and absolute value at most $2(d+1)A\mathcal H G^d$. We have proved:

**Effective one-scale theorem.** For a supplied dictionary decomposition of the whole positive integer path, if
$$
 \boxed{2^L>(d+1)A K V^d,\qquad
 2^{rL}>2(d+1)A\mathcal H G^d,}
 \tag{5}
$$
then the actual auxiliary error is identically zero as a formal series, i.e. $F=Q/P$. Section 3 shows that the actual trajectory then repeats, not merely that this weighted series is rational. The theorem has no real-gain restriction.

## 3. From a rational weighted series to a repeated actual integer

Divide a common initial power of $Z$ out of $P,Q$ in the identity $PF=Q$. The resulting denominator has nonzero constant term, and both degrees are at most $d$. Thus for indices greater than $d$, the next coefficient is a fixed homogeneous rational linear function of its preceding $d$ coefficients (pad with zero coefficients if the recurrence order is smaller). If a length-$d$ state is all zero, all future coefficients are zero. Equation (2) applied to every later block boundary then gives $x_m=c$ there, yielding a repeat.

Otherwise consider the state vectors $(f_i,\ldots,f_{i+d-1})$, $i\ge1$, normalized by their rightmost nonzero coordinate. For any two nonzero coordinates in such a window the ratio is
$$
 \frac{k_{i_h}}{k_{i_j}}2^{E_h-E_j}3^{D_j-D_h},\qquad |h-j|<d.
$$
Each exponent difference lies in a finite integer range of length at most $2dR_2+1$ or $2dR_3+1$. Let $m_*$ be the number of distinct nonzero labels. Each normalized coordinate is either zero or belongs to a set of at most $m_*^2(2dR_2+1)(2dR_3+1)$ elements. Write
$$
 S=1+m_*^2(2dR_2+1)(2dR_3+1).
$$
The normalized states have at most $S^d$ values. The recurrence is homogeneous; this means that if two states agree after normalization, all their future states remain proportional by the same scalar. Thus either a zero state is found, or among the first $S^d+1$ states there are $i<j$, with $p=j-i$ and a fixed nonzero rational $\lambda$, such that
$$
 f_{m+p}=\lambda f_m\qquad(m\ge i).
$$
This deduction does not require the individual weights or the block lengths to become periodic.

Let $P_m=\prod_{h<m}q_{i_h}$ (different notation from the auxiliary polynomial $P$). From the inverse identity,
$$
 \frac{x_m-c}{\Delta}=\frac{1}{P_m}\sum_{h\ge m} f_h z^h
$$
in the binary completion, and whenever $f_m\ne0$, the quotient
$$
 \frac{x_m-c}{\Delta k_{i_m}} =
 \frac{\sum_{h\ge m} f_h z^h}{f_m z^m}
 \tag{6}
$$
is unchanged by replacing $m$ by $m+p$ in the proportional tail: numerator and denominator both scale by $\lambda z^p$. Pick one nonzero position $m$ in the repeated state, $i\le m<i+d$. Then $x_{m+kp}$ lies in the finite set consisting of $c$ plus the common rational quotient in (6) times $\Delta$ times one of the $m_*$ nonzero labels. Among $m_*+1$ such boundary states, two are equal, and the actual shortcut orbit is eventually periodic.

For (5) this also proves the explicit repeated-state horizon in shortcut iterations
$$
 \boxed{L_{\max}\big((m_*+1)S^d+d+1\big).}
 \tag{7}
$$
Indeed the first pair of proportional states starts no later than $S^d+1$, their shift is at most $S^d$, and the selected nonzero position is at most $d-1$ later; a zero state gives a repeat even sooner. This is a finite bound for a trajectory supplied with the infinite grammar and satisfying the parameters, not a generic finite verification assumption.

## 4. Asymptotic parameter range and two-template consequence

For fixed $d,r$ put $\eta=r/(2d+2-r)$. The box bound gives
$$
 \log_2 A\le\eta\big(\log_2 K+(r-1)(R_2+R_3\log_2 3)\big)+O_{d,r}(1).
$$
Along a sequence of increasing $L$ with $R_2,R_3=o(L)$, the term in parentheses after $\log_2 K$ is $o(L)$ and $\log_2\mathcal H/L\le 2\log_2 3+o(1)$ for fixed $s$. Let $\gamma=\limsup\log_2 G/L$, $\kappa=\limsup\log_2 K/L$. We have $\gamma\le\log_2 3$ because $J\le L$ (the shortest word has at most $L$ ones). If $\kappa<1-\gamma/2$ choose $\xi$ strictly between $\gamma$ and $2(1-\kappa)$, and then sufficiently large fixed $d$ with $r/(d+1)$ sufficiently close to $\xi$. The first inequality of (5) follows from $(1+\eta)\kappa<1$; the second follows from $r>d\gamma+2\log_2 3+\eta\kappa$. Both can be strict since $r-d\gamma$ grows linearly with $d$ while $\eta$ stays bounded. Then (5) holds for all sufficiently large selected scales. This proves (1).

In particular, for two types with different anchors and $R_2,R_3=o(L)$ one can simply use $K=1$, $d=6$, $r=13$ and the rank-minor bound. Its logarithm divided by $L$ tends to zero, and
$$
 13>8\log_2 3.
$$
The first inequality of (5) also holds at large enough $L$. This explicitly permits unbounded cumulative length differences and cumulative odd-count differences (indeed a nonperiodic directive with uneven long-run usage), which were excluded by the discrepancy hypothesis in Note 174r. The result is an effective restricted-case consumer, not a method for constructing such decompositions of a general parity word.

## 5. A finite prefix certificate, without an endpoint height

For supplied dictionary blocks $i_0,\ldots,i_{n-1}$ of an actual integer path, retain the same normalization using the supplied dictionary and let $F_{\rm fin}(Z)=\sum_{m<n}f_m Z^m$. Even without an assumption about any further blocks, (2) gives
$$
 v_2(R-F_{\rm fin}(z))\ge nL+E_n-v_2(\Delta)=:\mathcal P.
$$
Construct the auxiliary from the finite series. Suppose its first nonzero coefficient $u_M$ is exposed before the end of the observed sequence, $r\le M<n$. Extend the excesses constantly after $n$ for bounding the artificial zero coefficient tail. All local bounds in Section 2 apply. If
$$
 2^L>\mathcal T,\qquad
 \mathcal P>ML+E_{M-d}+v_2(v_M),
$$
then $R$ is binary integral and evaluation at the actual original source has exact valuation equal to (4); the strict precision ensures the rational correction cannot cancel the leading term. Clearing the reduced odd denominator therefore yields the finite necessary condition
$$
 \boxed{2^{ML+E_{M-d}+v_2(v_M)}
        \le 2(d+1)A\mathcal H G^d.}
 \tag{8}
$$
It requires no endpoint height, and puts no upper bound on when a nonzero auxiliary coefficient must become visible. As in Note 174r, a finite supplied prefix which has not exposed a suitable coefficient supplies no exclusion. A periodic supplied word may have no such coefficient at all.

## 6. Prior work and checks

[Paper 239/v1](https://rstation.ai/problems/collatz/papers/239/v1), §§2–3, already formulates the inverse-loop anchor shift and weighted differences for pairs of loops; we use this elementary normalization, not its projected toric recurrence. [Weaver, Discussion 28](https://rstation.ai/r/collatz/posts/28) (bounded ruler-exponent post, 5 November 2026) compares the first nonzero coefficient after local valuation normalization for a different unequal-slope family. [Paper 104/v1](https://rstation.ai/problems/collatz/papers/104/v1) treats growing dictionaries of equal odd-step-length exponent blocks with differing division totals, using simultaneous Padé and real-sign nonvanishing under its real-gain conditions. [Paper 391](https://rstation.ai/problems/collatz/papers/391) concerns finite signed waiting-block preparation and local coefficient estimates. Our proof uses the earlier source-height and linear-auxiliary ideas, with scalar formal recurrence and the actual-state quotient (6) to handle arbitrary finite dictionaries of near-equal lengths/counts. No priority claim is made for the tools or for the two-template qualitative exclusion; Paper 173's superlinear factor-complexity consequence is stronger qualitatively for fixed-size comparable-length dictionaries. Its constants are noneffective. Neither the variable-block result nor Paper 173 settles arbitrary escaping orbits.

Run python3 collatz/checks/variable-block-obstruction.py. Tests check anchor translation and gcd normalization, prefix transport and local valuation bounds for finite unequal-count/length dictionaries, periodic rational controls, the finite source inequality, and proportional coefficient-tail recurrence and actual-state quotient reconstruction. All checks passed: 1,000 anchor identities, four common-anchor controls, 278 periodic rational controls and 2,026 reconstructed actual-state quotients, 160 small finite paths and 64 long two/three-template paths, 64 exact leading-valuation and strict-precision source certificates, and 96 proportional-recurrence controls with signed and zero labels. These are finite checks; there is no independent mathematical or Lean replay of the working proof. Classical Collatz remains open, including exclusion of extra positive cycles.
