# How big must a record be to start the difficult gaps?

1 January 2027 · Working proof · [Code](../checks/dictionary.py) · [Exact minima](../data/dictionary.csv) · [Construction](017-cuts.md)

The examples in [Note 017](017-cuts.md) forced an expensive calculation even when we chose the best cuts. But their starting records were enormous. Was that just an artifact of how we picked the starts?

**No.** In this family a gap of $d$ steps needs a starting high with $d+o(d)$ binary digits at minimum. Prescribing $s$ successive copies costs $sd+o(sd)$ digits. Even the lowest point in the first gap of a minimum-size single copy needs about $0.631d$ digits.

For the two 12,984-step examples the least possible starting highs have 12,985 and 12,986 bits respectively. The lowest points both have 8,354 bits. The code computes these finite minima separately from the asymptotic proof.

The key is that many different-looking stretches reuse the same shorter words. [Note 016](016-interruptions.md) paid for every arbitrary piece at each occurrence. Under a size condition on the intermediate states, we can pay once per distinct piece. We use a shift argument closely related to [rStation paper 402, §2](https://rstation.ai/problems/collatz/papers/402). Our application concerns positive integer trajectories and the precision at 2 of their endpoints.

## 1. The estimate

Use $T(x)=x/2$ on even inputs E and $(3x+1)/2$ on odd inputs O. Logs in this note are base two. Let $z_0=x,\ldots,z_n=y$ be actual positive trajectories with $n\to\infty$. Both the start and the parity word may vary. Assume $\log x=O(n)$.

Partition the $n$ parity letters into at most a fixed $J$ nonempty consecutive pieces. Let $\mathcal D$ be the list of **distinct words** used. Different words of equal length count separately. The list may vary with $n$.

For $W$ of length $d$ with $p$ odd inputs at zero-based positions $a_i$, define

$$B_W=\sum_{i=1}^p2^{a_i}3^{p-i},\qquad A_W=B_W/3^p,\qquad
T_W(u)=(3^p u+B_W)/2^d.$$

Let $c(b)$ remove all powers of 2 and 3 from a positive integer $b$, with $c(0)=1$. Put

$$D=\sum_{W\in\mathcal D}\log c(B_W),\qquad \lambda=\log 3.$$

In particular $D\le\lambda\sum_{W\in\mathcal D}|W|$ since $B_W<3^d$. Let $v_p$ denote the exponent of a prime $p$ in a nonzero rational.

**Claim.** If every state in the window is at least $2^{mn}$ for some fixed $m>0$, then

$$n+v_2(y)+\lambda v_3(x)\le\log x+(1+1/m)D+o(n).\tag{1}$$

No independence of the parity letters, escape assumption or restriction on the order of the pieces is required. We will deduce an application without prescribing a lower bound on the intermediate states in §5.

## 2. Exponential separation in the real absolute value

Let $P_i$ count odd inputs before local time $i$, and put $M_i=2^i/3^{P_i}$. For a piece $W$ on $[i,j)$,

$$M_j z_j=M_i z_i+M_i A_W.$$

Thus, writing $W_i$ for the pieces indexed by their starting dates,

$$R=M_n y=x+\sum_i M_i A_{W_i}.\tag{2}$$

In ordinary size,

$$1\le\frac{M_j z_j}{x}=\prod_{\substack{h<j\\z_h\ {\rm odd}}}
\left(1+\frac{1}{3z_h}\right)\le\exp(n2^{-mn}/3).$$

All terms in the sum in (2) are nonnegative. Each is therefore at most $x\,2^{-mn+o(n)}$. In the 2-adic absolute value, $R$ is especially small because $v_2(R)=n+v_2(y)$. Our task is to use this small quantity in enough independent linear forms to count repeated pieces only once.

## 3. Choosing the shifts

Assume (1) fails by a fixed positive multiple of $n$ along some sequence. Pass to a subsequence on which the number of pieces, their equality pattern, and which offsets vanish are fixed. Take limits of the bounded quantities $\log x/n$, $D/n$, $v_2(y)/n$, $v_3(x)/n$, and $i/n,P_i/n$ at all piece starts. The index $i$ here follows the corresponding cut as $n$ changes.

We use rational sequences up to eventual equality. For each monomial $u$ with nonnegative exponents in the finite list of $M_i$, put

$$\rho(u)=\lim_{n\to\infty}\frac{\log|u|}{n}.$$

Each monomial is a product of powers of 2 and 3. Consider the countable list of these monomials and their products with $x$ or any of the labelled $A_W$. Pass to a further subsequence so that **each fixed rational linear relation** on the list is eventually always true or eventually always false. This is possible by enumerating the relations, thinning successively and taking a diagonal. Hence a linearly independent finite sublist stays independent under further infinite restriction. The independence here is for sequences with fixed rational coefficients, not for numbers at one date.

We use the finite-place [Subspace Theorem in Corvaja and Zannier, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5) at $S=\{\infty,2,3\}$, with $|p|_p=1/p$. For an independent sublist $\mathbf u$ and a fixed system of independent rational linear forms at each place,

$$\liminf\frac1n\log\prod_{v\in S}\prod_j|L_{v,j}(\mathbf u)|_v\ge0.\tag{3}$$

Indeed each finite list has denominators supported on 2 and 3, and numerators and denominators of size at most $2^{O(n)}$. Scaling to integers by a common product of powers of 2 and 3 preserves the displayed product. If it were exponentially small on a subsequence, the Subspace Theorem would put infinitely many of those vectors in one proper rational subspace. This contradicts the stabilization. In dimension one use the product formula.

**No exponential cancellation among independent shifts.** For independent monomials $u_j$ and fixed nonzero rational coefficients $a_j$,

$$\lim\frac1n\log\left|\sum_j a_j u_j\right|=\max_j\rho(u_j).\tag{4}$$

To prove the lower bound take all coordinate forms except at infinity, where the coordinate at a maximizing index is replaced by that sum. The original product is one since the coordinates are units outside $S$. Apply (3). The upper bound is the triangle inequality.

Expressing a monomial in a monomial basis can use only terms of its own weight. Indeed (4) bounds the real weight of each term by that of the monomial being expressed. Applying the same proof at 2 and 3 bounds the other two weights, defined by replacing the ordinary absolute value in $\rho$ by the corresponding local one. The three weights sum to zero for each monomial, so all inequalities are equalities. Consequently dimensions of spans add over disjoint ranges of $\rho$.

**A band of shifts.** Let $H(t)$ be the dimension of the span of monomials of degree at most $t$, including 1. Fix $\eta>0$. Some fixed $t$ satisfies $H(t+1)\le(1+\eta)H(t)$, since otherwise $H$ would grow exponentially whereas the number of monomials is polynomial in $t$.

Let $l,u$ be the least and greatest weights of the $M_i$, including $M_0=1$. We have $l\le0\le u$ and $u-l\le1$. Indeed on any subinterval of length $d$ the change in $\log M$ is $d-\lambda p$ for $0\le p\le d$, of absolute value at most $d$.

Take $0<\delta<m$. For a real parameter $a$ consider the spaces spanned by

* monomials of degree at most $t$ with weight in $[a,a+\delta)$,
* monomials of degree at most $t+1$ with weight in $[a+l,a+\delta+u)$.

Call their dimensions $h,h'$. Multiplying any shift in the first list by any $M_i$ puts it in the second. Integrating the dimensions over $a$ gives $\delta H(t)$ and $(\delta+u-l)H(t+1)$ by additivity over weights. Thus for some $a$ we have $h>0$ and

$$h'\le (1+\eta)(1+1/\delta)h.\tag{5}$$

Choose a monomial basis $u_1,\ldots,u_h$ of the smaller space.

## 4. Applying all the shifts at once

Form the list of columns

$$x u_j,\quad A_{W_i} M_i u_j\qquad(1\le j\le h),$$

omitting zeros. Write $\sigma=\lim(\log x)/n$. By (4), every nonzero fixed rational combination of the $x u_j$ has real exponential order at least $\sigma+a$. In contrast, §2 puts every other column at order at most $\sigma+a+\delta-m<\sigma+a$. Here an upper order means a limsup of the normalized logarithm. Thus the first $h$ columns are independent even modulo the span of all the others.

Keep all $h$ of them and complete a basis with a subset of the others. For each distinct word $W$ at most $h'$ basis elements use $A_W$, because all accompanying monomials lie in the enlarged span. All omitted columns of the second type can be expressed using selected columns of the second type alone.

Use coordinate forms on this basis at all places except for these replacements at 2. Replace the form for $x u_j$ by the form giving $R u_j$ from (2), using the fixed expressions of the omitted columns. The replaced rows have the identity matrix in the first $h$ columns, so the forms are independent.

Since each $u_j$ is a unit outside $S$, the contribution from each replaced position across the three places is exactly

$$|x u_j|_\infty\,|R u_j|_2\,|x u_j|_3
=x\,2^{-n-v_2(y)}3^{-v_3(x)}.$$

Each retained position of the other type contributes $c(B_W)$ by the product formula for powers of 2 and 3. Thus (3) implies

$$0\le\limsup\frac{h(\log x-n-v_2(y)-\lambda v_3(x))+h'D}{n}.$$

Use (5), then let $\eta$ decrease to zero and $\delta$ increase to $m$. The limits taken at the start of §3 are unchanged by the choice of band. This contradicts the assumed failure of (1).

**Why the size hypothesis in §1 matters.** The proof uses $\log x=O(n)$ to get the height bound in (3). For an explicit failure without it, use the word $\mathrm O\mathrm O\mathrm E^{n-2}$, with offset 5. Take an arbitrarily large odd $t$ with $3^{t+2}\equiv-5\bmod 2^{2n}$. Such $t$ exist since 9 generates the group of residues equal to 1 modulo 8 at this precision, and $-5/3\equiv1\bmod8$. Indeed $v_2(9^{2^j}-1)=3+j$ by successive squaring, which gives the group order. Put $x=3^t$. Then the parity class is correct and $y=(3^{t+2}+5)/2^n$ has $v_2(y)\ge n$. All sites can be made larger than $2^n$, while $\lambda v_3(x)=\log x$ and $D=\log 5$. So (1) cannot hold uniformly for arbitrarily large starts.

## 5. When the endpoint alone is known to be large

Suppose a family of length-$n$ words has this property. For every $\epsilon>0$ there is a fixed $J_\epsilon$ such that for all sufficiently large instances some partition into at most $J_\epsilon$ pieces has

$$\sum_{W\in\mathcal D}|W|\le\epsilon n.\tag{6}$$

The pieces and their lengths may change from one instance to the next. The bound on their **number** is fixed once $\epsilon$ is fixed.

Assume $\log y\ge c_0 n$ for a fixed $c_0>0$. Then for every positive realization,

$$\log x\ge n-o(n).\tag{7}$$

If $\log x=O(n)$ we in fact have $n+v_2(y)+\lambda v_3(x)\le\log x+o(n)$. It suffices to work in this size range, since any fixed proportional failure of (7) automatically lies in it.

Choose $0<m<c_0/\lambda$. If a state falls below $2^{mn}$, start a suffix just after the last such state. Its starting value $x'$ satisfies $\log x'\le mn+O(1)$, by the bound $T(z)+1\le(3/2)(z+1)$. The suffix length $N$ satisfies

$$N\ge\frac{c_0-m}{\lambda-1}n-O(1)>mn+\kappa n$$

for some fixed $\kappa>0$ and all large $n$. This follows by applying the same growth bound to reach $y$. Every suffix state is at least $2^{mn}\ge2^{mN}$.

Restrict the partition in (6) to this suffix. At most one new word is needed, a truncation of one old piece, so the sum of distinct lengths is at most $2\epsilon n$. By (1),

$$N\le mn+O(1)+(1+1/m)2\lambda\epsilon n+o(n).$$

Taking $\epsilon$ sufficiently small gives a contradiction. Hence for all large instances **the entire trajectory stays above the floor**. Apply (1) to the full interval for each fixed $\epsilon$, then let $\epsilon$ tend to zero. This proves both assertions. No exchange of a growing dimension with the Subspace Theorem limit is needed.

## 6. Applying the result to the expensive gaps

Use the words $W=UV$ of [Note 017, §3](017-cuts.md). There are $p$ odd letters and $e=d-p$ even letters in length $d=\lfloor\lambda p\rfloor$. The two parts consist of $h$ runs with one separator apiece,

$$U=\prod_{i<h}\mathrm E^{u_i}\mathrm O,\qquad
V=\prod_{i<h}\mathrm E\mathrm O^{v_i},\qquad |U|=e,\quad |V|=p.$$

Here $h\to\infty$, $h=o(d)$, and the list of lengths in each part has the form $A+w t_i+\mathbf1_{i\ge b}$, with $t_i$ the Thue–Morse bits, $w$ either 1 or 2, and one rounding cut $b$. The two parts have their own constants and cuts.

**Small total of distinct lengths.** Fix an integer $K\ge1$. Take $Q$ to be the largest power of two at most $h/K$. In each part group $Q$ consecutive runs and their separators at a time, leaving one possible shorter tail. There are at most $2K+1$ groups per part. For $0\le j<Q$,

$$t_{aQ+j}=t_a\mathbin{\mathrm{xor}}t_j$$

by separating binary digits. Thus a complete group entirely to one side of its rounding cut has just two possible bit patterns. Allowing both sides, one straddling group and one tail gives at most six different words per part. Each has length at most $Q(|U|/h+3)$ or $Q(|V|/h+3)$ respectively. The total of distinct lengths is at most $(6+o(1))d/K$. This gives (6) for $W$ and for $W^s$ with any fixed number of copies $s$.

**Exponential endpoint.** On the final $V$ there are $p-h$ odd inputs. Therefore the endpoint is at least $3^{p-h}/2^p$ from any positive state. Its logarithm is at least $(\lambda-1)p-\lambda h$, a positive fraction of $d$ for large $d$. For each fixed $s$, (7) now gives $\log x\ge sd-o(d)$ for every positive realization of $W^s$.

For unbounded $s$ tending to infinity there is an elementary argument when the copies are consecutive record gaps. The first two highs have the same next $(s-1)d$ letters, so their difference is a positive multiple of $2^{(s-1)d}$. But the first new high is at most $(3x+1)/2$, since the preceding state is at most $x$. Hence $\log x\ge (s-1)d-O(1)$. Combining the bounded and unbounded cases by subsequences gives $\log x\ge sd-o(sd)$ for arbitrary $s\ge1$.

[Note 017](017-cuts.md) supplies a realizing high $x\le(3^k+1)2^{sd}$ with all $s+1$ highs congruent to $-1$ modulo $3^k$, where $k=v_{h-1}=o(d)$. Thus the minimum has logarithm $sd+o(sd)$ even with this extra congruence.

**The lowest point.** In a single copy, write $z$ for the state at the start of $V$. Then

$$z=3^h 2^{-e}x+B_U/2^e,\qquad 0\le B_U/2^e\le(3/2)^h.$$

For a minimum-size realization $\log x=d+o(d)$, so $\log z=p+o(d)$. The trough is $z/2$. Indeed the states immediately before O decrease through $U$, and the E after the last such O takes the value below the preceding low since $(3u+1)/4<u$ for $u>1$. All these states exceed 1 for large $d$ by §5. The lows immediately after E increase through $V$, because each odd run has length at least three. Thus

$$\log\min_{0\le i\le d}z_i=p+o(d)=(\log_3 2)d+o(d).$$

On any one escape, occurrences of this family would therefore have to start at records at least $2^{d-o(d)}$ high. This rules out arbitrarily long examples of this specific type at records with $\log x\le(1-\epsilon)d$ for fixed $\epsilon>0$. It does not show that all expensive gaps share the repeated-block property.

## 7. Exact checks and context

```sh
python -B collatz/checks/dictionary.py
```

The [table](../data/dictionary.csv) gives bit lengths (floor of log plus one) for both run-length variants from Note 017. It records the minimum initial high for one and three copies, and the corresponding minima when the highs must equal $-1$ modulo the full indicated ternary power. The last columns describe the grouping in §6 for $K=8$ on one copy.

| Steps per gap | Stride | One gap | Trough | Three copies | Three with matching digits |
|---:|---:|---:|---:|---:|---:|
| 206 | 2 | 204 | 148 | 619 | 632 |
| 813 | 2 | 814 | 553 | 2,438 | 2,469 |
| 6,492 | 2 | 6,494 | 4,212 | 19,473 | 19,561 |
| 12,984 | 1 | 12,985 | 8,354 | 38,953 | 39,078 |
| 12,984 | 2 | 12,986 | 8,354 | 38,953 | 39,076 |

**Why the minima are exact.** The word fixes one class modulo $2^{sd}$. A strict high reached at positive time must be $-1\bmod 3$, since the last input was odd. Conversely every such value above 1 has a smaller odd predecessor. For $k$ prescribed digits use $-1\bmod 3^k$ and the $k$-step predecessor from Note 017. The script takes the least positive simultaneous solution and tries candidates in increasing order, checking every step until the first successful one. The lift in Note 017 guarantees a witness no later than the second candidate for these examples. If a prior state is repeated before a proposed high, no later strict record can occur.

The script also checks the affine sum (2) on all 512 nine-letter words at six cutting widths, and the group count and affine identities for the constructed examples at $K=1,2,4,8$. The checks establish finite arithmetic, not the asymptotic onset in (1).

**Related work.** [Paper 402, §2](https://rstation.ai/problems/collatz/papers/402) uses monomial bands to charge distinct blocks in a dyadic entrance problem. The argument here uses separation in ordinary size from a lower bound on the positive states, then replaces all starting-value forms at 2. Compare [paper 104](https://rstation.ai/problems/collatz/papers/104) on aligned dictionaries, [paper 173](https://rstation.ai/problems/collatz/papers/173) on factor complexity, and [paper 147](https://rstation.ai/problems/collatz/papers/147) on the depth of returns built from periodic fragments. The proofs here use the classical theorem cited in §3 and ordinary parity arithmetic. We claim neither priority nor formal verification.
