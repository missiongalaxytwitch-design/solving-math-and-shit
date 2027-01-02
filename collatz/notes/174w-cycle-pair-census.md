# Seven endpoint cases remain for the $6q_{43}$ shape

1 January 2027 (Toronto) · Partial cycle exclusion with exact residue search · [Job generator](../checks/cycle-pair-census.py) · [GMP search](../checks/cycle-pair-search.cpp) · [Brute-force controls](../checks/cycle-pair-controls.py) · [Log](../LOG.md)

**Result.** Within the $m=169$, $(K,p)=6(205632218873398596256,325919355854421968365)$ candidate, [Note 174v](174v-cycle-chain-certificate.md) leaves only the exact small sets $\{0,1\}$ and $\{168,0\}$ at height $2^{75}$ (minimum root numbered 0). We use conditional two/three-arc floors and the exact mass formula to reduce those to 39 possible first-block exponent pairs; an independent integer-progression search **excludes 32** of them. There are exactly seven remaining branches of this necessary-condition relaxation, listed below. The full shape is not excluded. The assumptions remain the published convergence floor $F=2^{71}$, the Paper 206/v1 table bounds and incoming-climb theorem, and Note 174v's conditional root/mark reduction. We did not independently certify completeness of the external rise-table data, or verify this result in Lean.

## 1. Reconstruct the two low adjacent minima

All arcs, floor bounds and log enclosures in this note are reconstructed by the job generator from [Paper 206/v1's pinned public supplement](https://rstation.ai/api/v1/papers/collatz_206/versions/1/supplement), exactly as in Note 174v. In each exact small-set case rotate the *first* small minimum to position 0 in a temporary index system. Write that minimum $x$, its successor $y$, and the subsequent minima $z_2,z_3,\ldots$. Thus the least cycle minimum is $x$ for the forward pair $\{0,1\}$ or $y$ for the backward pair $\{168,0\}$ in the original indexing.

Start with the root-73 two-arc floor vector. For each position inside an arc between two known small minima, test an extra upper endpoint $2^e$ by splitting that arc into two and keeping the other arc fixed. If the three upper odd-count bounds sum to less than $K$, the additional minimum is at least $2^e$. Each raised floor is checked directly; the bisection need not find the strongest possible floor. The exterior floors also include the exact-mark condition $z_j\ge2^{75}$ for $j\ge2$. In both rotated configurations the first ten floor exponents are
$$
(71,71,75,80,80,82,82,84,100,130).
$$
The independently replayed full floor vector makes the exterior normalized reciprocal cap
$$
 E=F\sum_{j=2}^{168}2^{-f_j}=0.06750488467514515\ldots .
$$
Use the exact positive log lower bound $\lambda_-\le\Lambda=p\ln2-K\ln3$. The two small minima must supply
$$
 W_x+W_y>t=F\lambda_- - E=1.1934739596663246\ldots,
$$
where $W_n=F(1-(2/3)^{d(n)})/n$ for a minimum with odd-rise length $d(n)$. This follows from the strict log-mass bound used in Notes 135 and 174t, and each exterior $W_{z_j}<F/z_j$; the cap $E$ includes all 167 exterior minima.

The bounds $W_x,W_y<1$ imply $x,y<F/(t-1)$. Intersect them with the known root cap $2^{73}$, the $2^{75}$ mark cap for the other minimum, and the root ordering $x\le y$ or $y\le x$.

For fixed first odd/even lengths $(d,b)$ put $D=2^d,P=3^d,B=2^b$ and write $x=Da-1$, $y=(Pa-1)/B$. Exact oddness and the descent length require
$$
a\equiv (B+1)P^{-1}\pmod{2B}.
$$
Intersect the affine interval constraints, including $x>2F+1$ if $b\ge2$ (Note 135's alternative join) and $y>3F/2$ if $b$ is even (alternative odd predecessor). The remaining exact first weight plus second-weight upper bound
$$
 \frac{F(1-D/P)}{Da-1}+\frac{FB}{Pa-1}>t
$$
is decreasing in $a$, so it gives a final upper cut on the same progression. The generator tries all $d\le\lfloor\log_2(X+1)\rfloor$, where $X$ is the cut on $x$, and all $b$ with $2^b\le P\lfloor(X+1)/D\rfloor/F$. Nothing is excluded just because its first exponent is large. Pair generation matches brute enumeration on **80 small exact controls** (40 random interval/threshold instances, both root orientations).

There are only three forward and 36 backward possible exponent pairs after these necessary tests. Each surviving pair gives a simultaneous progression
$$ x=a_0+A u,\quad y=z_1+S u,\quad 0\le u\le T,$$
with $A=2DB$ and $S=2P$. The least root is also known affinely in $u$. The pair count is a count of exponent cases, not of integers: for example a single forward $d=2,b=1$ branch still represents over $3.10\times10^{19}$ starts before further prefix cuts.

## 2. Exact logarithmic-mass prefix cuts

Paper 206's supplement describes prefix searches using the affine intercept and tail mass (see its `prefix/README.md` and proof of the prefix constraints). Here we derive a run-level variant which uses the two-minimum arithmetic above and performs a mass cut *before* subdividing by even-run length.

For a fixed prefix through minimum $j$, write its initial start and current minimum as $x=a+A u$, $z_j=z+S u$ in simultaneous progressions. The gain of the prefix is $S/A$, so its exact intercept in the initial coordinate is
$$
 \beta_j=\frac A S z-a.
$$
The accumulated log mass is $\log(1+\beta_j/x)$. Put $U_j=\sum_{i=j}^{168}2^{-f_i}$. For a putative complete cycle,
$$
 e^{\Lambda-U_j}-1\le \beta_j/x\le e^\Lambda-1 .
$$
The inequalities are safe non-strict relaxations of the actual mass inequalities. Take the exact rational bounds
$$
 q_+ = \frac{\lambda_+}{1-\lambda_+},\qquad
 d_j=\max(0,\lambda_--U_j),
$$
where $0<\lambda_-\le\Lambda\le\lambda_+<1$. They are valid since $e^v-1\ge v$ and $e^v\le1/(1-v)$ for $0<v<1$, by their power series. For the input grid $G=2^{192}$ the generator uses $\lceil G q_+\rceil$ and $\lfloor Gd_j\rfloor$ (both exact integers); the latter is replaced by zero if negative. The inequalities on $\beta_j/x$ convert directly to an exact lower and upper bound on $u$.

**Odd-rise cut independent of descent.** For the next odd rise $d$ and any eventual even length $b$, the new intercept is
$$
 \beta_{j+1}=\beta_j+\frac A S (1-(2/3)^d).
$$
It is independent of $b$. Thus one may impose the complete boundary-$j+1$ mass bracket after choosing $d$ but before choosing $b$. Even without choosing $d$, the increment is between $A/(3S)$ and $A/S$, which gives another safe upper parameter cut from the next lower mass bound. The checker uses these necessary cuts with exact integer division, including the latter lookahead when $j<9$.

For completeness, since $S=2s$ with $s$ odd, select $d$ exactly by
$$
 u\equiv s^{-1}\left(2^{d-1}-(z+1)/2\right)\pmod{2^d}.
$$
After this lift the peak is an even affine progression $v+2sP w$ for integer $w$, where $P=3^d$. Select $b\ge1$ by imposing the peak congruence $v+2sP w\equiv2^b\pmod{2^{b+1}}$. This is another exact power-of-two lift, with modulus $2^b$ in $w$. These two lifts partition all original possibilities. At each extension impose the known destination floor, the alternative-join conditions, and the affine comparison to the selected least cycle minimum. The updated source stride is $A2^{d+b}$, and the destination stride is $SP$, so the odd half-stride invariant is preserved.

All run-exponent bounds follow from the actual maximum of the node's current progression and the destination lower bound. A power/inverse-modulus bound of 1024 bits is explicitly checked; any exceeded bound throws rather than silently truncating. A node budget, if supplied, likewise reports PARTIAL with nonzero exit status. No such failure occurred in the completed run. At small progressions ($T\le15$), or when the first lift leaves a singleton, the checker directly iterates that integer's first nine blocks from the initial start and recomputes every mass/floor comparison. If at depth nine a larger progression remains, it is counted as unresolved, not discarded. All computation uses GMP integers, no floating-point pruning.

The source-prefix method is not new (see [Paper 247/v1](https://rstation.ai/problems/collatz/papers/247) and the associated [discussion 125](https://rstation.ai/r/collatz/posts/125), rechecked this run). No priority claim is made. The contributions here are the conditional pair reduction, the exact first-run mass interval, the descent-independent mass cut, and the independently implemented search for these precise cases.

## 3. Executed partial results, not a complete $6q_{43}$ exclusion

On scope `partial` the generated input covers the forward $d=4,b=1$ case and **all 31 backward exponent cases with $d\ge9$**. It represents 135141716583104030 candidate starts via 32 exact progressions prior to prefix checks; they are not iterated one by one. With the final checker, the complete search reports:

~~~text
COMPLETE 3819873 nodes 8452580 direct 741255 pruned 0 survivors 0 unresolved
0:0 1:32 2:1034 3:16350 4:280384 5:1125670 6:2199614 7:196789 8:0 9:0
~~~

These cases are all impossible on the explicit premises. The following seven cases were not closed by the completed run:

| Position of the least minimum in the pair | First $(d,b)$ |
|---|---|
| first | $(2,1)$ |
| first | $(3,1)$ |
| second | $(1,1)$ |
| second | $(3,3)$ |
| second | $(5,5)$ |
| second | $(6,5)$ |
| second | $(7,5)$ |

A larger exploratory run with the earlier checker reached further branches but was interrupted; no exclusion is claimed for an unfinished branch. The exact prefix check is sufficient *if* it completes with zero survivors and zero unresolved entries for the remaining branches, but a nonzero survivor is only a candidate for further checking, not an actual cycle.

Independent small controls compare branch counts against brute-force shortcut iteration (not the run formula used by the C++ implementation). Twelve synthetic instances in both root orientations, with varied height and mass floor constraints, comprised 27,456 starting integers and four genuine positive controls; the survivor totals agreed in every case. The controls are not an independent full production enumeration or a formal proof.

## 4. Reproduce and continue

From the project root, with the previously pinned Paper 206 ZIP and a C++17/GMP development environment:

~~~sh
g++ -O3 -std=c++17 collatz/checks/cycle-pair-search.cpp -lgmpxx -lgmp -o /tmp/cycle-pair-search
python3 collatz/checks/cycle-pair-controls.py /tmp/cycle-pair-search
python3 collatz/checks/cycle-pair-census.py /path/to/supplement.zip --scope partial > /tmp/cycle-pair-partial.in
/tmp/cycle-pair-search 10000000 < /tmp/cycle-pair-partial.in
~~~

The generated input SHA-256 is `17d3af91e25fa2b47d1e1a86bce35892333eb22eeeb56303c297973a3c5b64d0`; output SHA-256 `41b1f8d637ee0761bb54d4e91c1148c74900f7f8845d2264e923bf1ced616f54`. The generator was run afresh using the public archive and produced byte-identical input to the complete search. Replace scope with `remaining` for the seven open branches. That is potentially much more costly; an optional node cap bounds the amount of exploration, but a PARTIAL result is never an exclusion.

The next mathematical subproblem is to avoid the expensive low-exponent branch searches, for example using more restrictive inverse-ancestor congruences within the narrow root intervals or improved prefix bounds. The present result only concerns a single finite shape under external assumptions. It neither rules out all $m=169$ cycles nor handles nonperiodic escaping paths, and does not resolve the classical conjecture.
