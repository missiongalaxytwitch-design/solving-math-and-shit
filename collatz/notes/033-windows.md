# When a bounded surplus forces just two parity blocks

1 January 2027 · Working proof · [Exact checks](../checks/windows.js) · [Odd frequencies](032-staircase.md) · [Log](../LOG.md)

At the cutoff $H=3$ in Note 032, either the number of odd steps above the three-quarters baseline tends to infinity, or the trajectory eventually consists entirely of the four-step words $OEOO$ and $EOOO$, after alignment. At $H=10$ the corresponding pair is $OEO$ and $EOO$. There is an additional restriction on the order of the blocks in both cases.

This note identifies the exact remaining question for these and six other cutoffs through 100. For each one, existence of an escaping positive integer path under the cutoff with bounded surplus is equivalent to perpetual confinement of fractional parts of a geometric sequence to one or two short intervals. We do not decide whether such confinement is possible.

## 1. Which paths and cutoffs?

Use the shortcut map $T$ with $O:x\mapsto(3x+1)/2$ for odd inputs and $E:x\mapsto x/2$ for even ones. Write $P_i$ for the number of odd departures before date $i$ and $G_i=3^{P_i}/2^i$. On a positive escape define the correction

$$
D_i=1+\sum_{k\ge i,\ E}G_i/G_k.
$$

Convergence follows from [Note 028, §2](028-ladders.md#2-why-an-escape-gives-these-blocks) and telescoping as in [Note 029, §4](029-ceiling.md#4-a-finite-endpoint-means-uniform-expansion). Fix an integer $H\ge2$. We impose $D_i<H+1$ at every sufficiently late date. This applies to any escape with this property, whether or not it minimizes a potential.

Let $a=3/2$, $h=H-1$. Use the reduced slope $\rho=p/q$ of [Note 032, §2](032-staircase.md#2-the-exact-rational-slope), determined by

$$
\Phi=\sum_{k\ge1}2^k a^{-\lfloor k\rho\rfloor}
\le h\le\sum_{k\ge1}2^k a^{1-\lceil k\rho\rceil}.
$$

Put
$$
d=p+q,\qquad A=3^p,\qquad Q=2^d,\qquad R=A-Q,\qquad
t=Q/A<1,\qquad L=\frac{2(h-\Phi)}t,\qquad c=L/A .
$$

Here $L$ measures the slack in the cutoff relative to the cost of moving one even step by one position after $q$ gaps. The following conditions will be used throughout.

$$
1<L<\min\left\{\frac52,\frac1{1-t},
\min_{1\le r<q}\frac{a^{\lceil r\rho\rceil}}{2^r}\right\}. \tag{1}
$$

An empty inner minimum is infinity. The table lists every instance of (1) through $H=100$. The left column refers to an upper bound on the endpoint, which need not be attained.

| $H$ | $p/q$ | Baseline $p/d$ | Number of intervals used in §4 |
|---:|---:|---:|---:|
| 3 | 3/1 | 3/4 | 2 |
| 7 | 13/6 | 13/19 | 1 |
| 10 | 2/1 | 2/3 | 2 |
| 16 | 21/11 | 21/32 | 1 |
| 30 | 29/16 | 29/45 | 1 |
| 41 | 141/79 | 141/220 | 1 |
| 53 | 76/43 | 76/119 | 1 |
| 81 | 194/111 | 194/305 | 1 |

**Dichotomy.** Under (1) the surplus $P_i-(p/d)i$ either tends to $+\infty$ or stays bounded. Indeed (1) of Note 032 bounds every sufficiently late downward change by a constant. In the bounded case we now prove the two-block description and give a converse.

## 2. Where the even dates can move

Index consecutive even dates by $e_j$. Let $S_k(j)=e_{j+k}-e_j-k$, the odd count in $k$ complete gaps. The cutoff at even dates is

$$
d_j=D_{e_j}-2=\sum_{k\ge1}2^k a^{-S_k(j)}<h. \tag{2}
$$

These inequalities suffice on a tail since $D_{i+1}-1=a(D_i-1)$ on odd steps. The bounded-surplus case gives bounded $Y_j=e_j-(1+\rho)j$ by evaluating the surplus at $e_j$. This sequence lies on the lattice $(1/q)\mathbb Z$. After discarding a finite prefix it has a largest value $M$ attained infinitely often. Start at any such index $j$. Then
$$
S_k(j)\le\lfloor k\rho\rfloor,\qquad
b_k=\lfloor k\rho\rfloor-S_k(j)\ge0.
$$

We claim that $b_k=0$ off multiples of $q$, and $b_k\in\{0,1\}$ at multiples of $q$. At $k=mq$, equality $b_k=0$ is exactly a return to $M$, where we can restart the argument. Subtract $\Phi$ in (2) and divide by $t/2$. A unit deficit at $k=mq$ costs $t^{m-1}$ of the budget $L$, and a deficit of two or more costs at least $(5/2)t^{m-1}$. At $k=(m+1)q-r$ with $1\le r<q$, a unit deficit costs
$$
t^m\, a^{\lceil r\rho\rceil}/2^r.
$$

Suppose a first violation occurs before the next return to the maximum. If $m$ complete multiples precede it, they all have deficit one. The cumulative cost is therefore at least
$$
1+t+\cdots+t^{m-1}+t^m C
=\frac{1-t^m}{1-t}+t^m C,
$$
where $C$ is either $5/2$ or one of the terms of the inner minimum in (1). For $m=0$ the preceding sum is empty. Both $1/(1-t)$ and $C$ exceed $L$, a contradiction. On returning to $M$ the slope times the elapsed gap count is integral, so the restarted description agrees with the original one. This proves the claim for the entire tail.

**The two words.** Align a block of $d$ letters starting one step before the nominal even date $e_j+nd$ for each $n\ge0$, choosing $j$ sufficiently late. Its even positions, indexed from zero, are

$$
1-b_n',\qquad 1+r+\lfloor rp/q\rfloor\quad(1\le r<q),
\qquad b_n'=b_{nq}\in\{0,1\}.
$$

We take $b'_0=0$. The final listed position for $q>1$ is $d-\lceil\rho\rceil\le d-2$, so there is no overlap. Call the two words $W_0,W_1$. They begin $OE$ and $EO$ respectively with identical remaining letters. Write $\epsilon_n=b_n'$.

**The exact order constraint.** At a gap index off the multiples of $q$, all future cumulative counts are at least $\lfloor k\rho\rfloor$. In fact a future endpoint at a multiple of $q$ had one extra odd step before being shifted, because the starting phase was nonintegral. At a multiple shifted earlier by one, the same lower bound holds because the start itself was moved earlier. Thus $d_j\le\Phi<h$ in both situations, using new gap indices starting at zero for the aligned path.

At an unshifted multiple $nq$, the left side of (2) is exactly
$$
\Phi+\tfrac12\sum_{k\ge1}t^k\epsilon_{n+k}
=\Phi+\tfrac Q2 f_{n+1},
\qquad
f_n=\frac1A\sum_{k\ge0}t^k\epsilon_{n+k}. \tag{3}
$$
Hence $f_{n+1}<c$ just after a zero. At a one, $f_{n+1}\le f_n$ since $f_n=1/A+tf_{n+1}$ and $0\le f_{n+1}\le1/R$. Therefore $f_n<c$ on the tail. Conversely this bound at every index implies the cutoff for any concatenation of the two words. The strict inequality matters. An abstract all-one sequence has no zero at which to start the forward implication. In the derivation from bounded surplus, returns to $M$ give infinitely many zeros.

## 3. Integer coordinates

The affine formula for $W_0$ is $(Ax+B)/Q$ with $B$ computed by starting at zero and adding $2^i$ after multiplying the current numerator by three at each odd position $i$, leaving it unchanged at even positions. Swapping the first two letters to obtain $W_1$ adds $C=3^{p-1}$ to $B$. Define
$$
0\le J<R,\qquad CJ\equiv B\bmod R,\qquad \delta=J/R.
$$
This is well defined since $3\nmid R$. Use $J=0$ when $R=1$.

For block-start states $x_n$ (now indexed by blocks) put $u_n=(x_n+B/R)/C$. The two affine formulas become
$$
Q u_{n+1}=A u_n+\epsilon_n.
$$
After the first step $Ru_n$ is integral. Indeed $Ru_{n+1}$ has denominator dividing $C$ by definition and dividing $Q$ by the recurrence since $C\mid A$. Thus $Ru_n\equiv J\bmod R$ and $u_n=m_n+\delta$ with $m_n$ integral. We get

$$
Q m_{n+1}=A m_n+J+\epsilon_n,\qquad
x_n=Cm_n+(CJ-B)/R. \tag{4}
$$

Conversely an integer solution with $m_n$ eventually positive gives, after dropping a prefix, positive states by (4), since $A/Q>1$. Integrality of the next state forces the specified word. Reducing its affine numerator modulo two forces the first parity, and repeating this argument after the actual step forces all the others. The starts grow geometrically and each intermediate state is at least $2^{-d}$ times the preceding block start. Thus the path escapes. Every complete block has $p$ odds, so its surplus is bounded. If $f_n<c$ then §2 gives the desired cutoff.

For instance, $H=3$ gives $(A,Q,J)=(27,16,2)$, $x_n=9m_n-1$. At $H=10$ the words in this alignment give $(9,8,0)$ and $x_n=3m_n-7$.

## 4. Confinement of fractional parts

Put $\lambda=A/Q$. For $b=0,1$ let $r_b$ be the unique integer in $[0,A)$ with $Qr_b\equiv J+b\bmod A$. Define two intervals

$$
I_b=\left[\frac{r_b+\delta}{A},\frac{r_b+\delta+c}{A}\right).
$$

They are disjoint in $[0,1)$ because $c<1/R$ by (1). Under (1) the following are equivalent.

* Some escaping positive integer path satisfies the cutoff and has bounded surplus.
* There is a real $\eta>0$ with $\{\eta\lambda^n\}\in I_0\cup I_1$ for every $n\ge0$.

Here braces denote fractional part. The assertion concerns existence, so we can replace a sequence by any tail by rescaling its initial real number.

**Forward.** Let $\xi=u_0+f_0$ in the coordinates of §3. Since $A f_n-Q f_{n+1}=\epsilon_n$, we obtain $\xi\lambda^n=m_n+\delta+f_n$. The integer $m_n$ is congruent to $r_{\epsilon_{n-1}}$ modulo $A$ after the first step. Divide by $A$ and discard one step to obtain the interval condition.

**Reverse.** Take $\xi=A\eta$. The intervals give $\xi\lambda^n=m_n+\delta+f_n$ with integer $m_n$ in the specified residue classes and $0\le f_n<c$. Then
$$
A f_n-Q f_{n+1}=Qm_{n+1}-Am_n-J\in(-tL,L).
$$
This is an integer congruent to 0 or 1 modulo $A$ by the residue of $m_{n+1}$. Since $A\ge9$ and $L<5/2$, the integer is 0 or 1. Call it $\epsilon_n$. Iterating $f_n=\epsilon_n/A+t f_{n+1}$ with the bounded remainder recovers (3). Equation (4) and positivity for sufficiently large $n$ now finish the proof.

**Single interval version.** Whenever $L<2$ and $tL\le1$, the open interval $(-tL,L)$ already forces the binary digit. In these rows the equivalent question simplifies to existence of $\xi>0$ with
$$
\{\xi\lambda^n\}\in[\delta,\delta+c)\qquad(n\ge0).
$$
At $H=3$ the larger interval of possible integers in the reverse argument includes $-1$. At $H=10$ it includes $-1$ and $2$. Using the two residues avoids a gap at these cutoffs.

| $H$ | $\lambda$ | $\delta$ | $c$ | Residues $r_0,r_1$ for the two-interval version |
|---:|---:|---:|---:|---:|
| 3 | $27/16$ | $2/11$ | $3/44$ | 17, 12 |
| 7 | $1594323/524288$ | $1070026/1070035$ | $438452/561006510080$ | 871271, 774463 |
| 10 | $9/8$ | $0$ | $1/4$ | 0, 8 |
| 16 | $10460353203/4294967296$ | $8/6165385907$ | $2632577074/26480130837784297472$ | 9320499353, 6562929321 |

## 5. How this relates to earlier work

[Plasma L10297](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L10297_bounded_run_block_z_reductions/_proof.md) gives a construction from generalized Z-numbers, including base $9/8$. [rStation paper 368, §§2 and 5](https://rstation.ai/problems/collatz/papers/368) gives a centered fractional-part test for unrestricted concatenations of the corresponding three-step pair in another alignment. We treat these as research manuscripts. The argument here derives the restricted block family from the cutoff and the surplus, and retains the bound on the order of these blocks.

For example, if $\{\xi(9/8)^n\}<1/8$ for every $n$ for some $\xi>0$, the integer $9f_n-8f_{n+1}$ for these fractional parts is in $(-1,9/8)$, hence binary. That suffices for the $H=10$ construction since $1/8<1/4$. In particular, proving that surplus tends to infinity for **all** escaping paths at $H=10$ would also exclude that generalized Z-number. A proof restricted to potential minimizers would require a further argument to yield the same exclusion.

## 6. Reproduction and remaining gap

Run **node collatz/checks/windows.js** with Node.js 18 or later. The script uses integer arithmetic for the cutoff comparisons. It scans $2\le H\le100$, constructs the word pairs and checks 2,640 finite lifts, using all binary patterns through eight blocks for the first five rows and through four blocks for the others. The checks reconstruct actual positive starts, follow the shortcut rule and test the integer coordinates at every block.

A separate comparison uses 2,588 periodic symbolic patterns containing a zero. It compares the correction at every even date directly to the bound on the series in (3). The periodic continuations test real inequalities only. The positive finite lifts depend on the tested length.

This reduces the remaining bounded-surplus case to an exact question about infinite fractional-part constraints. No finite enumeration here settles that question. Even excluding every such bounded-surplus path would leave escaping paths with increasing surplus, unbounded correction and the separate issue of additional cycles.
