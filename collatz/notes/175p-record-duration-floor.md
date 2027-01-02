# Note 175p — A 9/4 duration bound for optimal-history records

2027-01-02. This note concerns the **classical positive-integer** map, in its exact odd-to-odd clock $U(x)=(3x+1)/2^{v_2(3x+1)}$. It improves a finite-history theorem, not the convergence theorem. In particular, histories optimizing an intercept are not arbitrary trajectories.

Primary comparison: Yakun Wang, *Optimal Inverse Histories and Component Energies for the Collatz Map*, [v1, 2026-12-27](https://hexagonmath.org/2612.09500v1), [PDF](https://hexagonmath.org/pdf/2612.09500v1), especially §§2.2–2.4 and 8 (version 1 consulted for this note). The earlier project discussion is Note 174y (component-energy frontier). We sharpen the duration bound used in the price-row algorithm without needing the proposed infinite history limit to be a proof of convergence.

## 1. Definitions and the two-step floor

For a legal positive odd history of $n$ gaps $a_1,\ldots,a_n\ge1$, write $y_i=U^i(x)$, $S_0=C_0=0$, $S_i=S_{i-1}+a_i$, and

$$C_i=3C_{i-1}+2^{S_{i-1}},\qquad 2^{S_i}y_i=3^i x+C_i.$$

Its intercept is $h_i=C_i/2^{S_i}$. At an odd endpoint $y$, let $H_m(y)$ denote the greatest intercept among all legal histories ending at $y$ with at most $m$ gaps, including the empty history. A record of depth $n$ is a history attaining $h_n=H_n(y_n)>H_{n-1}(y_n)$. These are Wang's strict record histories.

Every prefix of a record is a record: a larger intercept at the prefix endpoint can be substituted and the same suffix appended, increasing the final intercept since the suffix gain is positive. A shorter history tying the prefix intercept likewise contradicts the strict final record. This argument includes the empty prefix convention.

The recurrence is

$$H_m(y)=\max\left(\{0\}\cup\left\{\frac{3H_{m-1}((2^a y-1)/3)+1}{2^a}:1\le a\le m+2,\ 2^a y\equiv1\pmod3\right\}\right),\quad H_0=0.\tag{1}$$

For completeness: all intercepts for length at most $m$ are at most $(3/2)^m-1$, by iterating $(3h+1)/2^a$. For a unit endpoint the least legal predecessor exponent is 1 or 2, giving an intercept at least $1/4$; for $a>m+2$ the upper estimate $(3(3/2)^{m-1}-2)/2^a$ is less than $1/4$. Nonunits have no predecessor. Every legal predecessor of a positive odd endpoint is positive odd. Induction in (1) proves attainment and periodicity modulo $3^m$: shifting $y$ by a multiple of $3^m$ shifts each predecessor by a multiple of $3^{m-1}$. Exact application of (1) produces the residue-indexed arrays

$$H_1=(0,1/4,1/2),\quad H_2=(0,7/16,7/8,0,5/8,1/2,0,1/4,5/4).\tag{2}$$

For **each prefix** of a record, therefore, $C_i\ge 2^{S_i}H_{\min(i,2)}(y_i)$. The usual uniform $1/4$ lower bound discards the residue information in (2). The following certificate retains it at only twelve states.

## 2. An all-depth duration certificate

**Theorem.** Every strict record history of depth $n\ge1$ has

$$S_n\le D_n:=\left\lfloor\frac{9n-1}{4}\right\rfloor.\tag{3}$$

Use $D_0=0$. Wang's bound $S_n<3n$ (and the estimate $2^{S_n}\le4\cdot7^{n-1}$) is weaker asymptotically. The proof of (3) is a finite exact inductive certificate, not extrapolation from depths checked.

Define a finite envelope $V_{i-1}$ just before gap $i$, whose entries indexed by $(s,r)=(S_{i-1}\bmod6,y_{i-1}\bmod3)$ upper-bound $C_i$. Start with $V_0(0,r)=1$ for all three $r$, since $C_1=1$. Missing states mean no supplied bound/path. For any entry $c=V_{i-1}(s,r)>0$ and any $e\in\{0,1,2,3,4,5\}$ (the gap residue modulo 6), compute

$$R=(3r+1)2^{-e}\pmod9,\qquad t=s+e\pmod6,\qquad \mu=H_{\min(i,2)}(R).$$

Use the residue arrays in (2), reducing the argument modulo 3 at stage 1. The inverse of 2 modulo 9 has period 6, so this $R$ is exactly the residue of $y_i$ modulo 9. Every resulting $R$ is a unit; hence $\mu>0$. Set

$$b=\max\{j\in\mathbb Z:j\equiv t\pmod6,\ 2^j\mu\le c\}.\tag{4}$$

This is a maximum of a nonempty, upper-bounded progression; allow negative virtual $j$ even though real durations are positive. As the prefix is a record, $S_i\le b$. Thus $C_{i+1}=3C_i+2^{S_i}\le3c+2^b$. At target $(t,R\bmod3)$ take the maximum of $3c+2^b$ over incoming entries to form $V_i$. A cap for $S_i$ is the maximum of all the $b$ considered. This construction relaxes feasibility and retains **upper** bounds, so omitting integrality or admitting a state with no genuine history cannot invalidate it. All arithmetic, including (4), is rational and integer.

Call the time-homogeneous operator (stage $i\ge2$) $F$. It is monotone in each entry. For any integer $h$, let $T_h$ shift the duration residue $s$ by $h$ modulo 6 and multiply all entries by $2^h$. The cap in (4) increases by exactly $h$ under this transformation, since the congruence class shifts by $h$ and the right-hand side scales by $2^h$ with the same $R$ and $\mu$. So

$$F(T_h V)=T_h F(V).\tag{5}$$

The first five stages of the recurrence give caps $2,4,6,8,11$ and the following $V_5$. Set $A=(11/10)V_5$. The table gives the complete rational certificate for $F^4(A)\le T_9 A$ (last two columns multiplied by 10 to eliminate the denominator):

| $s$ | $r$ | $V_5(s,r)$ | $10F^4(A)(s,r)$ | $10T_9 A(s,r)$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 2407 | 13062109 | 13916672 |
| 0 | 2 | 2023 | 15028189 | 16079360 |
| 1 | 1 | 2087 | 17649629 | 18962944 |
| 1 | 2 | 2471 | 14208989 | 15178240 |
| 2 | 1 | 2599 | 19451869 | 20945408 |
| 2 | 2 | 2215 | 12570589 | 13376000 |
| 3 | 1 | 2471 | 12734429 | 13556224 |
| 3 | 2 | 2855 | 10768349 | 11393536 |
| 4 | 1 | 3367 | 11096029 | 11753984 |
| 4 | 2 | 2695 | 13062109 | 13916672 |
| 5 | 1 | 3719 | 13717469 | 14637568 |
| 5 | 2 | 2375 | 11751389 | 12474880 |

The four duration caps when starting at $A$, before updating to each successive image under $F$, are $13,15,17,20$. The maximum component ratio $F^4(A)/T_9 A$ is $10768349/11393536<1$. These numbers can be independently obtained by (2), (4) using the six inverse powers of 2 modulo 9 (1,5,7,8,4,2).

By monotonicity and (5), $V_{5+4q}\le T_{9q}A$ for every integer $q\ge0$. Then for stages $5+4q+j$, $j=1,2,3,4$, their duration caps are bounded by $9q+(13,15,17,20)_j$. Together with the first five stages these are exactly (3). This is an ordinary induction on blocks of four and establishes the bound for unbounded $n$. No numerical rounding or eventual-cycle assumption is needed.

## 3. Smaller exact price rows and candidate verification

Take a shortest history achieving $H_n(y)$. If its length $j>0$, it is a strict record at depth $j$; otherwise its intercept is zero. Since $D_j\le D_n$, every $H_n(y)$ has denominator dividing $2^{D_n}$, and the exact price

$$p_n(y)=2^{D_n}(y-H_n(y))$$

is a positive integer. A carried price scales by $2^{D_n-D_{n-1}}$. A record with start $x$, duration $s$, length $n$ has price $3^n x2^{D_n-s}$; thus on a strictly active row the duration is recoverable from the valuation of $p_n/3^n$, and the odd part of that quotient is the starting value.

Deleting the first gap from a strict record leaves an intercept $h_n-3^{n-1}/2^s$, so with $R=y-H_{n-1}(y)$ one has

$$0<\frac{2^s R}{3^n}-x\le\frac13.$$

Consequently for each of the only relevant $n\le s\le D_n$, there is at most one candidate

$$x_s=\left\lfloor\frac{2^s p_{n-1}(y)}{3^n 2^{D_{n-1}}}\right\rfloor.\tag{6}$$

Accept only positive odd candidates whose exact legal history reaches $y$ with $n$ odd gaps and duration $s$. The minimum of the accepted prices and the carried price is $p_n(y)$. This is the single-endpoint algorithm of Wang §8 with the new scale and a smaller exact duration window. It deals also with the tied-history case by retaining the previous row. It makes no assumption about convergence of any candidate.

The checker includes two ways to verify a candidate: literal arithmetic replay and factor extraction (cf. the inverse recognition in Note 175e). For the latter form $C=2^s y-3^n x$. For $n>1$ the first gap must be $a_1=v_2(C-3^{n-1})$ since $C=3^{n-1}+2^{a_1}C'$ and $C'$ is odd. Reject if $C-3^{n-1}$ is not positive, the gap is not positive, or the remaining duration cannot cover the remaining gaps. Recur on $C'$; at $n=1$ require $C=1$ and one positive remaining duration. Conversely these identities with odd positive $x,y$ give $3x+1=2^{a_1}z$ for odd positive $z$: divisibility follows from $3^n x+C=2^s y$, and oddness from the same identity divided by $2^{a_1}$ because $C'$ is odd and $s>a_1$. Induct and finish at the single-gap identity. Thus the extractor cannot accept an illegal word.

Compared with the old $n\le s<3n$ window, there are $D_n-n+1=(5/4)n+O(1)$ trials per row instead of $2n$. Their total through $N$ is $(5/8)N^2+O(N)$ instead of $N(N+1)$. For a literal replay budget counted in shortcut steps, the per-row sum of trial durations is $(65/32)n^2+O(n)$ instead of $4n^2-n$ (leading ratio $65/128$). These are upper-budget reductions, **not** measured runtime percentages; the cubic worst-case replay order is unchanged. The denominator exponent drops from $3n$ to about $9n/4$.

There is also a separate improvement to the last-gap window in the direct recurrence (1). At a unit endpoint let $a_0$ be its least legal exponent and $a=a_0+2k$. Any maximizing candidate must be at least $2^{-a_0}$ and hence

$$4^k\le3H_{n-1}(z)+1\le2((3/2)^n-1),\qquad 4^k2^n\le2(3^n-2^n).\tag{7}$$

It suffices to try $0\le k\le\max\{k:4^k2^n\le2(3^n-2^n)\}$. The original legal exponent bound is still valid. This reduces the direct recurrence's last-gap range and is distinct from the total record duration bound (3).

## 4. Reproduction and finite sharpness controls

Run from the repository root:

```sh
python3 collatz/checks/price-floor-certificate.py
c++ -O3 -std=c++17 collatz/checks/record-duration-table.cpp -o /tmp/record-duration-table
/tmp/record-duration-table 14
```

The Python implementation independently computes (2), the five initial stages, the full four-stage rational certificate, and checks (5) at shifts -15 through 15. These finite arithmetic checks support the induction rather than replace it. It compares the new price row with the old scale/range and literal replay, as well as the residue-table recurrence, at all 3,279 endpoint classes across depths 1 through 7, and compares new vs old row on 100 deterministically sampled positive odd endpoints below $2^{130}$ at depths through 20. It also verifies that the periodic-gap family beginning with $(2,2)$ followed by repetitions of $(1,2,4,2)$ gives actual strict maximizing histories at tested lengths $5,9,13,17,25,41,65,101,129$, with durations $11,20,29,38,56,92,146,227,290$, respectively. These witnesses specify the odd endpoint using the affine congruence $2^s y\equiv C\pmod{3^n}$. This is **not** a proof that the family is a record at every such depth.

The separate C++ table computation uses integer-scaled direct recursion with the old last-exponent bound, compares (7), and checks the scale (3) at every endpoint residue at all depths 1 through 14: 7,174,452 rows and 955,792 strict active rows. It replays a least positive odd starting representative of every active history (determined by its odd numerator and duration) to verify the exact duration, positivity/oddness and endpoint residue. The maximum observed strict duration equals (3) at every tested depth:

| depth | strict active rows | max duration | number attaining it |
|---:|---:|---:|---:|
|1|2|2|1|
|2|4|4|1|
|3|8|6|1|
|4|18|8|2|
|5|48|11|1|
|6|134|13|3|
|7|372|15|6|
|8|1050|17|13|
|9|3026|20|1|
|10|8774|22|5|
|11|25444|24|16|
|12|73894|26|43|
|13|215202|29|1|
|14|627816|31|6|

Full retained stdout files accompany the checkers. The final C++ column is the $k$ cap in (7), the penultimate column is the least nontrivial positive start found among strict active rows, and the other columns are depth, residue count, active count, maximum duration, theoretical cap and count attaining it. The C++ run uses fixed-width unsigned arithmetic for the stated bounded depths; the Python certificate uses arbitrary-precision integers and exact fractions. Neither checker invokes Lean. The primary work has a [separate formal verification index](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/optimal-histories/verification.md); no local Lean proof or third-party verification of this new certificate is claimed.

## 5. Exact remaining obstruction

The result controls **strict optimal-intercept records**, not all legal odd histories, and the 9/4 upper rate is still above $\log_2 3$. It supplies a smaller computational price scale but does not show that optimal histories recapture every component or that every source descends. An infinite sequence of depths, even if a particular high-duration family were proved sharp, would not address that missing universal statement. No convergence proof or counterexample is asserted. A potentially useful next step is to seek a certificate on record *sources* or endpoint-reachable prefixes rather than just on durations, preserving enough coupling to control prices as depth grows.
