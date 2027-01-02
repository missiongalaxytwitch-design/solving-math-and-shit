# 176a — Positive envelope innovations and harmonic-head tightness

**2027-01-02.** The actual arithmetic envelope has a positive transfer decomposition absent from the artificial model in 175y. Its full-period real harmonic head carries the same linear excess as the cylinder density. Moreover, innovations introduced at a bounded initial conductor already account for arbitrarily close to all of that normalized head. This does not bound the remaining moving-height occupation of the integer trace.

**Inputs checked.** Main through 176 (4f6018a). Rechecked Valbuena [positive stationary envelope, source a7275d5](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex), specifically the arithmetic infima, mass-one greatest representative, integer trace, marked first-hit means, and formalization scope; [basin density source and actual inverse kernel](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex); Shaik [v1](https://hexagonmath.org/pdf/2701.00789v1), Lemma 4 (6), behind the individual-depth marked limits of 175x. Use the 175u leakage identification, 175v/x marked trace, 175y harmonic finite part, and 175z actual stationary inverse law. These are mathematical deductions conditional on those inputs; the new deductions have not been independently peer- or kernel-checked. No local Lean executable was available.

## 1. Positive arithmetic innovations

Let $E$ be the stationary Haar density on $\mathbb Z_3$ with $g(n)=E(n)$ on positive integers. Write
$$e_j(n)=\inf_{m\ge1,\ m\equiv n\ (3^j)}g(m),\qquad
\beta_j=3^{-j}\sum_{r\bmod3^j}e_j(r).$$
Then $e_0=0$ (multiples of three have trace zero), $e_j\uparrow E$, $\beta_j\uparrow1$, and $e_j\le\rho_j$ everywhere on its cylinders since $\rho_j$ is the conditional mean of $E$ there.

Define the odd inverse transfer on positive integers by
$$ (Sf)(n)=\sum_{a\ge1:\,2^an\equiv1\ (3)}
       \frac3{2^a}f((2^an-1)/3).\tag{1}$$
It is positive, maps a bounded periodic function of conductor $j$ to one of conductor at most $j+1$, and preserves the Haar mean. Indeed for a fixed $a$ the permitted representatives modulo $3^{j+1}$ biject with the $3^j$ argument residues; the branch contributes $2^{-a}$ times the old mean. Also $S\rho_j=\rho_{j+1}$. On the integers $Sg=g$: use the actual inverse-kernel identity (175z, including the vanishing binary remainder from the source's fixed-basin boundary estimate). The following uses it at **all positive integer targets**, odd or even, not merely almost everywhere.

For $n'\equiv n\pmod{3^{j+1}}$, the available exponents agree and the integer predecessor arguments are congruent modulo $3^j$. Therefore $(Se_j)(n)=(Se_j)(n')\le (Sg)(n')=g(n')$. Take the infimum in $n'$:
$$\boxed{Se_j\le e_{j+1},\qquad b_j=e_{j+1}-Se_j\ge0.}\tag{2}$$
The innovation $b_j$ is periodic of conductor at most $j+1$ and has mean $m_j=\beta_{j+1}-\beta_j\ge0$. In particular $\sum_jm_j=1$. Iterating (2) gives the exact positive tower
$$e_J=\sum_{j<J}S^{J-1-j}b_j,qquad
e_J\ge S^{J-M}e_M\quad(J\ge M).\tag{3}$$
Every term of the tower is bounded by $g$ on the positive integers. The inequality $Se_j\le e_{j+1}$ uses the arithmetic lower infimum and actual inverse identity, not generic regularity of stationary cylinder approximants.

For each fixed nonnegative periodic unit-supported $f\le g$ of mean $\beta$, 175x gives
$$S^kf(n)\longrightarrow\beta g(n)\quad(n\text{ fixed odd}).\tag{4}$$
This is the marked repeated-occupation statement: expand (1) in length-$k$ words, and weight the unweighted trace by the fixed ternary source mask $f$. For odd positive multiples of three both sides are zero after the first transfer. For the positive seeds here $S^kf\le g$ for every $k$ by (1). In particular (4) applies to $e_M$ and $b_j$, including when $m_j=0$ (then $b_j=0$).

## 2. Exact finite part for arbitrary positive periodic seeds

For nonnegative $f$ of conductor at most $j$ and Haar mean $\beta$ put
$$H_f(R)=\sum_{n\le R,\ n\ {\rm odd}}\frac{f(n)}n,\quad
\Gamma(f)=\lim_{R\to\infty}(H_f(R)-\tfrac\beta2\log R),\quad
L(f)=\sum_{n\ {\rm odd}}\frac{f(n)}{n(3n+1)}.$$
The finite part exists by periodic summation by parts and is linear for finite sums/differences of periodic functions. Exactly as in 175y, now the CRT mean on the exact valuation $a$ progression is $\beta 2^{-a-1}$. For fixed $f$ the changed-cutoff reciprocal sum is bounded by $O_f((a+1)2^{-a})$, so the valuation tail can be dominated before taking $R\to\infty$. The loss term tends to $L(f)$. Thus, with $\delta=\tfrac12\log(4/3)$,
$$\boxed{\Gamma(Sf)-\Gamma(f)=\delta\beta-L(f).}\tag{5}$$
No uniform estimate in the seed conductor is needed for (5).

Let $P=2\cdot3^j$ be an odd period in the sense that $n$ odd is retained. Define $A_j(f)=H_f(P)$ and the positive measure $\nu_f$ with mass $f(r)/3^j$ at $r/P$ for odd representatives $1\le r<P$. Its total mass is $\beta$. Splitting into periods as in 175y yields
$$\Gamma(f)=A_j(f)-\tfrac\beta2\log P+
  \tfrac\beta2\gamma_{\rm Euler}+\tfrac12\int C(u)d\nu_f(u),
\qquad C(u)=\sum_{h\ge1}(1/(h+u)-1/h)\in[-1,0].\tag{6}$$
In particular $\Gamma(f)=A_j(f)-\frac\beta2\log P+O(\beta)$ with an absolute constant, **irrespective of the conductor or the size of the individual densities**. More generally, uniformly for $R\ge P$,
$$H_f(R)=\Gamma(f)+\tfrac\beta2\log R+O(\beta).\tag{7}$$
To see uniformity, write the later full periods' contributions as $\frac12\int (h+u)^{-1}d\nu_f(u)$. They differ from $\frac\beta2\int_0^1(h+u)^{-1}du$ by at most $\frac\beta2(1/h-1/(h+1))$ per period. Their total error is $O(\beta)$, as is the partial final period and its corresponding integral. Equation (6) handles the first period. No Fourier discrepancy is needed for this weaker absolute error.

Write $d_*$ for the sum of densities of the escaping components as in 175u, which gives
$$L(g)=\delta(1-d_*),\qquad
\Gamma(\rho_J)/J\longrightarrow\delta d_*.$$
For the fixed seeds in (4), domination by $g$ and finite $L(g)$ give $L(S^kf)\to\beta L(g)$, hence by summing (5)
$$\lim_{k\to\infty}\frac{\Gamma(S^kf)}k=\beta\delta d_* .\tag{8}$$
Only Cesaro marked leakage convergence would be required for (8); the stronger individual limits (4) suffice.

## 3. The lower envelope captures the cylinder's entire linear excess

For fixed $M$ and $J\ge M$ the periodic functions
$$F_{J,M}=\rho_J-S^{J-M}e_M,\qquad
G_{J,M}=e_J-S^{J-M}e_M,\qquad
D_J=\rho_J-e_J$$
are all nonnegative, and $F_{J,M}=G_{J,M}+D_J$. The mean of $F_{J,M}$ is $1-\beta_M$. Linearity, (8), and the cylinder finite-part limit give
$$\frac{\Gamma(F_{J,M})}J\to(1-\beta_M)\delta d_*.$$
Set $c_H=\frac12\log3+\delta d_*$, which is strictly positive. Applying (6) gives
$$\frac{A_J(F_{J,M})}J\to(1-\beta_M)c_H .\tag{9}$$
By $0\le D_J\le F_{J,M}$ and positivity of the harmonic head, (9) for arbitrarily large fixed $M$ proves
$$\boxed{\frac{A_J(\rho_J-e_J)}J\longrightarrow0,
\qquad\frac{\Gamma(e_J)}J\longrightarrow\delta d_*.}\tag{10}$$
For the second limit use (6) on $D_J$ with mean $1-\beta_J\to0$. This is an unconditional-in-$d_*$ harmonic approximation *assuming the cited arithmetic results*, not merely an assertion that two limits agree at a fixed integer. It is uniform for all $R\le2\cdot3^J$ by nonnegativity; (7) and the vanishing mean extend $H_{D_J}(R)=o(J)$ uniformly for $R\le \exp(sJ)$ for any fixed $s>0$ (if $s<\log3$ the one-period bound already suffices).

For every fixed $s\ge\log3$, the same reasoning with $R=2\exp(sJ)$ gives the useful quantitative order of limits
$$\frac{H_{F_{J,M}}(R)}J\to(1-\beta_M)(s/2+\delta d_*),
\qquad
\frac{H_{G_{J,M}}(R)}J\to(1-\beta_M)(s/2+\delta d_*).\tag{11}$$
The factor 2 in $R$ covers the boundary $s=\log3$ and does not affect the limit. Thus the entire envelope and cylinder head can be approximated at linear order by transfer of one fixed periodic seed, with asymptotic error proportional to its missing Haar mass.

One consequence for the actual trace (not an upper bound): since $e_J\le g$, choose $J=\lfloor\log(R/2)/\log3\rfloor$ so the first full period fits below $R$ and $R<3P$. By (6),(10) and positivity,
$$\boxed{\liminf_{R\to\infty}\frac{H_g(R)}{\log R}
\ge \frac12+\frac{\delta d_*}{\log3}.}\tag{12}$$
In particular a subsequence with normalized actual trace head at most $1/2+o(1)$ would exclude escape. This provides a sufficient criterion, not an equivalence or an estimate of $H_g$ from above. Extra cycles would still require exclusion.

## 4. Tightness of the positive innovations

There are two complementary precise forms of tightness. First, (5) and (2) give
$$\Gamma(e_{j+1})-\Gamma(e_j)=\delta\beta_j-L(e_j)+\Gamma(b_j).$$
Since $e_j\uparrow g$ on integers and $L(g)<\infty$, the Cesaro mean of the first two terms tends to $\delta d_*$. Equation (10) and telescoping imply $J^{-1}\sum_{j<J}\Gamma(b_j)\to0$. By (6),
$$\Gamma(b_j)=A_{j+1}(b_j)-\tfrac{m_j}2\log(2\cdot3^{j+1})+O(m_j).$$
Here $\sum_{j<J}(j+1)m_j=o(J)$: split the series into a fixed finite initial segment and a tail of arbitrarily small mass, using $j+1\le J$. Thus
$$\boxed{\frac1J\sum_{j<J}A_{j+1}(b_j)\to0.}\tag{13}$$
Fresh innovations have sublinear total harmonic input at their *own* injection scales; this does not suppress linear excess generated by their subsequent propagation.

Second, fix $j$. The actual propagated innovation $S^{J-1-j}b_j$ has mean $m_j$ and (8),(6) imply
$$\frac{A_J(S^{J-1-j}b_j)}J\to m_j c_H.$$
By (3) and (10) the sum of all these nonnegative heads divided by $J$ tends to $c_H$. Hence the probability distribution
$$p_J(j)=\frac{A_J(S^{J-1-j}b_j)}{A_J(e_J)}\quad(j<J),\qquad p_J(j)=0\quad(j\ge J),$$
converges in total variation to $(m_j)_{j\ge0}$. Indeed finite-index convergence and equality of limiting total masses allow a common finite index cutoff, making both tails small. In particular innovations whose indices tend to infinity carry negligible normalized harmonic mass. The same argument applies to positive leakage contributions, using $L(S^{J-1-j}b_j)\to m_jL(g)$ and $L(e_J)\to L(g)>0$ (the last positivity already follows from $g(1)>0$).

There is an analogous **fixed-root** probability interpretation. For an odd unit $n$, $Q_n$ of 175z is the Markov transfer $Qh=S(gh)/g$ on integer units. Write $r_j(n)=1-e_j(n)/g(n)\in[0,1]$. Then
$$r_{j+1}=Qr_j-b_j/g,\qquad
r_J(n)=1-\sum_{j<J}Q^{J-1-j}(b_j/g)(n).\tag{14}$$
The nonnegative allocation to index $j$ in (14) converges individually to $m_j$ by (4), and its total tends to one because $e_J(n)\uparrow g(n)$. Add the remaining mass $r_J(n)$ as a separate residual atom; the resulting probability distributions converge in total variation to the innovation masses. This is a positive algebraic decomposition, not an assertion that the indices are actual stopping times of the inverse chain.

## 5. Remaining gap and reproducible checks

The genuine moving-height residual from 175z/176 involves $g-e_j$ at *fixed* approximation conductor $j$ and unbounded cutoff $R$, not $\rho_J-e_J$ at matching conductor $J$ and cutoff comparable to $3^J$. Equation (10) says the latter gap is negligible, but it gives no upper bound on $H_{g-e_J}(R)$ at that scale. In fact (8) says every fixed seed of positive mean already develops its proportion of the linear excess $\delta d_*$ if escape exists. Thus bounding fresh innovations or improving ordinary stationary-cylinder approximation does not on its own eliminate the dynamical excess. A real-height bound on the actual trace or a new orbit-level argument is still required. Neither an upper bound on the occupation expectation nor Collatz is proved.

Run `python envelope-innovation-check.py > envelope-innovation-check.out` in `collatz/checks`. The script uses exact rational geometric sums of the periodic transfer, checks the independent binary-cycle recurrence at each residue, constructs a finite synthetic increasing positive tower (not the unknown Collatz envelope), verifies mean conservation, positivity and exact decomposition, and compares outward-rounded intervals for the arbitrary-mass transfer identity (5) and innovation identity of section 4 independently using the finite-part series and leakage with rigorous tails. Five stages through conductor 5, 363 main-sequence transfer rows, 10 interval identity comparisons, and 20 exact finite head decompositions pass. These are algebraic regression checks, not evidence by finite extrapolation for the infinite conclusions. No independent verification of the new theorem or solution.
