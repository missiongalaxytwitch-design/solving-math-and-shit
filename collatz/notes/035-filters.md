# How often must a linear prediction fail?

1 January 2027 · Working proof · [Checks](../checks/filters.js) · [Two-block paths](033-windows.md) · [Log](../LOG.md)

Write a zero or one for each choice between two allowed blocks in [Note 033](033-windows.md). If a positive integer path keeps making these choices forever, how well can a linear rule fit the resulting binary sequence?

For any fixed $0<\delta<1$, even a rule chosen **after** seeing the data, with up to $n^{1-\delta}$ lags and $n^{1-\delta}$ bits of coefficient size, must fail on at least a constant times $(\log n)^2$ occasions among the first $n$ tests. Those failures cannot all be grouped into fewer than this order of intervals of length $n^{1-\delta}$. The rule may have positive or negative integer coefficients. We also give a separate near-full rank result for rectangular matrices of consecutive digits.

The requirements apply to every candidate in the eight families, including $H=3,10$. We have no contradiction from the requirements alone. A complicated binary sequence can easily have many prediction errors.

## 1. General integer statement

Logs are binary. Fix coprime integers $A>Q\ge2$ with
$$
\alpha=\log A,\qquad \beta=\log Q,\qquad
\gamma=\alpha-\beta,\qquad 0<\gamma\le0.6\beta,\qquad \lambda=A/Q.
$$
Consider integer data
$$
QY_{i+1}=AY_i+e_i,\qquad
|e_i|\le 2^L,\qquad |Y_i-\xi\lambda^i|\le2^L,\qquad
2^{-L}\le \xi\le2^L \tag{1}
$$
through all required indices. We allow $L\ge1$, the data and $\xi$ to depend on the length. For the first result use $2n$ digits and $2n+1$ states, starting at zero. Write $S$ for forward shift. The filter $P(X)=\sum_j p_j X^j$ produces the output $\sum_j p_j e_{i+j}$ at position $i$. A nonzero output is a failed equation. Put $\|P\|_1=\sum|p_j|$.

**Separated failures.** For any nonzero integer polynomial $P$ and positive integer $b$ let
$$
K=L+b+\deg P+\log(1+\|P\|_1).
$$
As $n/K\to\infty$, covering all nonzero outputs on $[0,n)$ by intervals of at most $b$ consecutive positions requires
$$
\gg_{A,Q} \big(\log(n/K)\big)^2 \tag{2}
$$
intervals. The implied constant is independent of the polynomial and the data.

**Rank.** For any fixed $\tau>0$ and $m\ge(\beta/\gamma+\tau)k$, consider the $m$ by $k+1$ matrix
$$
H=(e_{i+j})_{0\le i<m,\ 0\le j\le k}.
$$
Use (1) through digit $m+k-1$. If $L=o(k)$, then
$$
\operatorname{rank}_{\mathbb Q}H\ \ge\ k+1-O_{A,Q,\tau}(L+\log k). \tag{3}
$$

## 2. Removing a root at the growth rate

Factor $P=(QX-A)^h F$ with $F(\lambda)\ne0$. Gauss's lemma gives integer $F$, and the reverse triangle inequality gives
$$
\|F\|_1\le\|P\|_1/(A-Q)^h.
$$
Put $W=F(S)e$. Then $|W_i|\le U=2^L\|P\|_1$. On a run of $r$ consecutive zero outputs of $P(S)e$ starting at $u$, the equation $(QS-A)^h W=0$ holds. For $h>0$ it implies
$$
A^{i-h+1}\mid W_{u+i}\qquad (h\le i\le r+h-1).
$$
Indeed, solving for $Q^h W_{u+i}$ gives terms containing $A^j W_{u+i-j}$ for $1\le j\le h$. Induct on $i$ and use coprimality.

If $r\ge h+\lceil\log_A(U+1)\rceil$, the final $h$ entries vanish by size. Back substitution then gives $W=0$ on the run. For $h=0$ this already holds. Thus if $t$ intervals of length at most $b$ cover the nonzero outputs on any segment, we can cover the nonzero $W$ there with at most $2t+1$ intervals of length $O_{A,Q}(K)$, by including each short complementary interval as well.

## 3. One scale of the argument

Consider a segment $[j,16j)$ with $16j\le n$ and $j/K\to\infty$. Set $N=15j$, $z=Q/A$, $X_i=(F(S)Y)_{j+i}$ and $a_i=W_{j+i}$. Then
$$
QX_{i+1}=AX_i+a_i,\qquad
\log|X_0|=\gamma j+O_{A,Q}(K),\qquad |a_i|\le2^K.
$$
For the size of $X_0$, use $X_0=\xi\lambda^j F(\lambda)+O(2^L\|F\|_1)$ and
$$
Q^{-\deg F}\le |F(\lambda)|\le\|F\|_1\lambda^{\deg F}.
$$
The lower bound uses the nonzero integer $Q^{\deg F}F(\lambda)$.

Suppose, along a sequence of such segments, that $s=o(\log(j/K))$ intervals of length $O_{A,Q}(K)$ cover the nonzero $a_i$. We adapt the grid and polynomial construction in [Note 032, §5](032-staircase.md#5-an-arithmetic-estimate-for-interruptions-of-any-expanding-word). Here the large starting magnitude replaces the positivity of the earlier argument.

Choose fixed $0<\eta<\min(0.01,\gamma/5)$ and a fixed reciprocal integer $0<\theta<\eta/(100\alpha)$. Pick one index $b_l$ in each covering interval, restricted to $[0,N)$. Pigeonhole the vectors of fractional parts of $100u b_l/N$ for integers $0\le u\le\theta^{-s}$ into boxes of side $\theta$. Subtract two indices and multiply the positive difference by 100. The resulting $m$ satisfies
$$
100\le m\le100\theta^{-s}=(j/K)^{o(1)},\qquad
\|m b_l/N\|_{\mathbb R/\mathbb Z}\le\theta.
$$
For empty support take $m=100$.

Set $\ell=\lfloor N/m\rfloor$, $D=\lceil2\theta\ell\rceil$. Here $K+m+\log N=o(\ell)$ since $m=(j/K)^{o(1)}$. Every nonzero term has
$$
i=h_i\ell+r_i,\quad 0\le h_i\le m,\quad |r_i|\le D
$$
for large $j/K$. Round $m b_l/N$ to the nearest integer for $h_i$. The total error is bounded by $\theta(\ell+1)+m+O_{A,Q}(K)$.

Use $V=(AQ)^D$ and form the integer polynomial
$$
B(X)=VA X_0+\sum_{a_i\ne0} V a_i z^{r_i}X^{h_i}.
$$
The sum of absolute sizes of all displayed coefficients other than the first term, plus $V$, is at most $2^{\eta\ell/10}$. Indeed $V z^{r_i}=A^{D-r_i}Q^{D+r_i}\le A^{2D}$, so the logarithm is at most $2\alpha D+K+\log(N+1)$. Since $|X_0|=2^{\gamma j+O(K)}$, $\ell\le15j/100$ and $\eta<\gamma/5$, even the total perturbation of the constant term is $o(|X_0|)$. In particular $|B(0)|\ge|X_0|$. Direct iteration gives
$$
B(z^\ell)=VA z^N X_N. \tag{4}
$$

Put $f=55m/100$. Choose polynomials of degree at most $f$ with coefficients in $0,\ldots,\lfloor2^{\eta\ell}\rfloor$. After multiplying by $B$, the output coefficients in degrees $f+1,\ldots,m-1$ do not involve the large term $VA X_0$. Each has at most $2^{1.2\eta\ell}$ possible values for large $\ell$, by the absolute sum bound. Since $f+1>1.2(m-f-1)$, two choices agree on these outputs. Their nonzero difference $P_0$ gives
$$
P_0 B=C+X^m D_0,\qquad \deg C\le f
$$
with integer polynomials.

The first nonzero coefficient of $C$ has magnitude at least $|X_0|$ by the constant term of $B$. Each coefficient is bounded by $2^{2\eta\ell}|X_0|$ for large $\ell$. Since $z^\ell<2^{-5\eta\ell}$, a geometric sum bounds the higher terms by less than half the first nonzero term in magnitude. Thus
$$
0<|C(z^\ell)|\le2^{3\eta\ell}|X_0|.
$$
The nonzero integer $A^{f\ell}C(z^\ell)$ is divisible by $Q^{m\ell}$. To see this, work first with denominators that are powers of $A$. Both (4) and the discarded term $z^{m\ell} D_0(z^\ell)$ have numerator divisible by $Q^{m\ell}$ since $N\ge m\ell$. Coprimality preserves the divisibility on clearing denominators. It follows that
$$
\beta m\ell\le \alpha f\ell +3\eta\ell+\gamma j+O_{A,Q}(K).
$$
But $m\ell=15j+o(j)$, $\alpha\le1.6\beta$, $\beta\ge1$ and $m\ge100$. Dividing by $\beta m\ell$ bounds the right-hand ratio by $0.88+0.0003+0.04+o(1)<1$. This contradiction proves that the number of covering intervals on the segment is $\gg_{A,Q}\log(j/K)$, using §2 to pass back from $W$ to the original filter.

Take $j$ running through powers of 16 with $\sqrt{nK}\le j\le n/16$. There are $\gg\log(n/K)$ disjoint segments and $\log(j/K)\ge\tfrac12\log(n/K)$ on each. An interval of length $b\le K$ meets at most two of these segments. This proves (2).

## 4. Rank via small integer relations

Fix a small positive constant $c$ with
$$
c<\min\{\gamma\tau,\ \beta^2/\gamma-\gamma,\ \alpha(\beta/\gamma-1)\}/4.
$$
All entries in the minimum are positive. Suppose that a nonzero integer $P$ of degree at most $k$ and $\log\|P\|_1\le ck$ annihilates all $m$ rows. Section 2 gives $F(S)e=0$ there since $m\ge h+\lceil\log_A(2^L\|P\|_1+1)\rceil$ for large $k$.

Write $V_i=(F(S)Y)_i$. Then $QV_{i+1}=AV_i$ through equation $m-1$, so $Q^m\mid V_0$. But $|V_0|\le2^{L+ck+1}\lambda^k<Q^m$. Hence all $V_i$ through $m$ vanish, whereas
$$
|V_m|\ge 2^{-L}\lambda^m Q^{-k}-2^{L+ck}>0
$$
by $m\gamma-k\beta\ge\tau\gamma k$. This is a contradiction.

Let the rank be $r$ and choose $r$ independent rows. Test vectors with each coordinate in $0,\ldots,\lfloor 2^{ck/2}\rfloor$. No two may agree on the selected rows because their difference would give a forbidden relation with norm at most $(k+1)2^{ck/2}\le2^{ck}$. Each row has at most $2^{ck/2+L+\log(k+1)+2}$ possible values. Counting gives
$$
(k+1-r)ck/2\le r(L+\log(k+1)+2),
$$
proving (3).

## 5. Applications to the shortcut map

**The eight pairs.** In [Note 033, §3](033-windows.md#3-integer-coordinates) use $R=A-Q$ and $Y_i=Rm_i+J$. On a positive tail,
$$
QY_{i+1}=AY_i+R\epsilon_i,\qquad Y_0\ge1.
$$
Thus $e_i=R\epsilon_i$. For any length $N$, choosing
$$
\xi=Y_0+A^{-1}\sum_{i<N}e_i\lambda^{-i}
$$
gives $0\le\xi\lambda^i-Y_i\le1$ through $i=N$. We can take $L$ constant for a fixed infinite path. The common factor $R$ has no effect on zero tests or rank. Since $A=3^p$ and $Q=2^{p+q}$, we have $\alpha/\beta\le\log_2 3<1.6$. This proves the opening assertion.

For example, taking $P=1$ shows that there must be many ones. Taking $P=X^d-1$ shows that agreement with a shift by $d$ fails often, uniformly for $1\le d\le n^{1-\delta}$. More generally, (3) gives a lower bound on the shortest rational linear recurrence fitting a prefix of length $N$. If its order is $r\le k$, every column from $r$ onwards is in the span of the preceding ones, so the matrix has rank at most $r$. Taking $m+k=N$, $k=\lfloor N/(1+\beta/\gamma+\tau)\rfloor$ and then letting $\tau$ tend to zero gives a lower bound $(\gamma/\alpha-o(1))N$ on that order.

**Allowing variable blocks.** For an arbitrary positive shortcut trajectory $x_j$ fix $1\le p\le d$ with $A=3^p>Q=2^d$. Let $P_j$ count the odd departures before step $j$, and write
$$
E_i=P_{di}-pi,\qquad M=\max_{0\le i\le N}E_i,\qquad
\Delta=M-\min_{0\le i\le N}E_i.
$$
Let $B_i$ be the affine offset for the actual $d$-letter word at block $i$, so $Qx_{d(i+1)}=3^{p+E_{i+1}-E_i}x_{di}+B_i$. Define
$$
Y_i=3^{M-E_i}x_{di},\qquad e_i=3^{M-E_{i+1}}B_i.
$$
Then (1) holds with $L=O_d(1+\log(x_0+1)+\Delta)$. Indeed the integer recurrence follows by substitution. The offsets are nonnegative and bounded in terms of $d$, so the same finite sum for $\xi$ gives $0\le\xi\lambda^i-Y_i\le\max e_j/(A-Q)$ and $\xi\ge Y_0\ge1$.

For a fixed start and $\Delta=o(N)$, (3) therefore holds for the **scaled offsets** with $m+k=N$ at the aspect ratio just used. For $\Delta=O(N^{1-\delta})$, (2) gives the squared logarithm for filters and covering lengths of the size in the introduction, taking $N=2n$. These are statements about the scaled offsets. When the blocks vary they need not be statements about the original parity bits.

## 6. Context and checks

The grid step follows [Note 032](032-staircase.md), which used an argument from [Plasma L15467](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers.md). Related questions occur in [L13809](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index.md) on periodic stretches and [L14434](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14434_powers_in_filtered_binary_digits/_index.md) on filtered digits on a specific finite interval of starts. The latter asks about decomposing outputs into word powers. Our question counts where a filter fails to vanish. The scaling in §5 is related to the varying lengths and weights in [rStation paper 410, §3](https://rstation.ai/problems/collatz/papers/410).

Run **node collatz/checks/filters.js**. It checks the scaling and endpoint identity on actual shortcut paths, tests the zero-run implication on finite signed sequences and checks the polynomial truncation and divisibility on a small example. The asymptotic estimates depend on the proof above.
