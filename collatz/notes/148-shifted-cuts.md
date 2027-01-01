# A conditional bound of 258 runs for a positive cycle

1 January 2027 · [New calculation](../checks/shifted-cuts.js) · [Log](../LOG.md)

Write the odd labels in one least period as $x_i$ and put $2^{a_i}x_{i+1}=3x_i+1$. A run is a maximal **cyclic** stretch of identical $a_i$. Thus $1,1,3,2,2,1$ would count as three runs. There is no upper limit on the individual $a_i$.

**Working result.** Under the verification and computational inputs in §1, any nontrivial positive Collatz cycle has at least **258 runs**. This extends the 256 comparison in P. Levchenko's [27 December 2026 manuscript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/runs.tex). The count is different from the number of local minima used elsewhere in this notebook. This is a computer-assisted deduction with external inputs, open to independent reproduction. We make no claim of priority.

The idea is to move the height thresholds earlier in the proof far enough to reuse both of the manuscript's completed opening tests. A split after **two** falling runs reduces the size of one list. Grouping by the sum of the opening block index and the length of an internal rise avoids generating the same list repeatedly. We change neither of the large opening searches.

## 1. Exactly what is imported

Use [Bařina's verification below $2^{71}$](https://doi.org/10.1007/s11227-025-07337-0) and the [Simons–de Weger separation estimate, Lemma 12](https://doi.org/10.4064/aa117-1-3) in the form used by Levchenko. For the earlier finite inputs we use revision [30100d9](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/README.md), specifically the following parts of the [numerical transcript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/lift.txt).

* At most 207 runs between two starts of height at most 81 allow fewer than $k_{93}-4\cdot10^{18}$ odd departures. This follows from the recorded slack $4\,533\,143\,174\,791\,487\,508$ in the comparison that also includes 24 short arcs.
* Use the six height entries below with the original index convention.

$$
\begin{array}{c|rrrrrr}
j&208&212&218&221&222&223\\ \hline
h_j&1330&840&495&311&304&294
\end{array}
$$

Their meaning is given in §3. They rely on the earlier length bounds, anchor comparisons and residue tests in the manuscript.
* Use the two zero-survivor results from [the ordered tests](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/ordered_cuts.prefix), including coverage of every opening input and the stopping bounds in [the algorithm](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/prefix.cpp). Section 6 checks that the same cuts suffice.

We have read these results and have **not** rerun those large external calculations. The new script recomputes the period gap inequalities, the auxiliary numerical comparisons and the 15 new residue exclusions. It does not establish the three imported items. No claim of formal verification is made for this extension.

## 2. Starts and periods

Suppose there are at most $G=257$ runs. Write $k$ for the number of odd departures, $t=\sum_i a_i$, $F=2^{71}$ and $g=t\ln2-k\ln3$. Let $X=(x+1)/2$ and $z=\log_2 X$. A rising run $U$ has exponent one and length $\nu_2(X)\le z$. It multiplies $X$ by $3/2$ at each step. A falling run $D$ has constant exponent $a\ge2$. In both cases
$$
                   2^a X'=3X+2^{a-1}-1 .
$$
A rise gains less than $0.585$ per step and a fall loses more than $0.415+(a-2)$ since $X'>2^{70}$. Both kinds occur. A start is the beginning of a rise. A stage runs from a start up to the next start and contains at least two runs. There are at most 128 starts.

Multiplying the odd-step identities gives
$$
 0<g=\sum_i\ln(1+1/(3x_i)) < 2\sum_{\rm starts\ v}1/(v-1).
$$
In fact along rises $x-1$ grows at least by $3/2$ per step, and backwards over falls it grows at least by $4/3$. Sum the two geometric series toward the associated start, counting the peak on the falling side. A start costs at most 2 in the bound on $Fg$, or at most $2\cdot 2^{70-b}$ when its height exceeds the integer $b$.

For $k\ge2^{160}$ put $2^s\le k<2^{s+1}$. The same separation argument as in the manuscript gives $g>(2k)^{-13.3}>2^{-11-14(s+2)}$, hence a start of height less than $20+14(s+2)$. Each stage multiplies height by at most $1.585$. If $J_1$ counts rising departures then $2k-J_1\le t<1.585k+1$, and $k\le3(J_1+1)$. Even allowing 200 stages gives $k\le600(21+14(s+2))1.585^{200}<2^s$, checked at 160 and then by growth rates.

For smaller $k$ the script uses Levchenko's interval endpoints $k_i$ and $k_{102}=2^{160}$. For each cutoff $K$ it finds neighbours $p/q<\log_2 3<r/s$ with $qr-ps=1$ and $q+s\ge K$ by mediants. For $k<K$ we have $u=qt-pk\ge1$ and $v=st-rk\ge0$, since $k=su-qv$. Consequently $g\ge r\ln2-s\ln3$. The script bounds both logarithms outwards using 300 terms of the inverse hyperbolic tangent series. Below $k_{93}$ we have $Fg>358$, impossible. For $k_i\le k<k_{i+1}$ we obtain the following strict lower bounds.

| $i$ | $Fg$ exceeds | Index offset $s_i$ |
|---:|---:|---:|
| 93 | 63.677546 | unused |
| 94 | 23.905350 | 10 |
| 95 | 8.038504 | 5 |
| 96 | 0.210163 | 0 |
| 97 | 0.157857 | −10 |
| 98 | 0.105552 | −10 |
| 99 | 0.053247 | −10 |
| 100 | 0.000942 | −10 |
| 101 | $10^{-27}$ | −19 |

## 3. The height induction

For intervals 94 through 101, an arc with at most $q$ runs has index $j=q-13+s_i$. It begins and ends at starts and its final height is at most 200. An entry $h_j=N$ excludes initial height $\le N$ when almost all $k$ departures are on the arc. A larger index covers any smaller one.

More precisely, the initial arc omits fewer than $5\cdot10^{15}$ departures by §6. The opening tests remove fewer than 3000 more. The new induction removes at most three stages per comparison from height $\le806$ and then invokes an imported entry. The original induction works from heights $\le10000$ and finishes at an anchor with length bound $<k_i-5\cdot10^{16}$. Each removal uses at most
$$
 10000(2+1.585+1.585^2)/0.415<200000
$$
departures, since a prefix of $v$ steps with $u$ rising steps ends at height at most its initial height plus $u-0.415v$. This holds also for a partial last stage. Even 260 removals and the opening cost less than $10^9$. Thus no required cut can exhaust the arc, and there is ample margin for the imported induction.

In a row $(j,N,E,f,w)$ the modular assertion is as follows. Starting at height $\le N$ with first rise length $r\ge f$, the sum of the lengths of the first and last rises and any internal rise is at most $N+E$ whenever the word **between** the first and last rises is one of
$$
        D,\ DD,\ DDD,\ DUD,\ DDDD,\ DUDD,\ DDUD .                 \tag{1}
$$
Here $w$ controls the precision of the search. The following table is read top to bottom. Each new row takes effect after its modular check and (2) pass.

| $j$ | $N$ | $E$ | $f$ | $w$ |
|---:|---:|---:|---:|---:|
| 214 | 806 | 91 | 59 | 51 |
| 220 | 480 | 79 | 27 | 50 |
| 224 | 294 | 51 | 18 | 48 |
| 226 | 280 | 62 | 25 | 49 |
| 227 | 183 | 37 | 167 | 37 |
| 228 | 178 | 39 | 176 | 38 |
| 229 | 171 | 41 | 22 | 41 |
| 230 | 161 | 44 | 30 | 43 |
| 232 | 154 | 63 | 13 | 46 |
| 233 | 103 | 35 | 88 | 35 |
| 234 | 98 | 40 | 97 | 36 |
| 235 | 93 | 42 | 18 | 39 |
| 236 | 87 | 41 | 20 | 39 |
| 237 | 82 | 43 | 20 | 40 |
| 238 | 78 | 52 | 15 | 43 |

For each row the script checks, using previously justified heights,
$$
\begin{aligned}
 N+0.585(f-1)-0.415&\le h_{j-2},\\
 1.585N-4.075&\le h_{j-6},\\
 N+0.585(N+E)-1.245&\le h_{j-6}.
\end{aligned}                                                       \tag{2}
$$
These suffice by the following cases. Write $d_i$ for the number of falling **runs** after rise $i$.

1. If $r<f$, remove one stage by the first inequality.
2. If $d_1\ge5$, remove one stage by the second. At least two of the first five falling runs have exponent above two, giving loss greater than $5(0.415)+2$.
3. Otherwise remove two stages when $d_1\ge3$ or $d_1+d_2\ge4$. Remove three in the remaining cases. The intervening word belongs to (1). At least six runs and three falling steps have been used, so the third inequality applies.

This establishes $h_j=N$ in each case if the modular assertion holds.

## 4. Splitting the modular test

Use blocks $h\le r\le\min(h+J,N)$ beginning at $h=f$ and increasing by $J+1$. Set
$$
 J=\left\lfloor\frac{200(E-w)}{317}\right\rfloor,\quad
 H=N+1+w+\left\lceil\frac{117J}{200}\right\rceil,\qquad M=H-h .
$$
Use the full $J$ even in the last block. We have $H\le N+E+1-J$. Write $X=2^r D_0$ and $D_*=3^{r-h}D_0$. Immediately after the first rise the shifted input is $3^hD_*$, and
$$
  0<D_*\le2^{N-h}(3/2)^J\le2^{M-w-1}.
$$
A violation of (1)'s length bound requires at least $M$ further rising steps.

For a list $V$ of individual exponents define $S(V)$ by starting at zero and applying the maps $Y\mapsto(2^aY+1-2^{a-1})/3$ in reverse list order. All denominators are odd. Split an intervening word as $L\,U^u\,R$, where here $u$ counts individual rising **steps**, possibly zero, and $L,R$ contain only falls. Let $\ell$ be the sum of exponents of $L$ and $v$ its number of steps. The sum of exponents after $L$, through the last rise, is at least $M$. Back substitution gives
$$
  3^vD_* \equiv
  3^{v-h} S(L) + 2^{\ell+u}3^{-h-u}S(R)
                \pmod {2^{M+\ell}}.                                \tag{3}
$$
For $u<M$, divide by the modulus to obtain a necessary test on the fractional part
$$
  0<\left\{ \frac{3^{v-h}S(L)}{2^{M+\ell}}
           +\frac{3^{-h-u}S(R)}{2^{M-u}}\right\}\le 2^{-w-1}.      \tag{4}
$$
In this expression a numerator with odd denominator is first reduced modulo the indicated power of two. The inequality uses $3^v\le2^\ell$. We also check the actual residue in (3) for divisibility by $3^v$ and size at most $3^v2^{M-w-1}$.

| Word | Left | Internal rise | Right |
|---|---|---|---|
| $D,DD$ | empty | no | $D$ or $DD$ |
| $DDD,DDDD$ | $DD$ | no | $D$ or $DD$ |
| $DDUD$ | $DD$ | yes | $D$ |
| $DUD,DUDD$ | $D$ | yes | $D$ or $DD$ |

Only $\ell<M$ needs to be listed on the left. If $\ell\ge M$ or $u\ge M$, invert just the initial one or two falling runs modulo $2^M$. The remaining contribution vanishes and the empty-left test covers this case. With $t>0$ bits left in a right list, try all exponents from 2 through $t+1$. The last value includes every larger one, since both its shift and its translated power of two are then invisible. Query every partial run until the remaining bits are exhausted. A clipped exponent at the first step on the right of a split without a rise is $M+1$, larger than every left exponent. Thus rejecting equality of the exponents directly across that split is safe. Elsewhere the script permits redundant equalities.

The second summand of (4) depends on $m=h+u$ alone for a given $R$, since $M-u=H-m$. For $DUD$ and $DUDD$ insert one-run left entries as each new block $h$ begins. For each $m$, generate one list of right terms and query it against all accumulated blocks $h<m$ through a shared table. Every such block has an allowed $u=m-h$, and every $m$ from $f+1$ through $H-1$ is queried. This avoids a fresh generation of all right pairs for every earlier $h$.

## 5. Implementation and rounding

Write $W=H-f$. For exponent $a$ with $s$ exponent units and $d$ steps **after** it on the left, the increment to (4) is the difference of the fractions with numerator $3^{d-h}$ at precisions $M+s+a$ and $M+s+1$. This explains the backwards loops in the code. On the right use $s,d$ **before** the step, numerator $3^{-m-d-1}$ and precisions $H-m-s$ and $H-m-s-a+1$. Nonpositive precisions give zero. These formulas follow by expanding $S$ one term at a time. Every requested precision is at most $2W$.

The script computes the top 64 bits of each fraction by integer shifts and modular powers, split into 52 high bits and 12 low bits. Each signed difference has error strictly below one unit at either precision. There are at most $\lfloor(M-1)/2\rfloor$ left terms and $\lceil M/2\rceil$ visible right terms. Internal rising steps have zero translation. Thus the total error is bounded by $W$ units at either precision.

For the high parts modulo $2^{52}$ look for a sum from $-W$ to $2^{51-w}+W$, inclusive, allowing wrap. The interval is shorter than the bin width, so checking the linked lists in its two endpoint bins suffices. Lift a sum near the upper wrap point to a signed negative integer. Combine with the low parts and test the corresponding enlarged interval at 64 bits. Each survivor is checked directly in (3) with arbitrary precision.

All ordinary arithmetic on these digits is exact. High digits are added or subtracted in pairs, reducing after each difference is added, and intermediate absolute values stay below $2^{53}$. The low sum has magnitude below $4096W$. Multiplication by 4096 to combine the parts occurs only after the high sum has passed its narrow interval. The five fields of a stored left description are each smaller than 1024, so their packed integer is below $2^{50}$. Table indices and per-table counts are below $2^{32}$.

**A useful failure.** Trying $N=280,E=62,w=49,f=1$ gives a modular hit with $h=1$, left exponents $3,286$ and right word $2^{167}$ (167 copies of 2). The returned $D_*$ has 284 bits and is not divisible by 3. It would force $r=h=1$, whereas $X=2D_*$ is then too large. We retain the hit as a positive control. The stronger cut at index 224 permits $f=25$ at index 226, avoiding that range of the test entirely.

## 6. Finishing the arc comparison

Mark some starts, partitioning the period into arcs. Take a longest arc in runs. With $m$ marks it uses at most $257-2m+2$ runs. When the marks have height at most 93, all other arcs together have fewer than $5\cdot10^{15}$ departures. Indeed each has at most 128 runs, thus at most 64 stages. With $s$ stages its length is bounded by
$$
 \frac{93}{0.415}\left(1+\frac{1.585^s-1}{0.585}\right)
$$
by summing the possible rise lengths and using the loss per fall. The sum of the $s$ is at most 128. By convexity $1.585^s-1\le(s/64)(1.585^{64}-1)$. Using 128 for the number of constant terms gives the claimed bound.

* In interval 93 at least 26 starts have height at most 81, since $50+206/2048<63.677546$. Take 26 marks. The longest arc has at most 207 runs, excluded by the imported length comparison.
* In interval 94 the same charge forces 12 marks at height at most 81. Their longest arc has index at most $244+10-22=232$, excluded by $h_{232}=154$.
* For intervals 97 through 100 there is a start of height at most 81, 82, 83 or 89 respectively. One mark gives index at most $244-10=234$, with $h_{234}=98$. For interval 101 one mark at height at most 200 gives index at most 225, covered by $h_{226}=280$.

In interval 95, eight marks at height at most 93 would give index at most $244+5-14=235$, excluded by $h_{235}=93$. Therefore at most seven starts lie this low. If at most three starts had height at most 74, sorting the remaining charges would give
$$
                  Fg<6+8/16+242/2^{23}<8.038504 .
$$
In interval 96, six marks at height at most 93 would give index at most 234, again impossible. If at most one start had height at most 77 and none had height at most 74, then
$$
                  Fg<2/16+8/128+246/2^{23}<0.210163 .
$$

Now mark **all** starts at height at most 77. In interval 95 with exactly four marks, all four are at most 74 in height and the index is at most 243. With five or more, the index is at most 241. In interval 96 a single mark has height at most 74 and index at most 244. With two or more marks the index is at most 242.

Thus it suffices to treat initial height and index bounded by $(74,244)$ or $(77,242)$. For a fall in run $p$, numbered from the opening rise, its resulting height must exceed $\max(77,h_{j-p})$, using 77 alone if necessary. Indeed the next start can be no higher and uses at least $p$ complete runs, even when this fall lies inside a longer run. That start is internal. As in the manuscript the opening tests require fewer than 1000 steps to reach the relevant falls on a surviving path. Height at that point is below $77+0.585(1000)$, so fewer than 2000 further falls can occur before a rise. This is within the allowance of §3.

Beginning at $p=2$, the required lower cuts include exactly the following two lists from the manuscript.

| Initial bounds | Cuts sufficient for exclusion |
|---|---|
| $(74,244)$ | 77, 77, 77, 77, 78, 82, 87, 93, 98, 103, 154 |
| $(77,242)$ | 77, 77, 78, 82, 87, 93, 98, 103, 154 |

If the last listed run rises, apply its threshold to the next fall, which is valid by monotonicity. The imported searches have zero survivors in both cases. This contradicts $R\le257$ and establishes the conditional comparison.

## 7. Reproduction

Run **node collatz/checks/shifted-cuts.js** with a recent 64-bit Node.js. No packages or network access are needed. A complete run took about three minutes on one machine. After the period comparisons, the expected positive control and the height comparisons, the row counts were as follows. The exact column counts full residue checks after excluding equal exponents across a direct junction. All returned no match in the stated rows.

| $j$ | Blocks | Left entries | Queries | Exact |
|---:|---:|---:|---:|---:|
| 214 | 29 | 90,934,221 | 2,819,883,648 | 0 |
| 220 | 24 | 26,205,795 | 609,362,740 | 0 |
| 224 | 139 | 48,355,285 | 194,173,024 | 11 |
| 226 | 29 | 9,385,391 | 114,708,366 | 0 |
| 227 | 17 | 109,201 | 411,239 | 0 |
| 228 | 3 | 12,672 | 94,778 | 0 |
| 229 | 150 | 14,628,210 | 42,625,686 | 0 |
| 230 | 132 | 10,687,440 | 31,415,184 | 0 |
| 232 | 13 | 1,527,155 | 22,092,452 | 396 |
| 233 | 16 | 87,836 | 333,643 | 0 |
| 234 | 1 | 4,191 | 71,125 | 0 |
| 235 | 38 | 1,213,449 | 5,303,255 | 0 |
| 236 | 34 | 930,787 | 4,106,637 | 0 |
| 237 | 32 | 808,280 | 3,585,673 | 0 |
| 238 | 11 | 349,452 | 3,234,742 | 3 |
| Total | 668 | 205,239,365 | 3,851,402,192 | 410 |

A separate count of the lists agrees in all 15 rows. For a check without modular arithmetic, let $d(s)$ count divisors of $s$ greater than one, and put $A(t)=\sum_{s=1}^t d(s)$. For a block of precision $M$ the number inserted on the left is
$$
             1+A(M-1)+\sum_{1\le s<M}d(s) A(M-1-s).
$$
The count for one visible right run is $R(t)=\sum_{a=2}^{t+1}\lceil t/a\rceil$. For up to two runs use $Q(t)=R(t)+\sum_{1\le s<t}d(s)R(t-s)$. Sum $Q(M)+\sum_{t=1}^{M-1}R(t)$ over the blocks, then add $\sum_{t=1}^{H-f-1}Q(t)$ just once for that row. Agreement checks enumeration sizes. It cannot detect an error in the residues themselves.

## 8. A second implementation for nine rows

Run **node collatz/checks/shifted-cuts-exact.js** for [a separate exact check](../checks/shifted-cuts-exact.js) of rows 227, 228 and 232 through 238. This uses the same split but different arithmetic. For each block every fraction is scaled by $2^{2M}$, enough for the complete denominator. The program stores negatives of left terms and compares the right term to them in bins of width $2^{2M-w-1}$. It rebuilds the right lists separately for each block and internal rise length. Equal exponents within the left pair are omitted. These choices change the query counts.

| Row | Queries | Positive gaps within (4) |
|---:|---:|---:|
| 227 | 2,125,114 | 0 |
| 228 | 213,858 | 0 |
| 232 | 88,512,203 | 8 |
| 233 | 1,630,488 | 0 |
| 234 | 71,125 | 0 |
| 235 | 43,187,984 | 0 |
| 236 | 31,154,358 | 0 |
| 237 | 26,202,521 | 0 |
| 238 | 12,144,851 | 0 |
| Total | 205,242,502 | 8 |

All eight failed the stronger requirements in (3). Indeed a scaled gap must be a multiple of $3^v2^{M-\ell}$ with quotient at most $2^{M-w-1}$. The discarded row from §5 produces a flag here too. These checks confirm nine exclusions with no bit truncation. Both programs use the same mathematical reduction and neither is an external review.

## 9. Full-width replay of every row

The [C++17 checker](../checks/shifted-cuts-full.cpp) keeps the entire residue for every right term. For each row let $T=32\lceil 2W/32\rceil$, increased to 64 if necessary. Use scale $2^T$ for every fraction. An entry with numerator $3^i$ at precision $t>0$ is
$$
              3^i\,2^{T-t}\pmod{2^T}.
$$
Precompute the powers of three modulo $2^T$ and their shifts by zero through 31 bits. For negative exponents perform modular division by three by adding zero, one or two moduli before ordinary division. This works because $2^T\equiv1\bmod3$. All additions and subtractions use base $2^{32}$ with carry. The program accumulates signed differences using the exponents and precisions in §5.

Store the first 64 bits of the **negative** left term and the original run data. Let $x,y$ be this prefix and the corresponding prefix of a right term. If (4) holds then
$$
              (y-x)\bmod 2^{64}\ \le\ 2^{63-w}.
$$
Indeed, subtracting two floors changes the difference by less than one, and the upper endpoint on this scale is integral. This is a filter only. Search the bins containing the endpoints of the resulting short interval, reconstruct the entire left term for each match and add it to the entire right term. Require a positive gap at most $2^{T-w-1}$. Divide the gap by three exactly $v$ times, rejecting a nonzero remainder. The result must be at most $2^{T-\ell-w-1}$ by (3).

The program shares lists along $m=h+u$ as in §4. It omits equal exponents within the left pair, unlike the first implementation. The opening control triggers a hit as expected. Build with an optimizing C++17 compiler, for example with **c++ -std=c++17 -O3 collatz/checks/shifted-cuts-full.cpp -o full** and run **./full**. On Windows we used MSVC with **/std:c++17 /EHsc /O2**.

| Quantity | Full replay |
|---|---:|
| Blocks | 668 |
| Left entries | 198,697,386 |
| Right queries | 3,851,402,192 |
| Full reconstructions after filtering | 366 |
| Positive gaps within (4) | 9 |
| Survivors of (3) | 0 |

The program prints the row index followed by counts of left entries, queries, reconstructions and positive gaps. Every row matched the query total in §7. There was one positive gap in row 224 and eight in row 232. The other 13 rows had none. This confirms **all 15 new exclusions** without relying on the two-part error bounds in §5. It still depends on the split and diagonal grouping. The calculation in §8 checks nine rows without that grouping.

**Remaining work.** The earlier length tables and both opening searches in §1 remain external inputs. Another shift would require further height comparisons. Even arbitrarily large finite run bounds leave two possibilities open, cycles beyond the bound and trajectories escaping to infinity.
