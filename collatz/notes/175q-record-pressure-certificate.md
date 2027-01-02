# Note 175q — A record-survival pressure certificate and sparse permanent winners

2027-01-02. Continue the exact optimal-intercept history analysis in [Note 175p](175p-record-duration-floor.md), now beyond duration: a residue-sensitive Lyapunov certificate controls every descendant of a given record word, yields an effective exponential tail for the total birth mass of record labels, and bounds the number of possible permanent winning positive starts in an arbitrary dyadic interval starting at one. The positive-integer Collatz conjecture remains unresolved.

Primary comparisons: Yakun Wang, [*Optimal Inverse Histories and Component Energies for the Collatz Map*, v1, 27 December 2026](https://hexagonmath.org/2612.09500v1), §§2.1–3.3, 5, 6.3; and [*Digit Laws for Record Inverse Histories of the Collatz Map*, v1, 26 December 2026](https://hexagonmath.org/2612.08529v1), especially §1.3 and Theorem 1.4. Current v1 PDFs checked. Wang's birth bound and component-energy theorem are used as inputs in §3 below, and the digit-law estimates apply to selected critical-duration records and available digit precision. The certificate here instead uses any exact record prefix cylinder, without a critical-duration assumption or a distributional assertion for a fixed integer. The fundamental affine-word and prefix properties are prior; no priority claim for a general dimension/counting deduction. Wang's [formal verification index](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/optimal-histories/verification.md) covers the source results, not this new numerical certificate. No local Lean executable or third-party audit was available.

## 1. A relaxed survival process, with the correct direction of implication

For a gap word of length $n$ and total shortcut duration $s$, let $h$ be its affine intercept and $G=3^n/2^s$ its gain. A strict record at an odd endpoint $y$ has $h=H_n(y)>H_{n-1}(y)$, where $H_n$ is the maximum intercept of histories of length at most $n$. Every prefix of a record is strict and a record depends only on its gap word (Note 175p; Wang Lemmas 2.1–2.2 and Proposition 2.3). In particular, every finite word corresponds to exactly one odd cylinder modulo $2^{s+1}$, of conditional Haar weight $2^{-s}$ on odd starts. At each extension by a gap $a\ge1$, that relative cylinder weight is $2^{-a}$: the new odd endpoint lies in an odd progression of stride $2\cdot3^n$ as the starting lift varies, so the residue specifying $v_2(3y+1)=a$ is one class modulo $2^a$ of the lift. Equivalently use the same full binary-word cylinder identity for the whole word and divide its weight by the prefix weight.

Compute $H_0,H_1,H_2,H_3$ by the exact residue recursion in Note 175p,
$$H_j(y)=\max\left(\{0\}\cup\left\{\frac{3H_{j-1}((2^a y-1)/3)+1}{2^a}:1\le a\le j+2,\ 2^a y\equiv1\pmod3\right\}\right).$$
Its period is $3^j$. The two floor arrays needed here are
$$H_2=(0,7/16,7/8,0,5/8,1/2,0,1/4,5/4),$$
$$\begin{split}H_3={}&(0,37/64,37/32,0,5/8,1/2,0,1/4,5/4,\\
&0,23/32,7/8,0,19/16,1/2,0,1/4,29/16,\\
&0,7/16,23/16,0,29/32,1/2,0,1/4,19/8).
\end{split}$$
A record prefix of depth $n\ge3$ has state $(h,r)$ with $r=y\bmod9\in\mathcal R=\{1,2,4,5,7,8\}$ and $h\ge H_2(r)$. If its extension by $a$ is a record, write
$$g=(3h+1)/2^a,\qquad R=(3r+1)2^{-a}\pmod{27},\qquad r'=R\bmod9.$$
Necessarily $g\ge H_3(R)$. This is because the child wins against histories of all lengths at most $n+1$, including length at most three, and the formula for $R$ uses the known residue of the parent modulo 9. The set of extensions obeying this necessary inequality may strictly contain the actual record children; all weights in the following majorant are nonnegative. No independence hypothesis about the parities of one positive integer is made.

For any $w\in(0,1)$ define the relaxed positive operator
$$\mathcal L_w V(h,r)=\sum_{a\ge1:\,g\ge H_3(R)}w^a V(g,r').\tag{1}$$
The sum is finite for each finite $h$ since the new endpoint residue is a unit and its floor is at least $1/4$.

## 2. A single rigorously checked potential for three pressures

**Certificate theorem.** There is an explicit positive function $V$ on the whole state space $h\ge H_2(r)$ satisfying
$$\frac{19}{20}\le V(h,r)\le1+\sqrt h,$$
$$\begin{array}{c|c}
w&\mathcal L_w V(h,r)/V(h,r)\text{ at most}\\ \hline
1/2&953/1000\\
257/500&997/1000\\
103/200&9997/10000
\end{array}\tag{2}$$
The inequalities are not fitted from observed record counts. Below we give a completely specified finite rational certificate for all small states, and an analytic inequality beyond the grid for all real $h$.

### Low intercepts

Use $H=128$, grid width $1/64$, scaling $M=10^6$, and let $k=\lceil64h\rceil$. For $h\le H$, define $V(h,r)=v_{k,r}/M$; for $h>H$, define $V(h,r)=1+\sqrt h$. Order the six columns by $\mathcal R$ as above. Include every grid row with $k/64\ge H_2(r)$; entries outside that domain are zero. For each included row let $h_k=k/64$ and use the allowed extensions in (1) at $h_k$. There is no legal extension in this relaxed process with $a>10$ (because $(3H+1)/2^{11}<1/4$). Assign a child the grid cell $j=\lceil64g\rceil$ when $g\le H$, otherwise use the upper enclosure $M+\lceil M\sqrt g\rceil$. Write $c_a$ for its decoded scaled value and zero when the exponent is disallowed.

The table is reproducibly specified without listing all 49,158 array slots: start all included entries at 900,000, then apply simultaneously
$$v_{k,r}\leftarrow\max\left(900000,\left\lceil\frac{1000}{953}\sum_{a=1}^{10}2^{-a}c_a\right\rceil\right).\tag{3}$$
The exact iteration settles at step 510. The checker then independently verifies the following obligations with integer and rational arithmetic:

1. All 48,906 included cells have $v_{k,r}\ge950000$. Each column is nondecreasing. For $l=\max((k-1)/64,H_2(r))$, $v_{k,r}/M\le1+\sqrt l$ (use the squared rational inequality when $v_{k,r}>M$).
2. At every included cell, all 350,238 allowed edges (16,512 to the high branch) are checked. With the independently reconstructed child value upper bounds $c_a$, verify $\sum w^a c_a\le\eta_w v_{k,r}$ for each of the three $(w,\eta_w)$ in (2).

Minimum and maximum included integers are 953377 and 12257196. The maximum squared-envelope ratio $(v/M-1)^2/l$ over values greater than $M$ is $117256477221009/118328125000000<1$. For $w=257/500$ and $103/200$, the largest exact low-state pressure ratios are respectively
$$\frac{8200199088457043957189}{8228726562500000000000}<\frac{997}{1000},\qquad
\frac{101084022133064667407}{101114592000000000000}<\frac{9997}{10000}.$$
Both maxima occur at $(k,r)=(321,2)$. The SHA-256 of the comma-joined scaled integer array (including missing entries) is `042bb49778d960f5fc9d933f27d5fdf3192d2741f77e14e621a296273e64ead0`. The candidate generator uses fixed-width integer NumPy operations (bounds on intermediates are far below the 64-bit limit); the verifier reconstructs modular residues by direct congruence, uses arbitrary-precision integers/Fractions and integer square roots, and checks every inequality. A future iteration failure or failed assertion does not certify anything.

To see why the grid verification covers all real $h$ in each cell: the allowed exponents at $h$ are a subset of those at $h_k$, and each actual child has intercept at most the one at $h_k$. The column monotonicity and the upper envelope at the join to the high branch make $V(\cdot,r')$ nondecreasing, so the computed child upper bounds cover the actual children. The cell potential on the right does not depend on where $h$ lies in the cell. This proves (2) throughout the low branch.

### High intercepts (unbounded)

For all $h>H$ use the already verified global bound $V(g,r')\le1+\sqrt g$. Allowing every positive exponent in (1), even when not legal, gives
$$\mathcal L_w V(h,r)\le\frac{w}{\sqrt2-w}\sqrt{3h+1}+\frac{w}{1-w}.$$
Put $b_w=9486/10000,9903/10000,9933/10000$ in the same order as in (2). These strictly exceed $\sqrt{3+1/H}\,w/(\sqrt2-w)$. Indeed set $l_2=1414213/10^6<\sqrt2$ and check $(b_w(l_2-w))^2>(3+1/H)w^2$. In each case $b_w<\eta_w$ and
$$H(\eta_w-b_w)^2>\left(\frac{w}{1-w}-\eta_w\right)^2,$$
with positive right-hand inner difference. Therefore for $h>H$,
$$b_w\sqrt h+\frac{w}{1-w}<\eta_w(1+\sqrt h)=\eta_w V(h,r).$$
This proves the high branch with no domain cutoff. The rational squares are checked in the same verifier. For $w=1/2$ the checker uses the equivalent bound with $2l_2-1$; the argument is identical. Thus the all-state certificate is valid on arbitrary intercepts, not just those occurring in the finite row controls.

## 3. Consequences for conditional survival and birth tail

Fix any strict record word of depth $n\ge3$ and state $(h,r)$. Among its descendant cylinder words at depth $n+k$, sum the relative weights $2^{-d}$ (where $d$ is additional duration). Repeated application of (2) and $V\ge19/20$ gives
$$\Pr(\text{record survives }k\text{ additional odd steps}\mid\text{given exact record cylinder})\le\min\left(1,\frac{20}{19}(953/1000)^k V(h,r)\right).\tag{4}$$
Here probability is conditional binary Haar measure, or the exact relative density in its periodic progression, NOT randomness of one fixed integer's future. Finite continuation cylinders are disjoint. This is an explicit all-duration survival bound with no finite lookahead budget; it may be weak if $h$ is large. It applies to the exact cylinder, not to an arbitrarily short subinterval or additional preselection of future digits.

Write $b_n(y)=H_n(y)-H_{n-1}(y)$ and let $Y_n=\{1,3,\ldots,2\cdot3^n-1\}$. Set
$$J_n=3^{-n}\sum_{y\in Y_n} b_n(y),\qquad M_n=3^{-n}\sum_{y\in Y_n:\,b_n(y)>0} b_n(y)V(H_n(y),y\bmod9).$$
For a strict record child of exponent $a$, the parent record prefix modulo $3^n$ is unique, and the intercept increment obeys $b_{n+1}\le (3/2^a)b_n$, because extending a best shorter parent competitor is a valid shorter child competitor. For each parent and exponent there is at most one displayed child (the congruence $2^a y\equiv3v+1\pmod{3^{n+1}}$ determines the row). Therefore by (2),
$$M_{n+1}\le(953/1000)M_n,\qquad J_n\le(20/19)M_n.\tag{5}$$
This improves the explicit exponential factor $0.964553$ of the source's $L^{3/2}$ contraction for the purpose of bounding $J_n$, using a **different, weighted** quantity. It does not assert that the old $L^{3/2}$ norm contracts at this rate, or that the resulting finite-depth upper estimate is always smaller than the old estimate.

Wang Proposition 3.2 proves for the mass $B_{n+1}$ of newly displayed labels that $B_{n+1}\le(227/200)J_{n+1}$. Consequently
$$\sum_{k>n} B_k\le C M_n,\quad C=\frac{227}{190}\frac{953}{47}=\frac{216331}{8930},\qquad n\ge3.\tag{6}$$
Using Wang's total energy limit $A_\infty=\log(4/3)+\Delta$ (where $\Delta$ is the nontrivial component energy), and $A_{n+1}-A_n\le B_{n+1}$, the computable correction
$$A_n-\log(4/3)+C M_n$$
is a nonincreasing upper bound converging to $\Delta$, since (5) controls its change and makes $M_n\to0$. This is a second, weighted-tail version of Wang's decreasing upper correction; the minimum with any other valid upper certificate also works. The limit's vanishing is still equivalent to the entire conjecture, not established by the faster tail bound. The high branch square roots can be enclosed rationally in evaluating a finite row.

## 4. A sublinear bound on permanent winners up to any height, and a 2-adic dimension bound

For a full strict record gap word $W$ let $s(W)$ denote its duration and $V(W)$ its state potential. At depth $n\ge3$ put $P_n(w)=\sum_W w^{s(W)}V(W)$ over all strict record words. Every prefix is a strict record, so the same proof by extensions gives $P_{n+1}(w)\le\eta_w P_n(w)$ for the two pressures $w>1/2$. All strict words are represented exactly by active rows on the full ternary period, so the finite $P_3$ can be computed exactly. The independent direct recursion gives
$$P_3(257/500)=6378903527919894110273/7812500000000000000000,$$
$$P_3(103/200)=26326158721981713483/32000000000000000000.$$
Consequently, including empty and depths one and two (bounded by the total weight of all gap words at those depths),
$$\sum_{n\ge0}\sum_{W:\,|W|=n\;\text{record}} w^{s(W)}\le 1+\frac{w}{1-w}+\left(\frac{w}{1-w}\right)^2+\frac{20P_3(w)}{19(1-\eta_w)}.\tag{7}$$
For $w=257/500$ the right side is below **290**; for $w=103/200$ it is below **2890** (exact rational comparisons).

**Counting positive integers, not only measuring cylinders.** Let $m\ge1$ and $x\in[1,2^m]$ be a positive odd permanent winner, i.e. strict at every odd depth. On its gap path take the unique prefix whose duration is $s<m$ but whose next gap makes the duration at least $m$. Such a prefix exists because gaps are positive. Given that prefix, all such continuations have the same first $m$ shortcut parities: follow the fixed prefix and then an odd step followed by as many zero parities as needed to reach $m$ (the parity at index $m$ is not prescribed). Each length-$m$ parity word determines a single residue modulo $2^m$, by the ordinary parity congruence bijection; thus at most one $x\in[1,2^m]$ is represented by this prefix. This handles even arbitrarily large final-gap overshoot, without assuming a fixed gap alphabet. As $w^m\le w^{s}$, (7) bounds the number of such distinct prefixes times $w^m$. We obtain the explicit bounds
$$\boxed{\#\{1\le x\le2^m:x\text{ permanent winner}\}\le\min\left(290(500/257)^m,\ 2890(200/103)^m\right).}\tag{8}$$
The same count in any interval of length $2^m$ holds by uniqueness of the length-$m$ parity residue. For general $X\ge1$, using $m=\lceil\log_2 X\rceil$ (or $m=1$ at $X=1$) gives a bound $O(X^{\log_2(200/103)})$, where the exponent is approximately $0.957355663$. This is a sparsity theorem about the necessary witnesses of extra components, not the set of all nonconvergent integers. In particular, a count being sublinear does not imply there are no such witnesses other than one.

The set of 2-adic inputs with an infinite gap itinerary all of whose prefixes are strict record words has Hausdorff dimension at most $d=\log_2(200/103)$ in the usual 2-adic metric. Cover by the depth-$n$ record cylinders, each of diameter $2^{-(s+1)}$. Their $d$-diameter sum is at most $(20/19)P_n(103/200)$, which tends to zero by (2), and the maximum diameter tends to zero since $s\ge n$. Thus even the $d$-dimensional Hausdorff measure is zero. This is the symbolic 2-adic record-survivor set; it is not the classical positive-integer orbit problem. A countable collection of exceptional ordinary integers is compatible with every measure or dimension bound here.

## 5. Reproducible independent finite controls

From repository root:

```sh
python3 collatz/checks/record-survival-certificate.py /tmp/record-survival-table.txt
c++ -O3 -std=c++17 collatz/checks/record-survival-observed.cpp -o /tmp/record-survival-observed
/tmp/record-survival-observed /tmp/record-survival-table.txt 14 > /tmp/record-survival-observed.rows
python3 collatz/checks/record-survival-observed-check.py /tmp/record-survival-observed.rows
```

NumPy is used for integer table construction only. The second implementation computes the exact full ternary row recursion, not the relaxed pressure graph, with the scale proved in Note 175p; it independently determines strict jumps and durations by their odd numerators, and aggregates each potential interval and weighted jump. It uses fixed-width unsigned arithmetic within the stated finite depths, with rational-square integer bounds on high-branch potentials. The final Python script uses arbitrary-precision fractions to verify the four contractions for the actual sums $P_n(1/2),M_n,P_n(257/500),P_n(103/200)$ over the 11 transitions from depth 3 through depth 14 (44 exact enclosing-interval inequalities). Exact depth-3 sums also give the constants in (8). At depths 3, 8, 14 the observed conditional record densities were respectively $0.421875$, $0.16934967041$, $0.0874475771561$, while weighted $M_n$ was approximately $0.244522625$, $0.156586607836$, $0.102120063089$. The observed rows include all 7,174,452 residue entries through depth 14. The decimal values are display only; all certificate and comparison inequalities are exact. The aggregate rows and both outputs are retained.

## 6. Remaining gap

By Wang's component theorem, any extra component has a permanent winner; an escaping component even has infinitely many. This gives a reason to control permanent winners rather than merely testing convergence for an arbitrary finite range. Here we bound their abundance, prove conditional survival decay for unrestricted record cylinders, and obtain an extra-energy upper sequence with an explicit birth-tail rate. We **do not** prove that an individual positive integer other than 1 fails some record comparison. In particular the cylinder-count and 2-adic dimension restrictions do not exclude an isolated positive integer, and the tail rate (5) controls new labels, not the eventual mass of old ones. Establishing that every old nontrivial candidate is lost, or constructing and verifying an actual counterexample, remains essential. No full proof, disproof or independent formal validation is claimed.
