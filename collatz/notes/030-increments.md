# A lower bound on later threshold increments

1 January 2027 · Working proof · [Checks](../checks/increments.py) · [Threshold table](../data/thresholds.csv) · [Log](../LOG.md)

[Note 028](028-ladders.md) turns escape into boundedness of increasing thresholds $K_R$. Its minimum increment is $(2/3)^R/3$. Could all sufficiently late increments stay within a fixed factor of that size?

**No.** The scaled increments must exceed every fixed bound. When $K_R$ is modest this must happen even within specified ranges of late ranks. The proof uses only finite winning prefixes. Multiplying the elementary increment by any of the extra factors below still leaves a summable sequence, so escape remains open.

## 1. Statement

Put $a=3/2$, $K_0=1$. For $0\le S<R$ set

$$
J(S,R)=\max_{S\le i<R}a^i(K_{i+1}-K_i),\qquad
M(S,R)=\max_{S\le i<R}a^i(K_R-K_i).
$$

Then $1/3\le J\le M\le3J$ by Note 028 and geometric summation. Choose

$$
S=S(R)=
\begin{cases}
\lceil\sqrt R\rceil &\text{if }K_R\le 2^{\lceil\sqrt R\rceil},\\
0&\text{otherwise}.
\end{cases}
$$

We obtain three conclusions.

* With elementary arguments alone, $J(S,R)\ln(12J(S,R))\gg\ln\ln R$ for all sufficiently large $R$.
* Given $\kappa\ge1$ with $|u\ln2-v\ln3|\gg d^{-\kappa}$ for $1\le v\le u\le d$, for all sufficiently large $R$ we have
  $$
  J(S,R)\gg_\kappa \frac{(\ln R)^{2/\kappa}}{\ln\ln R}. \tag{1}
  $$
* For infinitely many $R$, again by elementary arguments,
  $$
  J(S,R)\gg\frac{(\ln R)^2}{(\ln\ln R)^2}. \tag{2}
  $$

Section 5 distinguishes the published and preprint inputs for (1). If a finite ceiling $K_*$ exists, the later-rank case $S=\lceil\sqrt R\rceil$ applies eventually. Thus $K_*-K_i$ cannot be $O(a^{-i})$, since $K_*-K_i\ge K_{i+1}-K_i$.

## 2. Turning increments into bounds on individual blocks

Use $T(x)=(3x+1)/2$ for odd inputs and $x/2$ otherwise. Choose a positive integer start $m$ winning rank $R$ and stop at its first hit of $R$, at date $N$. Write $x_i=T^i(m)$ and $G_i=3^{P_i}/2^i$ where $P_i$ counts odd departures before date $i$. Thus $K_R=x_N/G_N$ and $G_i>1$ for $1\le i\le N$.

The rank $r_i$ of the prefix at $i$ counts the dates $s<i$ with $G_s<G_t$ for every $s<t\le i$. At the final date list these marks and the endpoint as $0=t_0<\cdots<t_R=N$. Every block $[t_j,t_{j+1})$ has multiplier $A_j=G_{t_{j+1}}/G_{t_j}\in(1,a]$. Equality with $a$ occurs exactly for single odd steps. For any prefix $G_i\le a^{r_i}$. See [Note 028, §3](028-ladders.md#3-a-finite-test-at-every-rank).

Let $M=M(S,R)$. The first hit ends in an odd step from rank $R-1$, so

$$
K_R-K_{R-1}\ge\frac{1}{3G_{N-1}}=\frac1{2G_N},
\qquad a^R/G_N\le3M. \tag{3}
$$

Define $D_i=G_iK_R-x_i$ and $F_i=\sum_{s=i}^{N}G_i/G_s$. The finite counterpart of [Note 029, equation (5)](029-ceiling.md#4-a-finite-endpoint-means-uniform-expansion) is

$$
D_i=\tfrac13\sum_{i\le s<N,\ x_s\ \mathrm{odd}}G_i/G_s,
\qquad F_i=4D_i+2G_i/G_N-1. \tag{4}
$$

Indeed telescoping $G_i/G_s-G_i/G_{s+1}$ gives $D_i$ minus the even sum equal to $1-G_i/G_N$. The terminal term in $F_i$ is essential.

Write $q_j=G_{t_j}/a^j$ and $\delta_j=\ln(a/A_j)$. Then

$$
1=q_0\ge q_1\ge\cdots\ge q_R\ge(3M)^{-1},\qquad
q_{j+1}=q_j e^{-\delta_j}.
$$

At each $t_j\le i<t_{j+1}$ with $j\ge S$, the first $j$ final blocks are intact in the decomposition through $i$. Their boundaries survive, and every interior date has already seen the smaller gain at the following boundary. Hence $j\le r_i<R$ and $G_i\le q_j a^{r_i}$. Since $x_i/G_i\ge K_{r_i}$, this gives

$$
D_i\le M q_j,\qquad G_i/G_N\le2M q_j,\qquad F_i\le8M q_j.
$$

This also bounds $F_{t_{j+1}}$ by $8M q_j$, using monotonicity of $q_j$ or $F_N=1$. With $d_j=t_{j+1}-t_j$, telescope $F_i=1+(G_i/G_{i+1})F_{i+1}$ as in Note 029. Since $F_i>1$ before the endpoint,

$$
a\ge A_j=\frac{F_{t_{j+1}}}{F_{t_j}}\prod_{i=t_j}^{t_{j+1}-1}\frac{F_i}{F_i-1}
\ge \frac{\exp(d_j/(8M q_j))}{8M q_j}.
$$

Consequently

$$
d_j\le 8M q_j\ln(12M q_j)\le q_j L,\qquad L=8M\ln(12M). \tag{5}
$$

## 3. How many blocks contain an even step?

We give a self-contained version with loose constants of the polynomial method in [Plasma L15467, local estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers.md). We use an integer grid so the coefficient argument needs only ordinary polynomials.

**Cover lemma.** In $n$ steps from a positive integer $x$, suppose all even departures are covered by $k$ intervals of at most $d$ consecutive dates, $d\ge1$. Then

$$
n\ge 10^{20(k+1)}(d+1)\quad\Longrightarrow\quad
\log_2(x+1)>n/10. \tag{6}
$$

Set $X_i=T^i(x)+1$. The odd rule multiplies $X_i$ by $a$, and the even rule replaces it by $(X_i+1)/2$. With $p_i$ the earlier odd count, iteration gives

$$
X_0+\sum_{0\le i<n,\ E}3^{i-p_i}(2/3)^i=2^n X_n/3^{p_n}. \tag{7}
$$

Let $\epsilon=10^{-5}$. Take one date $b$ in each interval, dropping unused intervals. Among the $10^{5k}+1$ vectors of fractional parts of $100jb/n$ for $0\le j\le10^{5k}$, two occupy the same box of side $\epsilon$ in each coordinate. Taking their difference gives a multiple $q$ of 100 with $100\le q\le100\cdot10^{5k}$ and $qb/n$ within $\epsilon$ of an integer simultaneously. Use $q=100$ when $k=0$.

Set $\ell=\lfloor n/q\rfloor$. The size assumption gives $q,(k+1)(d+1)\le\epsilon\ell$ and $\ell\ge10^7$. Each even date has a representation $i=m_i\ell+r_i$, $0\le m_i\le q$, $|r_i|\le4\epsilon\ell$, by allowing errors $d$, $\epsilon n/q$ and $q$ for the interval, box and rounding respectively.

Define $W=(2/3)^\ell$, $U=6^{\lceil4\epsilon\ell\rceil}$ and

$$
A(z)=UX_0+\sum_{i:E} U 3^{i-p_i}(2/3)^{r_i}z^{m_i}.
$$

All coefficients are nonnegative integers. The sum of coefficients apart from the displayed $UX_0$ is at most $2^{20\epsilon\ell}$. Indeed $i-p_i\le kd\le\epsilon\ell$, and with $b=\lceil4\epsilon\ell\rceil$ each summand is at most $3^{2b+kd}$. There are at most $kd$ summands. Also $U\le2^{20\epsilon\ell}$. By (7), $A(W)$ has 2-adic valuation at least $n$.

Put $s=55q/100$. There is a nonzero integer polynomial $P$ of degree at most $s$ with coefficients bounded in magnitude by $2^{0.05\ell}$ such that $PA$ vanishes in degrees $s+1,\ldots,q-1$. To see this, start with digits from 0 through $\lfloor2^{0.05\ell}\rfloor$. There are at least $2^{0.05\ell(s+1)}$ choices. The specified coefficients do not involve $UX_0$. They take at most $2^{0.052\ell(q-s-1)}$ joint values by the preceding bound. Subtract two choices agreeing there.

Write $PA=B+z^q Q$ with $\deg B\le s$. Since $W$ has valuation $\ell$, $B(W)$ has valuation at least $q\ell$. Its first nonzero coefficient has magnitude at least $X_0$, by the first nonzero coefficient of $P$ and the positive constant term of $A$. Every coefficient is at most $2^{0.06\ell}X_0$ in magnitude. Since $W<2^{-\ell/2}$, the first term dominates the remaining geometric tail and $0<|B(W)|\le2^{0.07\ell}X_0$. Thus the nonzero integer $3^{s\ell}B(W)$ is divisible by $2^{q\ell}$. Taking sizes,

$$
q\ell\le s\ell\log_2 3+0.07\ell+\log_2 X_0.
$$

As $\log_2 3<1.6$, $q\ge100$ and $n<q(\ell+1)$, this gives (6).

**Apply (6) in disjoint ranges of ranks.** If $S=0$, then $M\ge K_R-1>2^{\lceil\sqrt R\rceil}-1$, already sufficient. We may also suppose $L\le R^{1/4}$, since otherwise all claimed bounds on $M$ follow immediately. Let $b$ count nonsingleton blocks from index $S$ through $R-1$.

Use all intervals $[j,16j)$ with $j$ a power of 16, $R^{2/3}\le j$ and $16j\le R$. There are order $\ln R$ such intervals. Their respective trajectories have duration $n=t_{16j}-t_j\ge15j$ and

$$
\log_2(x_{t_j}+1)\le j\log_2 a+\log_2(K_R+1)<n/10
$$

for all sufficiently large $R$ since $\log_2(K_R+1)\le S+1$. All even departures in each trajectory lie inside its nonsingletons of lengths at most $d=\lceil L\rceil$. By (6) their number of covering blocks is at least $\log_{10}(n/(d+1))/20-1\gg\ln R$. Summing over the disjoint ranges gives

$$
b\gg(\ln R)^2. \tag{8}
$$

## 4. Charging a loss for each nonsingleton

A nonsingleton of duration $d_j$ with $p$ odds has $p\ge2$ and

$$
\delta_j=(d_j-1)\ln2-(p-1)\ln3>0,\qquad
\sum_{j=S}^{R-1}\delta_j\le\ln(3M). \tag{9}
$$

The two integer powers differ by at least one, so $\delta_j\ge 2^{1-d_j}$ by $-\ln t\ge1-t$ for $0<t\le1$. Thus $b\le 2^L\ln(3M)$. With (8) this proves $L\gg\ln\ln R$, the first elementary bound.

Under the hypothesis in (1), a nonsingleton has $\delta_j\gg_\kappa d_j^{-\kappa}\ge(q_jL)^{-\kappa}$ up to the same constant, by (5). Because $0<\delta_j<\ln a$,

$$
q_j^\kappa-q_{j+1}^\kappa
=q_j^\kappa(1-e^{-\kappa\delta_j})
\gg_\kappa q_j^\kappa\delta_j\gg_\kappa L^{-\kappa}.
$$

The left side sums to at most one, giving $b\ll_\kappa L^\kappa$. This retains the dependence on $q_j$ in (5) and saves the logarithmic loss that would come from using the total in (9) alone. Combining with (8) gives $M\ln(12M)\gg_\kappa(\ln R)^{2/\kappa}$. For $M>(\ln R)^2$ the conclusion (1) holds directly. Otherwise $\ln(12M)=O(\ln\ln R)$, proving (1).

**Good scales without an irrationality measure.** Put $\lambda=\log_2 3$. There are arbitrarily large integers $D$ such that

$$
|u-v\lambda|\ge1/(2D+2)\quad(1\le v\le D,\ u\in\mathbb Z). \tag{10}
$$

Indeed the distances of $v\lambda$ to the nearest integer have infinitely many strict record lows by irrationality and pigeonholing. For two successive record denominators $v_0<Q$, take $D=Q-1$. The nearest fractions with these denominators are distinct, since a larger denominator representing the same fraction would increase the error in the numerator. Their nonzero integer determinant has magnitude at most $(Q+v_0)\|v_0\lambda\|$, proving (10).

Choose $R=\lceil\exp(C\sqrt{D\ln D})\rceil$ with a sufficiently large fixed $C$. If $L\le D$, then (9) and (10) imply $b\ll D\ln D$, whereas (8) gives $b\gg C^2D\ln D$ with constants independent of $C$. For large $D$, $S=0$ or $L>R^{1/4}$ would already imply $L>D$. Thus $L>D$ in all cases, giving $J\gg D/\ln D$ and (2).

## 5. Inputs and consequences

The elementary claims and the implication (1) do not require any external numerical exponent. Here are two ways to specialize (1).

* [Bondareva, Luchin and Salikhov, Theorem 1 (2018)](https://doi.org/10.22405/2226-8383-2018-19-1-15-25), with constant coefficient zero, permits $\kappa=4.12$ with slack. See [Chudnovsky, §2.3](https://arxiv.org/pdf/2610.28079#page=9) for the normalization. Finitely many small pairs are absorbed in the implied constant.
* A stronger input is the December 2026 [curve-period theorem](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/382.md) and its [Lean declaration](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L60). The ratio $\xi=\ln 2/\ln 3$ belongs to the indicated field since both logarithms are integrals of $dt/t$ with algebraic endpoints. It is irrational by unique factorization. [Huang, §§4–5](https://arxiv.org/pdf/2612.29229#page=5) discusses precisely this prime-logarithm application. The stated exponent two gives $|\xi-v/u|\gg_\epsilon u^{-2-\epsilon}$, hence $\kappa=1+\epsilon$ for every fixed $\epsilon>0$. **Using this input, $J(S,R)\gg_\epsilon(\ln R)^{2-\epsilon}$ for each $\epsilon>0$**, by taking a sufficiently small parameter in (1). We inspected the declaration and the application. We have not rebuilt those Lean developments. This is a deduction from that external result, with no effective starting rank asserted.

**A stronger elementary conclusion at finite width.** Suppose $K_*<\infty$ and at least one minimizing path has bounded permanent block lengths, as in [Note 029](029-ceiling.md). For its permanent dates $s_j$ every interval from $s_j$ to $s_{16j}$ has length at least $15j$ and initial state at most $K_*a^j$. Apply (6) to these intervals for powers of 16 between $\sqrt R$ and $R/16$, with $d$ the fixed length bound. As in (8), the first $R$ permanent blocks contain at least $c(\ln R)^2$ nonsingletons for a path-dependent $c>0$ and all large $R$. Each has a positive minimum loss by finiteness. At $s_R$ the rank is exactly $R$ and the remaining correction exceeds one by Note 029, equation (5). Hence for some $c'>0$,

$$
a^R(K_*-K_R)\ge a^R/G_{s_R}\ge\exp(c'(\ln R)^2).
$$

This strengthens the lower bound of Note 029, §5 without using the Subspace Theorem. The upper exponential estimate in that note still requires bounded lengths on **every** minimizing path.

## 6. Reproduction and gap

Run **python -B collatz/checks/increments.py**. It recomputes the 25 thresholds in the table and tests all 325 pairs $(S,R)$ with $0\le S<R\le25$. These include 2,925 block checks and 5,250 positions counted with multiplicity. The checks use exact fractions, including a rational product bound before taking logarithms in (5). They also test (7), numerical margins in the cover lemma and the record-denominator calculation through 1,000. They do not test the asymptotic starting rank.

The missing step is to force a nonsummable amount of **unscaled** growth. For instance an artificial sequence with increments $(i+1)^2a^{-i}$ would satisfy all three lower bounds in §1 while having a finite limit. That sequence need not arise from any integer orbit. A further constraint has to use more of the arithmetic of the winning paths.
