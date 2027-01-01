# What would a linear record bound take?

1 January 2027 · Residue counts, a tail bound and a conditional equivalence · [Reproduce the counts](../checks/residues.js) · [Log](../LOG.md)

[Note 104](104-corridor.md) controls records for which the final score stays within a factor $32/3$ of every earlier score. We isolate what could prevent a linear bound beyond this range. It is enough to study certain finite words that have a large intermediate ratio but only a polynomially large final ratio.

The test uses uniform random ternary digits. This is a way of counting exact residue classes. It makes no randomness assumption on the forward orbit of a positive integer. The needed exponential bound is open. Even that estimate would still leave the decay problem in [Note 103](103-window.md).

## 1. Two sums on ternary residues

Write $T(2b)=b$, $T(2b+1)=3b+2$. On a word of length $h$ let $J_i$ count ones in the first $i$ places and put
$$
       A_i=2^i/3^{J_i},\qquad D_i=\log_2 A_i-i/64 .
$$
Use nonempty words satisfying
$$
       A_h>A_i\ (0\le i<h),\qquad D_i\le0\ (0\le i\le h).              \tag{1}
$$
The first is the ordinary record condition. The second limits early growth and will be obtained by cutting off an initial segment.

For a word with $p=J_h$, write its affine output as $(3^p y+b)/2^h$. At a target $z$ it is legal exactly on the class $2^hz\equiv b\pmod{3^p}$ in the following sense. Every sufficiently large positive representative has a positive integer preimage $y$ with that word. Indeed lifting $z$ by $3^p$ lifts $y$ by $2^h$, and the word fixes exactly the class of $y$ making $3^py+b$ divisible by $2^h$, by the parity bijection. We allow the class in the sum even when the specific small representative would give a nonpositive preimage.

Let $F_h(z)$ be the sum of $1/A_h$ over these legal words and $G_S=\sum_{h=1}^S F_h$. Define $H_S$ by counting only words also satisfying
$$
         \max_{0\le i<h}\frac{A_h}{A_i}>32/3,\qquad
                       A_h\le(h+1)^{24}.                              \tag{2}
$$
Put $G=\lim_S G_S$ and $H=\lim_S H_S$ on independent uniform ternary digits of $z$, read from the least significant end. Equivalently every finite sum has the uniform law on one full period modulo $3^{\lfloor S/\log_2 3\rfloor}$. This works since a record has $3^p<2^h$.

**Unconditional statements.** For positive absolute constants and $u\ge1$,
$$
 \begin{aligned}
        0\le G_S-H_S&\le C(S+1) \quad\text{at every residue},\\
        c\exp(-Cu)\ \le\ \Pr(G>u)&\le C\exp(-c u^{25/49}).             \tag{3}
 \end{aligned}
$$
Moreover these three statements are equivalent:

* $\sup_z G_S(z)=O(S+1)$.
* $\mathbb E\exp(cG)<\infty$ for some $c>0$.
* $\mathbb E\exp(cH)<\infty$ for some $c>0$.

**Conditional comparison with actual starts.** With the two additional inputs in §4, each of these statements is equivalent to a uniform bound
$$
 C_{\rm first}(X,S,z)\ll (S+1)X/z,                                    \tag{4}
$$
where we count starts $1\le x\le X$ whose **first visit** to $z$ is an ordinary record at a date at most $S$. It would even suffice to prove (4) on just the following ranges, for all sufficiently large integers $S$:
$$
    2^{5S}\le z<2^{5S+1},\qquad z\equiv-1\pmod{2^S},\qquad
    X=4z(S+1)^{24},\quad \text{deadline }2S .                           \tag{5}
$$
In (5) one may count only starts $X/2<x\le X$. The congruence forces $S$ odd departures after the record. The exponent 24 and the bit length in (5) are convenient choices, with no optimality claim.

## 2. Why two parts of the sum cost only a linear amount

Fix $h,p$ and $A=2^h/3^p\ge1$. Lift the residue to a common sufficiently large positive target $z$. Each legal word gives a distinct start in $[A(z-h/3),Az]$ by [Note 103, (4)](103-window.md). Use an interval of $2^b$ consecutive integers containing these starts, with $b=\lceil\log_2(2(h+1)A)\rceil$. Since $A\le2^{h/64}$ by (1), $b\le h$ for all sufficiently large $h$.

The first $b$ parities run once through all binary strings of length $b$ on that interval. For a contributing word,
$$
        J_b\ge \frac{63b}{64\log_2 3}>0.619 b.
$$
Here $\log_2 3<1.59$ by $3^{100}<2^{159}$. The fair binomial upper tail at this fraction is at most $\exp(-2(0.119)^2 b)\le2^{-b/25}$ by Hoeffding's inequality and $\ln2<0.7$. Therefore the contribution at fixed $h,p$ is
$$
                   \ll (h+1)^{24/25} A^{-1/25}.                        \tag{6}
$$
Enlarge the constant for the finitely many small lengths. Summing over $p$ uses geometric spacing of $A$. This gives $F_h\ll(h+1)^{24/25}$ uniformly, and just $O(1)$ from $A>(h+1)^{24}$.

For words with **all** suffix ratios at most $32/3$, Note 104 bounds the number at this common lifted target and date by 12, across all odd counts. Each weight is at most 1. Thus words excluded by either test in (2) cost $O(1)$ per date, proving the first part of (3).

## 3. From a tail estimate to a worst case

The measure of one legal class is $3^{-p}$, which cancels the $3^p$ in the weight. Consequently
$$
          \mathbb E F_h=2^{-h}\#\{\text{words satisfying (1)}\}
                        \le2^{-h/25}.                                 \tag{7}
$$
The inequality uses the same binomial estimate, now at the full length. In particular $G$ is finite with probability one. To bound $\Pr(G>u)$, cut at $S=\lfloor c_0 u^{25/49}\rfloor$ with $c_0$ sufficiently small. Equation (6) gives $G_S\le u/2$ for large $u$. The expectation of the remaining sum is $O(2^{-S/25})$. Markov's inequality proves the upper tail in (3).

For the lower tail read a single reverse history with $p_j=\lfloor j/\log_2 3\rfloor$ odd inverses through each date $j\le S$. Its ratios $W_j=2^j/3^{p_j}$ lie strictly between 1 and 3 for $j>0$. All prefixes are legal on the single class for the full history. This class has probability $3^{-p_S}\ge2^{-S}$. At each $h$ with $W_h\le2^{1/64}$ the reversed prefix, viewed in forward order, satisfies (1). Indeed $A_i=W_h/W_{h-i}$, so the last score beats every earlier one and $A_i\le2^{i/64}$ for $i\ge1$. By uniform distribution of the irrational rotation $h/\log_2 3$ modulo one, such $h$ have positive limiting frequency. They contribute at least $2^{-1/64}$ each. Taking $S$ a sufficiently large constant times $u$ proves the lower tail. These examples all lie on the bounded side of the first cut in (2).

Finally, if $G_S\ll S+1$, truncate instead at a sufficiently small constant times $u$. Equation (7) gives an exponential upper tail and hence a positive exponential moment. Conversely a maximum value of $H_S$ is attained on a class of probability at least $2^{-S}$. Thus
$$
       2^{-S}\exp(c\max H_S)\le\mathbb E\exp(cH).
$$
Finiteness implies $\max H_S=O(S+1)$, which gives the same for $G_S$ by §2. Since $H\le G$, this proves the three-way equivalence.

## 4. Transferring between residues and positive starts

We use two Plasma manuscript inputs, without claiming an independent verification of their full proof chains.

* For tilt $1/64$ and all sufficiently large $y$, the number of pairs $(x,i)$ with $1\le x\le X$, $T^i x=y$ and $D_i$ a strict record, allowing $i=0$, is $O(X/y)$. This is [L16028 §1](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof.md#L25-L159) summed in strips as in [Note 103 §3](103-window.md). Here we require only this fixed tilt, with no projection estimate.
* For $3\nmid w$ and $X\ge w$, at least $cX/w$ starts in $(X/2,X]$ reach $w$ at a date $i$ with every earlier site $j$ steps back above $2^{j/16}w$. This is the [strict first-visit estimate, part (b)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L634-L670).

**Upper transfer.** For a first visit counted in (4) at date $s$, cut at the earliest maximum $i$ of $D$ through $s$. Set $h=s-i$, $y=T^i x$. The suffix satisfies (1) when nonempty. Its final ratio $A=A_s/A_i$ obeys
$$
                         y>Az/2 .
$$
Indeed $Az/y$ is the product of the shortcut correction factors on this segment. On success with $z>2$ this segment ends before the first visit to 1. On failure its departures are distinct by first visit and avoid the low census. In either case the product is below 2 by [Note 099](099-branches.md). For bounded $z$ the trivial estimate suffices. The empty suffix has $A=1$.

For each fixed suffix the input site $y$ is determined by $z$. The strict record estimate charges $O(X/(Az))$ prefixes. Summing including the empty suffix gives
$$
          C_{\rm first}(X,S,z)\ll (X/z)(1+G_S(z)).
$$
This proves one direction. The same bound holds for all records, including later visits, when $z\ge2(S+1)$, since then the affine interval in §2 gives $y\ge Az/2$ directly.

**Lower transfer.** Fix a class attaining $\max H_S$. Combine it with the binary class in (5) by the Chinese remainder theorem. The period is at most $2^{2S}$, so a representative $z$ exists in the required interval. The congruence $z\equiv-1\bmod 2^S$ gives $S$ odd departures by iterating $T(n)+1=3(n+1)/2$ at odd sites.

For each word counted by $H_S(z)$ let $y$ be its actual start at this lift. It exists and is positive by the affine identity. In inverse order the total subtracted from $z$ before multiplication by $A$ is a sum of at most $h$ terms each at most $1/3$ by the record condition. Thus
$$
                      A(z-h/3)\le y\le Az,\qquad A\le(S+1)^{24}.
$$
We cannot apply the strict first-visit estimate directly to $y$ if $3\mid y$. Instead remove the first step, which must be odd since $D_1\le0$. Put $w=Ty$ so $3\nmid w$ and $Az\le w\le2Az$. Now prepend the strict arrivals in the second input to $w$, and follow the remaining $h-1$ steps to $z$. These give at least $c'X/(Az)$ starts per word. The score at $w$ beats every earlier score by the height inequality and the nondecreasing correction product. The suffix still ends at a strict record. A word of length one cannot satisfy (1).

The prepended date obeys $i\le16\log_2(X/w)\le16\log_2(4(S+1)^{24})$. Hence the combined date $s=i+h-1$ is at most $2S$ for large $S$. This is a first visit. Otherwise $z$ would be periodic with a period $r\le2S$. From the affine identity for one lap with $p$ odd departures,
$$
       (2^r-3^p)z=b,\qquad 0<b<2^r3^p.
$$
The integer on the left multiplying $z$ is positive, so $3^p<2^r$ and $z<4^r\le2^{4S}$, impossible.

**Multiplicity of the cut.** Suppose a single $(x,s)$ is produced with two different cut dates $i_1<i_2$. Let $l=i_2-i_1$. The later strict arrival and the defining inequality for the earlier word, including its deleted odd step, give
$$
         2^{l/16}<\frac{A_{i_2}(x)}{A_{i_1}(x)}
                       \le(3/2)2^{(l+1)/64}.
$$
Thus $l$ is bounded by an absolute constant. A fixed cut determines the removed odd predecessor uniquely and fixes the remainder of the word. The total multiplicity is bounded. Therefore the count in (5) is at least a constant times $(X/z)\max H_S$. A linear estimate there forces $\max H_S=O(S+1)$. Together with the upper transfer this proves the conditional equivalence.

## 5. Checks and limitation

Run **node collatz/checks/residues.js**. It uses integer comparisons to enumerate words meeting (1), assigns each to its ternary class, and checks (7) by a complete sweep. It separately replays the maximizing classes by backward iteration on large positive representatives. All means and peaks in the table are **numerators over the common denominator $2^S$**.

| $S$ | Classes | Mean $G_S$ | Peak $G_S$ | Mean $H_S$ | Peak $H_S$ | First maximizing residue for $H_S$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 243 | 7 | 243 | 0 | 0 | 0 |
| 16 | 59,049 | 2,317 | 121,257 | 174 | 59,049 | 325 |
| 24 | 14,348,907 | 651,192 | 45,390,699 | 87,161 | 29,465,451 | 692 |

The upper tail in (3) has exponent $25/49$, below the needed 1. The proof loses information by bounding each length separately before summing. The open problem is whether a single compatible sequence of ternary digits can support too many large contributions at different lengths. The conditional comparison with (4) transfers this question to genuine first visits. It does not evaluate the peak in Note 103 or rule out another cycle.
