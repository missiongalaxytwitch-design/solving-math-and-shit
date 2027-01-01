# Counting only the minima that a word visits

1 January 2027 · Stability of the cycle bound · [Exact checks](../checks/marked-budget.js) · [Log](../LOG.md)

[Note 140](140-weighted-windows.md) counted paths close to the coefficient $97/162$. It allowed a window of $M$ shortcut steps to spend the budget of $M$ local minima. A single climb could occupy the whole window. We now charge for the marked pairs that actually begin inside it. A cyclic maximal inequality gives a budget valid at **every** stopping position of many windows.

## 1. Result

Use $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. In one least period of an integer cycle let $k$ count odd steps and $m$ local minima. After minimum $x_i$ there are $d_i$ odd steps followed by $b_i$ even steps. As in Note 140 take an integer $F\ge2^{16}$ with
$$
 x_i>F,\qquad b_i\ge2\ \Longrightarrow\ x_i>2F+1.
$$
Write $\theta=\log_2 3$, $M=\lceil\log_2 F\rceil$ and
$$
 A=97/162,\quad W_i=(1-(2/3)^{d_i})F/x_i,\qquad
               \varepsilon=A-\frac1m\sum_iW_i .
$$
The deficit using the exact logarithm in place of the mean of $W_i$ is larger, so a small upper bound on that deficit works too.

**Explicit estimate.**
$$
 \varepsilon\le1/40000\quad\Longrightarrow\quad
                      m\le 2^{53}(M+1)2^{M/5000}.                    \tag{1}
$$
This improves the exponent $7/128$ in Note 140 at the expense of the prefactor. It does not improve the numerical bound at the particular floor $2^{71}$.

**Asymptotic estimate.** For each fixed $0<e\le1/40000$ and sufficiently large $F$ depending on $e$,
$$
            \boxed{\quad \varepsilon\le e\quad\Longrightarrow
                          \quad m\le F^{4e}.\quad}                   \tag{2}
$$
For example at $e=1/40000$ the exponent is $1/10000$. At sufficiently large $k$ the same deficit hypothesis forces many rises of length at least $k^{0.998}$ using the older logarithm estimate, or $k^{0.9997}$ using a recent preprint. Section 5 specifies the inputs.

## 2. Stopping after an arbitrary number of marks

Use the cyclic partition from [Note 140 §2](140-weighted-windows.md) on $L$ consecutive minima, with $L$ a multiple of $m$. A mark is the beginning of a distinguished pair with $(d,b)=(4,1)$ at $x\le\sqrt2 F$. Give that pair the cost
$$
                C(t)=2A(1-2^{-t}),\qquad t=\log_2(x/F).
$$
The pair contributes at most $2A\,2^{-t}$ to the sum of the $W_i$. Charge every minimum outside these pairs $1/32$ as in Note 140. The total cost is at most $\varepsilon L$. There are at least $(1-32e)L/2$ marks.

Group the list into blocks from each mark up to but excluding the next, including its own pair. Write $c_i$ for the cost of the block beginning at mark $i$, using cyclic indices. Put $q=2.01e$. Call a mark good if every forward list of $n\ge1$ complete blocks starting there costs at most $qn$.

At most $eL/q$ marks are bad. Indeed the mean block cost is strictly below $q$. Hence
$$
          G_i=\max_{n\ge0}\sum_{j=0}^{n-1}(c_{i+j}-q)
                         =\max(0,c_i-q+G_{i+1})
$$
is finite and positive exactly at the bad marks. Over $G_i>0$ sum $c_i-q=G_i-G_{i+1}$. The right side is nonnegative since it sums to zero over all indices and each omitted difference is nonpositive. This proves the count. By least period at most $L/m$ occurrences belong to any one starting integer. Thus there are at least $((1-32e)/2-1/2.01)m>m/500$ distinct good starts.

Take the first $M$ shortcut steps from a good start. If $P$ marks begin within them, their blocks including the last full block cost at most $qP$, even if the last block is cut partway through.

## 3. The cost of a code

Use bins of width $\omega$ on $0<t_0\le1/2$, with lower endpoint $s$. As in [Note 140 §3](140-weighted-windows.md), each mark in the window has preceding odd and even counts $K,E$ with
$$
 0\le K<M/\theta,\quad u_K=s+(\theta-1)K-E\in[-\tau,1/2],
 \qquad \tau=\omega+M/(3F\ln2).
$$
The strict first bound uses $K+E\le M-1$ and $\theta K\le K+E+1/2$. For $\tau<1/2$ there is at most one candidate $E$ per $K$. The actual $t$ is at least $\max(0,u_K)$.

Record the subset of candidates used, the total odd count, and the bit positions of run starts beyond the fourth run of each piece between successive marks, including the ending piece. This recovers the word. The suffix from run five alternates by runs starting with odd, and subtraction of its counts gives the lengths still needed after the initial pattern $11110$. A truncated initial pattern is determined by its length. The word fixes a single residue modulo $2^M$, hence at most one integer in $(F,\sqrt2 F]$.

Each extra position costs $1/64$, since only two can be supplied by each minimum outside a marked pair. Write $R$ for their number. Thus
$$
          R/64+\sum_{\text{used } K} C(\max(0,u_K))\le qP .
$$
Take $B=3/2$. Exponentiating the nonnegative slack with multiplier $B/q$ gives weight at least one per valid code. Summing even invalid choices independently, the binary logarithm of the number per bin is bounded by
$$
 \log_2(M+1)+M\log_2(1+\exp(-B/(64q)))+
   \sum_{\rm candidates} f(\max(0,u_K)),                            \tag{3}
$$
where $f(t)=\log_2(1+\exp(B-BC(t)/q))$. In particular the factor for the budget is paid only at selected marks.


## 4. Summing the candidate weights

Concavity and the endpoints give $C(t)\ge0.70t$ on $[0,1/2]$ and $C(t)\ge0.82t$ on $[0,1/32]$. Write
$$
 I=\int_0^\infty\ln(1+\exp(B-v))\,dv.
$$
Splitting at $B$ gives $I\le B^2/2+2=25/8$. More precisely, for $g(u)=\ln(1+\exp(-u))$,
$$
 I=B^2/2+2\int_0^\infty g(u)\,du-\int_B^\infty g(u)\,du
 \le 9/8+2(1-1/4+1/9)-(\exp(-B)-\exp(-2B)/4)<2.65.
$$
Use the alternating series through three and two terms respectively, and $\exp(3/2)<9/2$.

**Finite estimate.** Take $e=1/40000$. Suppose $F\ge2^{26}$ and use $2^{20}$ bins of width $2^{-21}$. Then $\tau\le2^{-20}$. With $Q=79335$ one has
$$
       |\theta-125743/Q|<1/(2Q^2),\qquad \gcd(125743,Q)=1.
$$
In each block of $Q$ consecutive indices $K$, the phases are within $1/(2Q)$ of a translated uniform grid. This uses a fresh translation at the beginning of each block. For $0\le z\le1/2$ there are at most $Q(\tau+z)+2$ candidates with $u_K\in[-\tau,z]$, including in a partial block. Integrate the counts in the level sets of the decreasing function $f$. Each block contributes at most
$$
 Q\int_0^{1/2} f(t)\,dt+(Q\tau+2)f(0)
 \ \le\ \frac{Qq(25/8)}{1.5\cdot0.70\cdot0.69}+3(Q/2^{20}+2)<24.
$$
There are at most $1+M/(\theta Q)$ blocks. The extra-run term per bit is below $10^{-6}$ since $B/(64q)>460$. Now $24/(1.58Q)+10^{-6}<1/5000$ and $500\cdot2^{20}\cdot2^{24}<2^{53}$. This proves (1) using the number of good starts. For smaller $F$ count those starts directly in $(F,\sqrt2 F]$.

**Asymptotic estimate.** Fix $e$ and use width $1/M$. As $\tau\to0$, uniform distribution of the irrational rotation, uniformly in the initial translation as in [Note 140 §5](140-weighted-windows.md), bounds the candidate sum divided by $M$ by
$$
 \frac1\theta\int_0^{1/2} f(t)\,dt+o(1)
 \ \le\ \frac{q I}{0.82 B\ln3}
          +\frac{\exp(B-0.82 B/(32q))}{\ln3}+o(1).
$$
For the second term use $C(t)\ge0.82/32$ after $1/32$. The first term is below $3.99e$ since $2.65\cdot2.01/(0.82\cdot1.5\cdot1.09)<3.99$. The exponential tail and the extra-run term per bit are each below $0.001e$ throughout the range. For either exponential, $\exp(-c/e)/e$ increases with $e$ here, so it suffices to check $1/40000$. The bins and remaining polynomial factors cost $o(M)$ bits. Since $M=\log_2 F+O(1)$ this proves (2).

## 5. Where almost all the odd steps must occur

Suppose $\varepsilon\le1/40000$. From (1) and (2), $m\ll F^{1/10000}$ including bounded floors. Let $h$ count all shortcut steps. As in [Note 142 §6](142-marked-runs.md), use
$$
 k\le h\le2k,\qquad
 k^{-\mu}\ll h\ln2-k\ln3 < m/\min_i x_i,\qquad
 F\ll m k^\mu .
$$
It follows that $m\ll k^{\mu/9999}$. Here are two choices of input and exponents.

| Input for the linear form | $\mu$ | $a$ | $b$ | $a+b$ |
|---|---:|---:|---:|---:|
| [Simons and de Weger, Corollary 13](https://math.deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf#page=11) | 13.3 | 0.0014 | 0.998 | 0.9994 |
| [Chudnovsky preprint, Theorem 11.1](https://arxiv.org/html/2610.28079v1#S11.Thmtheorem1) | 2.01 | 0.00021 | 0.9997 | 0.99991 |

The preprint states that the irrationality exponent of $\ln2/\ln3$ is at most 3. Apply a rational approximation exponent of 3.01 to $k/h$, then multiply by $h\ln3$. Reduction of the fraction only improves the lower bound, with bounded reduced denominators absorbed in the constant. The paper lists a Lean theorem for this input. We have read the statement and have not rebuilt the formal proof. The first row does not require this input.

In each row $m\le k^a$ for sufficiently large $k$ and $a+b<1$. By [Note 142 (7)](142-marked-runs.md) there must be $\gg\ln k\ln\ln k$ distinct rises of length at least $k^b$. The total number of odd steps **outside** such rises is at most $mk^b\le k^{a+b}$. The same counting bound on omitted steps applies to even steps outside descents of length at least $k^b$. The lower bound on the number of distinct runs here concerns rises.

## 6. Checks and limits

Run **node collatz/checks/marked-budget.js**. Integer arithmetic checks the phase approximation with outward logarithm bounds, both linear cost estimates and the main rational constants. The second test ranges over 86,026 indexed circular lists of costs from $\{0,1,3,6\}$ of lengths one through nine with mean below two. It checks the recursion and bad-start inequality at threshold two, covering 743,716 starts and 5,854,610 prefix tests at good starts.

These finite checks illustrate the argument. The proof of the stopping estimate is in §2. The concentration conclusion still allows many climbs to fit inside one high excursion. Nothing here excludes cycles farther from the local coefficient, or divergence.
