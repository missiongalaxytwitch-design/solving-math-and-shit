# A sharp lower bound on the frequency of odd steps

1 January 2027 · Working proof · [Integer and rational checks](../checks/staircase.py) · [Critical cutoff](029-ceiling.md) · [Log](../LOG.md)

If the integer test of Note 029 ends at 2, every minimizing escape has at least 15 odd departures per 19 steps, up to a bounded loss on any interval. Over the first $n$ steps, positive integer arithmetic even forces a surplus of order at least $(\ln n)^2$ above that rate. We derive a general rule for every finite upper endpoint.

The bounds are **conditional on a finite ceiling and finite integer endpoint**. Sharpness refers to abstract parity sequences satisfying a real inequality. Realizing such a sequence from a positive integer is a different question.

## 1. Results

Use the shortcut rule $O:x\mapsto(3x+1)/2$, $E:x\mapsto x/2$. Put $a=3/2$, $\beta=\log_2 a$. For a minimizing escape as in [Note 029, §§3–4](029-ceiling.md#3-exactly-which-integers-occur) write $G_i=3^{P_i}/2^i$ with $P_i$ the number of odd departures before date $i$. Its remaining correction satisfies

$$
D_i=1+\sum_{k\ge i,\ E}G_i/G_k.
$$

Suppose the limsup of $\lfloor D_i\rfloor$ is at most the integer $H\ge2$. Equivalently $D_i<H+1$ eventually. The following table gives the optimal lower frequency $\theta_H$ forced by this inequality alone.

| $H$ | Odd steps per even step $\rho_H$ | Odd fraction $\theta_H$ | Additional integer surplus proved here |
|---:|---:|---:|:---|
| 2 | 15/4 | 15/19 | Yes |
| 3 | 3 | 3/4 | Open |
| 4 | 5/2 | 5/7 | Yes |
| 5 | 26/11 | 26/37 | Yes |
| 6 | 9/4 | 9/13 | Yes |
| 7 | 13/6 | 13/19 | Open |
| 8 | 23/11 | 23/34 | Yes |
| 9 | 2 | 2/3 | Yes |
| 10–13 | 2 | 2/3 | Open |
| 14 | 68/35 | 68/103 | Yes |

On every sufficiently late interval of $n$ steps,
$$
P_{i+n}-P_i\ge \theta_H n-O_H(1). \tag{1}
$$
In the rows marked Yes we also obtain, for all sufficiently large $n$ on the given positive integer path,
$$
P_n-\theta_H n\gg_H(\ln n)^2. \tag{2}
$$
The starting index in (2) may depend on the path. Section 4 gives the test for the additional conclusion.

## 2. The exact rational slope

At consecutive even dates $e_j,e_{j+1}$ write $r_j=e_{j+1}-e_j-1$ for the number of intervening odd steps. Write $S_k(j)=r_j+\cdots+r_{j+k-1}$ and $h=H-1$. The even dates impose
$$
d_j=D_{e_j}-2
=\sum_{k\ge1}2^k a^{-S_k(j)}<h \tag{3}
$$
eventually. This suffices since $D_{i+1}-1=a(D_i-1)$ on odd steps. We also consider arbitrary sequences of nonnegative integer gaps satisfying (3) without assuming they come from an integer orbit.

For $s>1/\beta$ define
$$
\Phi(s)=\sum_{k\ge1}2^k a^{-\lfloor ks\rfloor},\qquad
\Phi^-(s)=\sum_{k\ge1}2^k a^{1-\lceil ks\rceil}.
$$
The first function is strictly decreasing, as some floor increases strictly between any two distinct arguments. It is right-continuous with the indicated left limit by local geometric domination. It ranges from infinity at the left boundary to zero at infinity. Thus a unique $\rho=\rho_H$ satisfies
$$
\Phi(\rho)\le h\le\Phi^-(\rho),\qquad \theta_H=\frac{\rho}{1+\rho}. \tag{4}
$$

**Why rational?** For irrational $s$ both limits agree. Exchanging positive sums gives
$$
\Phi(s)=\frac12\sum_{j\ge1}(2/3)^j\sum_{k=1}^{\lfloor j/s\rfloor}2^k
=\tfrac12 F_{1/s,0}(2/3,2).
$$
Indeed the $j$ contributing at fixed $k$ begin at $\lfloor sk\rfloor+1$. By [Bugeaud and Laurent, Theorem 1.1, pp. 2–3](https://irma.math.unistra.fr/~bugeaud/travaux/BuMLAA.pdf#page=3) this Hecke–Mahler value is transcendental. The slope $1/s$ is irrational in $(0,1)$, the intercept is zero, both arguments are nonzero algebraic, and $(2/3)2^{1/s}<1$ with $2/3<1$. Thus it cannot equal the integer $h$ after division by two. This theorem is needed for termination in general. Individual rational answers need only (4).

For a reduced fraction $p/q>1/\beta$, summing in groups of $q$ terms gives
$$
\Delta=3^p-2^{p+q},\quad
U=\sum_{k=1}^q 2^{k+\lfloor pk/q\rfloor}3^{p-\lfloor pk/q\rfloor},\quad
\Phi(p/q)=U/\Delta,\quad
\Phi^-(p/q)=(U+2^{p+q-1})/\Delta. \tag{5}
$$
Only multiples of $q$ contribute to the difference. Consequently a Stern–Brocot search beginning with $1/1$ and $1/0$ terminates using integer comparisons. The neighbors ensure reduced candidates. An initial implementation using $1/1$ and $4/1$ could return unreduced mediants and underestimate the jump, causing the search to miss its answer.

## 3. Bounded loss on every interval

Put $u=2a^{-\rho}<1$ and choose a fixed integer $J$ with $au^{J+1}/(1-u)<a-1$. On an interval of $n$ gaps satisfying (3), take the **last** maximum of the partial sums of $r_j-\rho$, including the empty sum. If the maximum is at the end, the total sum is nonnegative. Otherwise the suffix beginning there has some length $L>0$ and all its nonempty partial sums are negative. Thus its cumulative odd counts satisfy $S_k\le c_k=\lceil k\rho\rceil-1$ for $1\le k\le L$.

Any strict deficit $S_k<c_k$ adds at least $(a-1)u^k$ to the partial sum of $\Phi^-(\rho)$ in (3). The omitted tail of $\Phi^-(\rho)$ is at most $au^{L+1}/(1-u)$. If $k\le L-J$ the added contribution already exceeds that tail, contradicting $d_j<h\le\Phi^-(\rho)$ at this suffix start. Therefore $S_k=c_k$ through $L-J$ whenever this length is positive. As gaps are nonnegative, the total deficit on the suffix is at most $1+\rho J$. The earlier portion has nonnegative surplus by construction, so

$$
S_n(j)\ge n\rho-O_H(1). \tag{6}
$$

In any interval with $b\ge1$ even dates there are $b-1$ complete gaps between them. Applying (6) and converting from the number of evens to the total length gives (1). With no even dates the assertion is immediate.

**Sharpness of (1) for abstract words.** Take $r_j=\lfloor(j+1)\rho\rfloor-\lfloor j\rho\rfloor$. Then $S_k(j)\ge\lfloor k\rho\rfloor$ and $d_j\le\Phi(\rho)$. If $\Phi(\rho)=h$, add one odd step to the gaps indexed by positive perfect squares. Each infinite tail then has strictly smaller $d_j$, and the limiting frequency is unchanged. Thus no larger constant than $\theta_H$ in (1) follows from (3) on its own.

## 4. When near equality forces a periodic pattern

Put $t=u^q=2^{p+q}/3^p$ for $\rho=p/q$ in lowest terms. The test for (2) is

$$
h<\Phi(\rho)+t/2. \tag{7}
$$

Equality is impossible. The reduced denominator of $\Phi$ is prime to three by (5), while $t/2$ has denominator $3^p$.

Assume (7). Choose a fixed $L\ge q$ so the first $L$ terms of $\Phi(\rho)$ plus $t/2$ exceed $h$. At any sufficiently late gap index, either a partial sum of $r_j-\rho$ is positive within $L$ gaps, or the first $q$ gaps agree exactly with the floor pattern of §3 starting at phase zero. In fact with no positive sum we have $S_k\le\lfloor k\rho\rfloor$ through $L$. A strict deficit at $k\le q$ would add at least $(a-1)u^k\ge t/2$, contradicting (3).

Read the gaps from left to right. When a positive sum is available advance to the first one, using at most $L$ gaps. Call this an exceptional group. Otherwise advance by exactly $q$ gaps, one copy of the fixed word

$$
W=\prod_{j=0}^{q-1}\left(E O^{\lfloor(j+1)\rho\rfloor-\lfloor j\rho\rfloor}\right).
$$

Each copy of $W$ has zero surplus of odd letters over $\rho$ times the even count. Each exceptional group has surplus $\sigma\ge1/q$ by integrality. Its step length is at most $(1+\rho)L+\sigma$, hence $O_H(\sigma)$. At a cutoff inside any group the unfinished portion has surplus bounded below by $-\rho L$. Thus the **total step length of completed exceptional groups** through date $n$ is $O_H(1+P_n-\theta_H n)$ up to an additive constant depending on the discarded initial prefix.

**Why the other case is different.** Suppose $h>\Phi(\rho)+t/2$. Start with cumulative counts $\lfloor j\rho\rfloor$ and lower them by one at selected positive multiples of $q$, keeping the initial count zero. Use successive differences for the new gaps, which stay nonnegative as $\rho>1$. At a lowered start all forward partial counts still dominate $\lfloor k\rho\rfloor$. At a start off the multiples of $q$, any interval ending at a multiple had an extra unit before the lowering, so the same is true. At an unchanged multiple of $q$ the sum in (3) is
$$
\Phi(\rho)+\tfrac12\sum_{\ell\ge1} t^\ell
\mathbf1_{\{\text{the multiple }\ell\text{ periods ahead was lowered}\}}.
$$
Require the lowered positions to be at least $M$ periods apart. Then the extra sum including its factor is at most $t/(2(1-t^M))$, small enough for large fixed $M$. Choosing any subset of the multiples of $Mq$ now gives arbitrary independent binary choices with bounded discrepancy and strict (3). This supplies many symbolic alternatives to a fixed pattern, without any assertion of positive integer realization.

## 5. An arithmetic estimate for interruptions of any expanding word

Here we extend the polynomial argument of [Note 030, §3](030-increments.md#3-how-many-blocks-contain-an-even-step) from single odd steps to a fixed expanding word. That argument was adapted from [Plasma L15467](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers.md).

**Lemma.** Fix a word $W$ of length $d$ with $p$ odd letters and $3^p>2^d$. Suppose the first $n$ steps from a positive integer $x$ are partitioned into whole copies of $W$ and $k$ individual letters. If $\log_2(x+1)\le n/10$, then $k\gg_W\ln n$ for all sufficiently large $n$.

Write $T_W(x)=(3^p x+B)/2^d$, $s=3^p-2^d>0$, $Y=sx+B$ and $V=2^d/3^p<1$. A full copy sends $Y$ to $Y/V$. A single letter with odd indicator $\delta$ sends it to
$$
(3^\delta Y+c_\delta)/2,\qquad c_\delta=\delta s+(2-3^\delta)B.
$$
Number the individual letters by $i=0,\ldots,k-1$. Let $j_i$ be the number of earlier whole copies and $b_i$ the number of earlier individual odd letters. With $M$ whole copies, $n=dM+k$, iteration gives
$$
Y_0+\sum_{i<k} c_{\delta_i}2^i3^{-b_i-\delta_i} V^{j_i}
=\frac{2^n Y_n}{3^{P_n}}. \tag{8}
$$
After any prefix of the sum the value is a shifted state divided by its gain, hence at least $sx$. This follows from the nonnegative original affine offsets and $B>0$. It protects the constant term below despite the signed coefficients.

Suppose the assertion fails along a sequence with $n\to\infty$ and $k=o(\ln n)$. Choose a fixed $0<\eta<\min(0.01,(-\log_2 V)/5)$. Let $\epsilon>0$ be a sufficiently small fixed reciprocal integer depending on $W,\eta$. As in Note 030, pigeonhole the fractional parts of $100r j_i/M$ jointly, $0\le r\le\epsilon^{-k}$. We obtain a multiple $m$ of 100 with $100\le m\le100\epsilon^{-k}=n^{o(1)}$ such that all $mj_i/M$ are within $\epsilon$ of integers. For $k=0$ take $m=100$.

Let $\ell=\lfloor M/m\rfloor=n^{1-o(1)}$. Using nearest integers $l_i$ in nondecreasing order,
$$
j_i=l_i\ell+r_i,\qquad 0\le l_i\le m,\qquad
|r_i|\le R=\lceil 2\epsilon\ell\rceil
$$
for all large $n$, since the rounding cost is at most $m=o(\ell)$. Put $U=2^{dR}3^{pR+k}$ and
$$
A(z)=UY_0+\sum_{i<k} U c_{\delta_i}2^i3^{-b_i-\delta_i} V^{r_i}z^{l_i}.
$$

All coefficients are integers. The sum of absolute sizes of the displayed summands' coefficients excluding $UY_0$, plus $U$, is at most $2^{\eta\ell/10}$ for sufficiently small $\epsilon$ and large $n$. Indeed its binary logarithm is $O_W(R+k+\log(k+2))$. The terms with $l_i=0$ form an initial segment. Thus $A(0)\ge U s x$ by (8) and its prefix bound. Also $A(V^\ell)$ has 2-adic valuation at least $n$.

Put $f=55m/100$. There is a nonzero integer polynomial $P$ of degree at most $f$ with coefficients at most $2^{\eta\ell}$ in absolute value, for which $PA$ has zero coefficients in degrees $f+1,\ldots,m-1$. Indeed varying the coefficients of $P$ from 0 to $\lfloor2^{\eta\ell}\rfloor$ gives at least $2^{\eta\ell(f+1)}$ choices. The specified output coefficients do not see $UY_0$ and take at most $2^{1.2\eta\ell(m-f-1)}$ joint values, allowing both signs. Subtract two choices with the same output.

Let $C$ be $PA$ truncated through degree $f$. Its first nonzero coefficient has magnitude at least $Usx$, while every coefficient is bounded by $2^{2\eta\ell}x$ for large $n$. As $V^\ell<2^{-5\eta\ell}$, the first term dominates the tail, giving $0<|C(V^\ell)|\le 2^{3\eta\ell}x$. Its valuation at two is at least $dm\ell$, because the discarded terms start at degree $m$ and $n\ge dm\ell$. Clearing the odd denominator gives
$$
dm\ell\le p f\ell\log_2 3+3\eta\ell+\log_2 x.
$$
But $p\le d$, $f=0.55m$, $\log_2 3<1.6$, $m\ge100$, and $n=dm\ell+o(n)$. The right side is at most $(0.88+0.0003+0.1+o(1))dm\ell$, a contradiction. This proves the lemma.

## 6. From the lemma to surplus on a positive orbit

Use the decomposition in §4 after a fixed initial prefix. Mark every step in each exceptional group as an individual letter. Through date $n$ write $k_n$ for the number of individual letters, including those seen so far in an unfinished exceptional group. A partial exceptional group has at most $L$ evens, so its length equals its current surplus plus at most $(1+\rho)L$. A partial copy of $W$ has bounded negative surplus. The charging bound for completed groups and $\sigma\ge1/q$ thus give, with a path-dependent constant $C_0$,
$$
k_n\le C_H(P_n-\rho(n-P_n))+C_0.
$$
In detail, completed exceptional groups cost at most $(1+q(1+\rho)L)$ times their total surplus. If the unfinished group has negative surplus, its absolute deficit and length are bounded. Otherwise charge its length to its own surplus plus the fixed boundary allowance.

Take disjoint ordinary time intervals $[j,16j)$ for powers of 16 with $\sqrt n\le j\le n/16$. In each, at most two partial copies of $W$ at the ends must be split into extra individual letters. A step multiplies $x+1$ by at most $a$, so $\log_2(x_j+1)\le\log_2(x_0+1)+j\beta<15j/10$ for all large $n$. The word $W$ expands because $\rho>1/\beta$. By §5 each interval needs $\gg_H\ln j$ individual letters, including the at most $2|W|$ boundary allowance. Summing gives $k_n\gg_H(\ln n)^2$, which proves (2).

For $H=2$ the repeated pattern is $EO^3(EO^4)^3$. It realizes the sharp abstract rate $15/19$. The integer surplus shows that a positive integer path satisfying the same bound must eventually accumulate more odd steps than this template by an unbounded amount.

## 7. Reproduction and limitations

Run **python -B collatz/checks/staircase.py**. It finds each slope for $2\le H\le40$ by rational comparisons and verifies its jump values against a separate periodic sum over all starting phases. It checks (8) and its prefix bound on 1,944 words assembled from the templates through $H=13$ and individual letters. The displayed decimals are for readability only.

The estimates do not force a ceiling to exist, prove the endpoint finite, or rule out any of the hypothetical paths in the table. In the flexible cases of §4, bounded discrepancy alone leaves freely variable binary choices. An arithmetic constraint on those choices is still missing.
