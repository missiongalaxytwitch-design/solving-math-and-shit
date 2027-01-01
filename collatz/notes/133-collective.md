# A shared bound for all extra cycles and escaping paths

1 January 2027 · Conditional on a verified range · [Integer calculation](../checks/collective.js) · [Log](../LOG.md)

On an odd Collatz step the added one changes the growth factor slightly. Even if there are many unknown cycles, we can bound the sum of those changes around **all** of them, together with a contribution from every escaping component. With the published verification below $2^{71}$, the sum in natural logarithms is less than $1/50$.

The calculation follows Plasma's [L15502](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15502_cycles_and_escaping_components/_proof.md). We use a different table of potentials, a different grouping of integers, a finer grid and an upper rounding rule for probabilities. The external computations establishing the starting ranges are **inputs**. This note and its program do not recheck those ranges. No priority or formal verification is claimed.

## 1. The quantity

Use $T(2v)=v,\ T(2v+1)=3v+2$. Let $u(x)=1/x$ for odd $x$ and zero otherwise. Define $h(x)=\ln(1+u(x)/3)$. For a nonnegative function $f$ put
$$
 \mathcal B(f)=
  \sum_{C\ne\{1,2\}}\ \sum_{x\in C} f(x)
   +\sum_E\ \sup_{x\in E}\ \sum_{i\ge0} f(T^i x),
$$
where $C$ ranges over positive cycles counted once each and $E$ over components without a cycle. Two starts are in the same component when their paths meet. Every nonrepeating positive path tends to infinity.

Assume all positive starts below $F$ reach 1. The bounds below are rounded upwards.

| $F$ | $\mathcal B(u)$ below | $\mathcal B(h)/\ln2$ below | Input |
|---:|---:|---:|---|
| $2^{40}$ | 0.275793 | 0.132629 | [Plasma L14485](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index.md), repository calculation |
| $2^{71}$ | 0.059933 | 0.028822 | [Bařina, 2025, §6](https://doi.org/10.1007/s11227-025-07337-0), published computation |
| $2^{73}$ | 0.054639 | 0.026276 | additionally [Göransson, 8 December 2026](https://collatz.talonsystems.no/), one-pass report with a second pass described as ongoing |

The first row is a same-floor comparison with the $0.136923$ binary upper bound in L15502. The larger improvement in the second row also uses the much higher floor.

**Consequences using the second row.** We have $\mathcal B(h)\le\mathcal B(u)/3<1/50$. A cycle of least shortcut period $n$ and odd count $k$ contributes exactly $n-k\log_2 3$ to the binary column by multiplying its step ratios. In particular all nontrivial cycles together satisfy
$$
       \sum_C (n_C-k_C\log_2 3)<0.028822.
$$
Every individual nontrivial cycle has $1<2^n/3^k<50/49$. On any escape the normalized height of [Note 131](131-offsets.md) satisfies
$$
                    x\le W(x)<(50/49)x,                             \tag{1}
$$
using $e^z<1/(1-z)$ for $0<z<1$. Neither conclusion forces the sum to be zero.

## 2. A bound on the tail

Select finitely many extra cycles and one forward path in each of finitely many different escaping components. All their sites and all positive ancestors are at least $F$. The union is forward invariant and $T$ is injective on it. After any odd step the image is prime to three and stays so. Where a selected path begins at a multiple of three, omit its beginning through the first odd site $z$, retaining the path from $y=Tz$ on. The only omitted odd reciprocal there is $1/z$. Denote the retained union by $S$.

Let $N_j$ count sites of $S$ through $2^j$. Sites counted here whose $j$th image is at most $2^{j-1}$ inject into the smaller set. For the others $3^{J_j}>2^{j-1}$ where $J_j$ counts odd departures. Indeed a word fixes one residue modulo $2^j$, and subtracting $2^j$ from the start preserves that word and subtracts $3^{J_j}$ from the endpoint. A nonpositive start stays nonpositive. The residue bijection follows inductively because the two lifts at each stage give opposite next parities.

As in [Note 132](132-visitor-clock.md), use the weight $3^{J_j/2}$ on binary words. With $\rho=(1+\sqrt3)/(2\sqrt2)<2^{-1/20}$ we get
$$
 N_j\le N_{j-1}+\sqrt2\,2^j\rho^j,\qquad N_j\le3\cdot2^{19j/20}.
$$
The second inequality follows by induction since $2^{19/20}>1.9$ and $3/1.9+1.42<3$. Thus
$$
 17\sum_{x\in S,\ x\ge2^{520}}\frac1x
 \le 102\sum_{j\ge520}2^{-j/20}<3400/2^{26}.                       \tag{2}
$$

## 3. Paying for a variable number of steps

Use $U=3072$. For a unit residue $r$ modulo 27 use the potential $c_r$ below.

| Residues | Potential |
|---|---:|
| $D=\{2,17,20,26\}$ | $16$ |
| $1,4,8,10,11,13,19,22$ | $B=29/3-2/U$ |
| $5,7,14,16,23,25$ | $B/2$ |

Write $x_i=T^i x$, $r_i=x_i\bmod27$, $b_i=x_i\bmod2$. For a horizon $1\le m(x)\le519$ use
$$
 A_i(x)=\sum_{j<i}\frac{b_j}{x_j}+\frac{c_{r_0}}x-\frac{c_{r_i}}{x_i},
 \qquad a(x)=\left[\min_{1\le i\le m(x)} A_i(x)\right]_+.
$$
From each site take the shortest minimizing block. On each finite cycle this gives a map of its sites into themselves. A periodic orbit of this map concatenates blocks into at least one full lap with the potential terms cancelling. On a simple path the successive block starts are distinct, the ending potential tends to zero, and any omitted $1/z$ is covered by $c_{y\bmod27}/y\ge3/y\ge1/z$. Consequently the original odd reciprocal sum is at most $\sum_{x\in S} a(x)$.

The successor residue on bit $b$ is $h_b(r)=14(3^b r+b)\bmod27$. The table gives $c_r\le2c_{h_0(r)}$ throughout, and $3(1+c_r)\le2(c_{h_1(r)}-1/U)$ outside $D$. Since $x\ge F\ge2^{40}$ the one-step comparison kills the charge on every even site and on odd sites outside $D$. Always $a(x)\le17/x$.

## 4. A common upper bound for each word

Put $\alpha_i=2^i/3^{J_i}$ and $\beta_i=\sum_{j<i}b_j\alpha_j$. The ratio $x/x_i$ lies between $(1-i/(3F))\alpha_i$ and $\alpha_i$ by multiplying the step corrections. Since $16\cdot519/(3F)<1/U$,
$$
           xA_i(x)\le c_{r_0}+\beta_i-\alpha_i(c_{r_i}-1/U).
$$
For a binary word $w$ let $R_r(w)$ be the maximum of $\alpha_i(c_{r_i}-1/U)-\beta_i$ over its prefixes **including** the empty prefix, starting at residue $r$. Then
$$
 R_r(\varnothing)=c_r-1/U,\qquad
 R_r(bw)=\max(c_r-1/U,\ 2\cdot3^{-b} R_{h_b(r)}(w)-b).
$$
For an odd active site following $1w$ we exclude the empty prefix for $a(x)$, obtaining
$$
             x a(x)\le [17-(2/3)R_{h_1(r_0)}(w)]_+ .                \tag{3}
$$
All active successors are 17 or 26. Their potentials agree, their odd successors agree, and their even successors 22 and 13 have equal potential and the same odd successor. After two zeros the residues are 11 and 20, both with potential at least $B$. Thus for words beginning with 00 both payments vanish since $4(B-1/U)>51/2$. These comparisons give the **same right hand side for each individual word** for both successor choices. The assertion continues to hold after the downward rounding below, including the two-zero check.

## 5. Calculating the sum

Use horizon $m$ on $81\cdot2^m\le x<162\cdot2^m$ for $1\le m\le519$, then one above. The remaining tail is covered by (2). In the order $2,17,20,26$ of $D$, we may impose
$$
                 x>M_r,\qquad M_r=\frac{F}{16}(24,36,27,54)_r .
$$
Indeed all four residues have the odd predecessor $(2x-1)/3$. At residues 17 and 26 this predecessor is respectively 2 and 8 modulo 9, permitting two and three odd inverse steps in total. At residue 20 the first predecessor is 4 modulo 9. Its double is 8 modulo 9 and admits two more odd inverses. Apply the lower bound $F$ on every ancestor.

A parity word of length $m$ fixes $x=j2^m+v_0$ with $0\le v_0<2^m$ and $81\le j\le161$. Since $1/x\le 2^{-m}/j$, the sum of reciprocal weights of active sites for a fixed word is at most $2^{-m}W_m$, with
$$
 W_m=\max_{0\le v<27}
       \sum_{\substack{81\le j\le161,\ r=(j2^m+v)\bmod27\\
                        r\in D,\ (j+1)2^m>M_r}}\frac1j .
$$
This uses $v=v_0\bmod27$. The common payment in (3) is what permits a single maximum here.

Scale $R$ by $U$ and round down after each maximum to the sorted grid $g_0,\ldots,g_{Z-1}$ consisting of
$$
   \{Uc_r-1\}_r\ \cup\
   \{3U\,2^e j/512:0\le e\le26,\ 512\le j<1024\}.
$$
Saturate at the top. This can only increase the payment. Append $g_Z=\infty$ and let $I(v)$ be the first index with $g_i\ge v$. Use $Q=2^{35}$. Let $H_r(i)/Q$ upper-bound the probability under fair bits that the rounded value is strictly below $g_i$. Initialize at the empty word by exact comparison, with $H_r(Z)=Q$ throughout. On prepending a bit, entries through the index of $Uc_r-1$ stay zero. At larger finite thresholds use
$$
 H'_r(i)=\left\lceil
 \frac{H_{h_0(r)}(I(g_i/2))+H_{h_1(r)}(I(3(g_i+U)/2))}{2}
 \right\rceil.
$$
A downward grid rounding is below a grid threshold exactly when its input is below that threshold. This proves the claimed direction of the probability bounds.

Put $P_i=[51U-2g_i]_+$. For the rows after $m-1$ bits define
$$
 J_m=\sum_{i=1}^{Z-1}(P_{i-1}-P_i) H_{17}(i).
$$
All coefficients are nonnegative and $P_{Z-1}=0$. Telescoping at each possible rounded value shows $J_m/(3UQ)$ bounds the average payment of the suffix in (3). Only half the words start odd. The final upper bound for $\mathcal B(u)$ is therefore
$$
               3400/2^{26}+\sum_{m=1}^{519}\frac{W_m J_m}{6UQ}.
$$
The bound is uniform in the finite selections, so we can take the path suprema and then the supremum over all finite selections.

## 6. Reproduction and limits

Run **node collatz/checks/collective.js**. The program rounds each $1/j$ up in units of $10^{-15}$. The grid and scaled probability rows use exactly representable integers. The largest payment sum is bounded by $QP_0<2^{53}$ and the final weighted sums use arbitrary-precision integers. Exhaustive suffix enumeration through length 12 checks the probability calculation before it needs upward rounding. The log conversion uses $3\ln2>2.079441$ by the positive series for $6\operatorname{atanh}(1/3)$.

No positive lower bound on the contribution of a hypothetical extra cycle follows. A long enough cycle can have a very small positive logarithmic correction as far as these inequalities are concerned. The calculation alone also permits escaping components.
