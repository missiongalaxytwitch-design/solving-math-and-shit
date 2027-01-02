# Independent replay of the rise-chain arithmetic at $m=169$

1 January 2027 (Toronto) · Conditional cycle exclusions; independent exact-arithmetic replay · [Checker](../checks/cycle-chain-certificate.py) · [Log](../LOG.md)

**Result.** The missing numerical premise of [Note 174u](174u-cycle-window-and-arc.md) is verified from the published Paper 206/v1 rise tables: independently computed, outward-rounded $S_{160}(80)/K_{41}=1.053586580680369\ldots$ with integer upper bound $81855372275073529812$. Consequently the Note 174u all-mask argument excludes $(m,K,p)=(169,q_{41})$ given the source rise-table certificates, convergence floor, and incoming-climb lemma. The same independently implemented chain with a deliberately loose incoming cap excludes $m=169$ with $d q_{43}$ for **$d=7,8,9,10$**, and reproduces the reported exclusion for $q_{45}$ in [Discussion 125](https://rstation.ai/r/collatz/posts/125). For $6q_{43}$ it reduces the exact small set at height $75$ to precisely two possible adjacent pairs. The other six $q_{43}$ multiples are **not** excluded in full here. This is a finite shape result, neither a proof of Collatz nor an independently verified minimum-number-of-minima theorem.

## 1. Recover and pin the public evidence

[Paper 206, version 1](https://rstation.ai/problems/collatz/papers/206/v1) supplies the data via its public [supplement download](https://rstation.ai/api/v1/papers/collatz_206/versions/1/supplement). The download contains a nested tarball and manifest. We read the numeric JSON files and hit lists, not the source executables. Digests of the actual inputs:

| Input | SHA-256 |
|---|---|
| outer ZIP | `97af0fac94cb52c6e45a99025963ee9e68e61404e46b391d5744b6fff8475fae` |
| `supplement/bundle.tar.gz` | `f59de4bee8249b9c98e3e1a95e33bcbc64029b9e15e85e82432da8aa5e90e1fd` |
| `chain/T_V_tables.json` | `01f9a0c8ce02fbe549da1a94d31218d30b7430a16a794fbfe5410e47cfb85d4f` |
| `chain/T_V_cycle_only_rows.json` | `8674c0a4fee49c47e5b95c62796b7fce88c383a03c6ee294d332a443ba82cbec` |

The two latter digests agree with the archived manifest. There are 500 universal rows, 8 cycle-only rows, and 507 distinct $(r,N)$ after taking the tighter bound at the one overlap. All windows are at most 7; the largest table height is below $2^{34}$. At least one cycle-only row is essential to our particular successful chain: the same calculation with universal rows alone gives $S_{160}/K_{41}=6.648844815511122\ldots$. Thus this is not a proof using the universal rows alone.

Independently of the chain, replayed every entry in eight archived `join/expected/hits_B*_ge*.txt` files. For each entry, simulate its first $r$ odd/even blocks one shortcut step at a time, check the exact odd score, oddness, height, threshold, and within-file uniqueness, then simulate until reaching $n\le 2^{71}$. The seven cycle-only positive-hit lists have respectively 57, 12, 14, 62, 39, 192, and 6 occurrences for $(r,N)=(5,82),(5,140),(5,229),(5,240),(5,370),(6,136),(7,80)$. All 382 listed occurrences passed. The extra $(5,72)$ list contributed 57 more, giving 439 total occurrences (not necessarily distinct across files). The maximum replay was 3044 shortcut steps.

**Limits:** the hit replay establishes convergence of the listed starts given the published verification floor; it does not establish that the lists exhaust all high-score starts. The $(7,131)$ cycle-only row has a reported zero-hit enumeration; that enumeration is not replayed. We have not independently rebuilt the universal-row proofs or the completeness certificates for the cycle-only lists, and do not treat the checksums alone as proofs of the numeric bounds. In particular, these are explicitly external premises shared by all results below. The supplement's `proofs/PROOFS.md` was read for the chain and incoming-cap proofs (items 1 and 2.1, T6–T8); the latter invokes the Bugeaud–Laurent theorem, which we have not reproved. The supplementary material corrects the linear form to use $-1/n'$ rather than $-n'$.

## 2. Directed rounding independent of the source code

Write $F=2^{71}$, $\delta=\log_2 3$, and $X_i=\log_2(n_i+1)$ for cyclic local minima $n_i$ of the shortcut map. As in Paper 206 Theorem 3.1, for a window of $r$ blocks whose first minimum has $X_i\le y$, use
$$
 X_{i+r}\le y+(\delta-1)B_r(N)-r+e_r/F,\qquad N\ge\lceil y\rceil,
$$
where $B_r(N)$ is the source upper bound on the total odd count starting below $2^N$ and $e_r\ge 2((4/3)^r-1)/\ln 2$. This uses the convergence floor $n_i>F$ and $X_i\le N\Rightarrow n_i<2^N$. Cycle-only rows are legitimate only for a hypothetical nontrivial cycle. The one-step candidate is $X_{i+1}\le\delta X_i$, with odd-rise length $\kappa_i\le X_i$.

Use the positive power series for $\ln((u+1)/(u-1))$ with 120 terms and its geometric tail upper bound to enclose $\ln 2,\ln 3$ exactly. Set $U=2^{160}$ and take the ceiling of $U$ times the upper enclosure of $\delta$, giving
$$ D_U=2316425289912052156459349012948135070413798762148.$$
The integer error coefficients for $r=2,\ldots,7$ are $(3,4,7,10,14,19)$, derived from the same rational lower enclosure of $\ln2$. These are safe, including the slightly smaller coefficient 3 at $r=2$.

Given integer start exponent $b$, construct integer $y_0=bU$. At step $t>0$, the one-step candidate is $\lceil D_U y_{t-1}/U\rceil$. For $2\le r\le\min(t,7)$, read the **suffix minimum** over all certified table heights at least $\lceil y_{t-r}/U\rceil$ (omit an empty suffix). If that minimum is $B$, the candidate is exactly
$$y_{t-r}+(D_U-U)B-rU+\lceil e_r U/F\rceil.$$
Take the minimum of the candidates; every candidate bounds $UX_t$ inductively. Thus $Y_t=y_t/U$ bounds $X_t$, and $P_j(b)=\sum_{t<j}Y_t(b)$ bounds the first $j$ rises. No floating-point number is used in the computation or in decisions; printed decimals are only for readability.

For $b=80$ and $j=160$:
$$
 P_{160}(80)\le81855372275073529812
 <\frac32(77692117359936589403).
$$
The winning windows use 71 distinct table rows. This matches the approximate ratio reported in [Paper 247](https://rstation.ai/problems/collatz/papers/247), §7, without executing its chain or marked-set program. Note 174u's bound applies to **every** surviving mark set. In brief, with $H=2^{80}$ and $F\Lambda>8.0384$, its disjoint-pair mass test implies that the high gaps sum to at most 161 and no gap exceeds 159. Its chain tail shift and convex concentration of gap lengths bound total odd count by
$$
169(160\cdot 2^{40}+2^{30})
+P_{160}(80)\left[(79/50)^{-1}+(79/50)^{-158}+169(79/50)^{-160}\right].
$$
Using the independently replayed $P_{160}$, this is less than $0.667210 K_{41}$, contradicting the shape. The checker reproduces the exact comparisons. This discharges (A) in Note 174u, **on the explicit external premises**, with no C29/C30 marked-subset enumeration or extra $B_5(126)$ row.

## 3. A reciprocal-floor bootstrap with a deliberately loose incoming cap

For all of the candidates here, $p+1<2^{76}$. The Paper 206 Lemma 4.2 incoming-climb cap is obtained from
$$ C_3(A,p)=\frac{72A}{(\ln3)^3} B^2,\qquad
 B=\max\left(\ln(p/A+1/\ln3)+\ln\ln3+0.4,10\ln3,10\right),$$
with $A=c\ln2$ when the destination minimum is less than $2^c$. For every $c\ge71$ one has $A>1$, $\ln3>1$, $\ln2<0.7$, $\ln\ln3<1$, and hence $B<70$ (indeed the first term is less than $76(0.7)+1+0.4$). Thus $C_3<72\cdot c\cdot 70^2<355000c$. This upper envelope is much looser than the actual theorem, but needs no floating-point logarithms or optimized cap tables.

For an $L$-block arc starting at a minimum below $2^b$ and ending below $2^c$, the number of odd steps is at most
$$ A(L;b,c)=P_{L-1}(b)+\min(Y_{L-1}(b),355000c).$$
This partitions the blocks exactly, so an arc sum less than $K$ contradicts the proposed collection of endpoint bounds. In particular, at the minimum root $n_0$ of a cycle with $m=169$, start from the strict inequality
$$ 0<\Lambda=p\ln2-K\ln3<\sum_{i=0}^{168}1/n_i\le169/n_0.$$
Use rational $\lambda_-=p\ln2_{\rm lo}-K\ln3_{\rm hi}>0$ and choose the least integer $b$ with $2^b\ge169/\lambda_-$. Then $n_0<2^b$. If $A(169;b,b)<K$, the shape is excluded immediately. Otherwise for each position $1\le j<169$, find a floor exponent $f_j\ge71$ by testing
$$ A(j;b,f_j)+A(169-j;f_j,b)<K. $$
For $f_j=71$ the floor instead comes directly from $F$. For any other chosen $f_j$, that strict inequality proves $n_j\ge2^{f_j}$. The checker caps its search at 256, keeps older floors, and verifies the final strict inequality, so nothing depends on the bisection being complete. Set $f_0=71$. If all minima are at least $n_0\ge2^r$, we would have
$$ \Lambda<\sum_{j=0}^{168}2^{-\max(r,f_j)}.$$
Whenever this rational sum is at most $\lambda_-$, it follows that $n_0<2^r$. Replace $b$ by $r<b$ and repeat. A root cap $b\le71$ is impossible by the convergence floor. This uses only upper bounds on logarithmic heights, not assumptions about the observed shape of trajectories. In particular, floors certified at an earlier, larger $b$ remain valid at a smaller $b$.

The exact root-cap histories are given below. Here the pair defining $q_{43}$ is $(205632218873398596256,325919355854421968365)$ and $q_{45}$ is $(31150961018190238869556,49373105075258054570781)$. Multiples multiply **both** coordinates.

| Shape, $m=169$ | Root exponent history | Outcome with this method |
|---|---|---|
| $q_{45}$ | $89\to82$ | capped single arc $<K$ |
| $q_{43}$ | $81\to77$ | stalls |
| $2q_{43}$ | $80\to76$ | stalls |
| $3q_{43}$ | $80\to75$ | stalls |
| $4q_{43}$ | $79\to74\to73$ | stalls |
| $5q_{43}$ | $79\to74\to73$ | stalls |
| $6q_{43}$ | $79\to73$ | stalls; further restriction below |
| $7q_{43}$ | $78\to72\to71$ | violates floor |
| $8q_{43}$ | $78\to72\to71$ | violates floor |
| $9q_{43}$ | $78\to72\to71$ | violates floor |
| $10q_{43}$ | $78\to71$ | violates floor |

Paper 247 §9 lists the $q_{43}$ multiples as candidates and discusses $q_{45}$; Discussion 125 reported closure of $q_{45}$. We make no claim of priority or exhaustive knowledge of subsequent independent work. The calculations above are an independently written, directly reproducible alternative using the pinned earlier table data.

### Further restriction for $6q_{43}$

The root exponent reaches 73. The two-arc floor vector has $f_j\ge75$ for all $j\notin\{0,1,168\}$. Define the **exact** small set by $n_j<2^{75}$. It must contain 0, can contain only either or both neighbors of 0, and cannot equal $\{0\}$: using $f_j$ and raising all other floors to 75 gives
$$ F\sum 1/n_j\le 1.192504884676 <F\lambda_-=1.260978844341\ldots .$$
It also cannot contain both neighbors, since
$$ A(1;73,75)+A(167;75,75)+A(1;75,73)<0.663590 K<K.$$
The only possibilities left are $\{0,1\}$ and $\{0,168\}$. The present cap does not exclude these two patterns. This is a precise next subproblem rather than a reason to declare the shape impossible.

## 4. Reproduce; what remains open

Download the pinned public Paper 206/v1 supplement ZIP, without extracting or executing anything, and run from the project root:
```sh
python3 collatz/checks/cycle-chain-certificate.py /path/to/supplement.zip
```
The code reads the pinned tables and hit lists from the archive using the Python standard library. It performs exact rational or integer comparisons, verifies checksums, and asserts the reported outcomes. Independently executed successfully on this run. Its results are conditional on the external convergence floor from [Bařina’s published verification](https://doi.org/10.1007/s11227-025-07337-0), the source table bounds (especially the complete cycle-only enumeration), and the incoming-climb theorem. The prior Note 174t pair bound and Note 174u tail implication are used for the $q_{41}$ closure; the root bootstrap itself uses only the elementary reciprocal bound and source arcs. No priority, full independent verification, or Lean certification is asserted.

Next: attack the two remaining adjacent-pair patterns for $6q_{43}$ with exact congruence constraints and stronger floor-aware masses, and pursue the smaller multiples separately. For the classical conjecture one must still handle every other admissible cycle shape *and* rule out all divergent nonperiodic orbits. Neither finite shape exclusions nor this numerical replay address that universal quantifier.
