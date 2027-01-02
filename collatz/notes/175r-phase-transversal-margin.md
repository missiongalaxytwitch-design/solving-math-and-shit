# Note 175r — Synchronous phase packing and forward-only margin certificates

2027-01-02. The pressure estimate of [Note 175q](175q-record-pressure-certificate.md) bounds the number of permanent winners by controlling whole symbolic cylinders. This increment uses a genuinely different property: strict records at the same depth have distinct actual endpoints. Extending the previous occupation argument to **arbitrary synchronously injective odd-clock sets** (not necessarily forward closed, not necessarily disjoint rays) yields a sharper height-count exponent, a uniform tail estimate for all permanent labels, and a direct forward-observation upper certificate for their residual mass. It does not establish that the mass is zero.

Primary comparison: Yakun Wang, [*Optimal Inverse Histories and Component Energies for the Collatz Map*, v1, 27 December 2026](https://hexagonmath.org/2612.09500v1), §§2.2–2.3 and 4–6, especially Lemma 2.2 and Propositions 2.3, 5.1, 5.2. Current v1 PDF checked. The exact stabilization, existence of permanent winners, and component-energy identity are Wang's results; [formal verification index](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/optimal-histories/verification.md). Our starting occupation idea is prior in this project (Notes 170a–c, 174o, 174y and 175b). Unlike those forward-closed/single-segment versions, the recursion below applies to all phase representatives, even if none of their next vertices belongs to the chosen set. Related source search also returned the December inverse-history and Plasma work; no priority claim for general parity counting or phase equivalence. The optional high-floor calculation takes the published verification through $2^{71}$ from [Bařina, *Improved verification limit for the convergence of the Collatz conjecture*, J. Supercomput. 81 (2025), DOI 10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0); that large computation is not reproduced here. No independent Lean replay of either source or this new argument.

## 1. Odd-clock packing without forward closure

Let $T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$ (the shortcut map), and $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odds. Write $S_k(x)$ for the cumulative division cost of the first $k$ odd steps. A set $A$ of positive odds is *synchronously injective through depth $d$* if $U^d$ is injective on $A$ (including $d=0$). It is then injective at all earlier depths. Call $A$ a phase transversal if this holds for every $d$. There is no forward-closure requirement: in particular $U^k A$ is itself a phase transversal, or is synchronously injective through $d-k$ in the finite-budget case. These immediate facts replace the forward invariance needed for earlier single-set occupation recursions.

Here is the useful exact translated-height lemma, valid even on paths with repetition:

$$\boxed{x\le2^m,\ S_k(x)\ge m\quad\Longrightarrow\quad U^k(x)\le3^k,\qquad m,k\ge1.}\tag{1}$$

To prove it let $j$ be the number of odd input parities among the first $m$ shortcut steps. The negative translate $x-2^m\le0$ shares these bits, and its orbit remains nonpositive under the integer extension of $T$. Affine subtraction gives $T^m x-T^m(x-2^m)=3^j$, hence $T^m x\le3^j$. The assumption on $S_k$ implies $j\le k$. If $j=k$, only the remaining halvings of the last gap are needed to reach $U^k x$, so the bound is immediate. If $j<k$, strip any remaining even factors to reach the next odd (at most $T^m x$). Since $U(v)+1\le(3/2)(v+1)$, the remaining $k-j$ odd steps give at most $(3/2)^{k-j}(3^j+1)-1\le3^k$; use $3^j+1\le2\cdot3^j$ and $2^{k-j}\ge2$. The initial odd input ensures $j\ge1$, although this algebra does not need that extra fact.

If instead $S_k(x)<m$, the first $m$ shortcut input bits include at least $k+1$ ones, since the odd endpoint $U^k(x)$ occurs before $m$. The parity-word bijection modulo $2^m$ (affine subtraction and induction on bits) bounds the count of these exceptional odd starts through $2^m$ by
$$D_m(k)=\sum_{b\ge k}\binom{m-1}{b}.\tag{2}$$
For $k=0$ take $D_m(0)=2^{m-1}$, so the recurrence below remains valid without (1) for that case.

Define $k_l=\max\{k\ge0:3^k\le2^l\}$, and let $N_m$ be an upper array for the number of members $x\le2^m$ in **any** phase transversal. The low-image part of (1) maps into another such set with height $2^l$, injectively; the exceptional part is (2). Thus valid recursively optimized choices are
$$N_0=1,\qquad N_m=\min\left(2^{m-1},\ \min_{0\le l<m}\{N_l+D_m(k_l)\}\right).\tag{3}$$
The recursion uses a universal bound on the image set, not an assertion that a particular chosen set contains the images. The corresponding finite-depth array $N_m(d)$ has the same form, retaining only choices $k_l\le d$ and replacing $N_l$ by $N_l(d-k_l)$. Taking just $l=m-1$ at each step, the all-depth bound using that choice is already valid for any set injective through
$$K_m=\sum_{l=0}^{m-1}k_l\le\frac{m(m-1)}{2\log_2 3}.\tag{4}$$
This finite-budget statement follows by induction on $m$, including when the chosen origins or propagated endpoints belong to entirely different finite paths.

### Explicit and entropy-sharp upper envelopes

Put $p=\log_3 2$, $\theta=H_2(p)= -p\log_2 p-(1-p)\log_2(1-p)\approx0.9499555272$. For $l=m-1$, $k_l=\lfloor p(m-1)\rfloor$. Take the rational tilt $t=94/55$ and $\alpha=94/149<p$ as in Note 175b. Then
$$D_m(k_l)\le t^{-k_l}(1+t)^{m-1}\le t\left((1+t)t^{-\alpha}\right)^{m-1}.$$
With $B_*=2^{19/20}$, the exact integer comparisons $3^{94}<2^{149}$, $149^{2980}<2^{2831}94^{1880}55^{1100}$, and $102^{20}<2^{19}55^{20}$ show respectively $\alpha<p$, $(1+t)t^{-\alpha}<B_*$, and $2+t<2B_*$. Inducting in (3) gives the simple **uniform envelope**
$$\boxed{N_m\le2\cdot2^{19m/20}.}\tag{5}$$
One can also retain the square-root improvement at the limiting entropy exponent, without an explicit numerical constant: $D_m(k_{m-1})=O(2^{\theta m}/\sqrt{m+1})$. Indeed for large $m$ the ratio of successive binomial coefficients in this upper tail is uniformly below 1 because $p>1/2$. Its first coefficient is bounded by the usual Stirling estimate $O(2^{(m-1)H_2(k/(m-1))}/\sqrt m)$, where $H_2(k/(m-1))=H_2(p)+O(1/m)$ since $k$ differs from $p(m-1)$ by less than one. Summing the recursion over $m$ retains $O(2^{\theta m}/\sqrt{m+1})$ (exponential domination of earlier scales). Consequently the height counting bound is
$$\boxed{\#(A\cap[1,X])=O\left(X^\theta/\sqrt{1+\log X}\right)\quad\text{uniformly over all phase transversals}.}\tag{6}$$
The explicit rationally certified envelope (5) is used for numerical tails below, not an unspecified Stirling constant. Neither (5) nor (6) is asserted for arbitrary translated intervals of length $X$ at much greater heights; that is a different property of the pressure bound in Note 175q.

## 2. Apply to all permanent labels and to finite record candidates

For a strict depth-$n$ record at a given endpoint $y$, write $2^s y=3^n x+C$, $H_n(y)=C/2^s$. If two positive odd starts won the same row at the same depth, then $2^{-s}x=2^{-s'}x'$; their odd parts agree, so $x=x'$. This is the uniqueness in Wang Lemma 2.2. For the entire set of depth-$n$ strict winners (including nondisplayed lifts), $U^n$ is therefore injective. In particular the set of permanent winners, including 1, is a phase transversal. So is the set consisting of one arbitrary representative of each equivalence class $x\sim z$ iff $U^k x=U^k z$ for some common $k$. This includes all phase minima across all escaping components and the cyclic phases of all periodic components. We do not assume that any phase minimum is a permanent winner. Thus (5)–(6) improve the earlier height exponent $0.957355663$ for permanent labels and also bound phase representatives without requiring them to win any intercept test. They do not show that the set of permanent labels is finite. By (4), the same height bounds already hold for finite record candidates of depth $n\ge K_m$ and starts through $2^m$. The explicit fixed-$l$ table, for example, gives $(m,K_m)=(16,68),(32,297),(64,1240),(71,1533),(128,5064)$. Smaller finite budgets can use the full array $N_m(d)$ rather than this sufficient budget.

### Tail of permanent label mass, independent of new-label birth estimates

Wang Proposition 2.3 gives $0\le f(x)\le\ell(x)=\log(1+1/(3x))\le1/(3x)$ for the eventual share of any start; Proposition 5.1 says $f(x)>0$ exactly for permanent winners. Summation by parts on dyadic shells of a phase transversal, starting with zero members below the tail cutoff, and (5) show for integer $M\ge0$,
$$\sum_{x>2^M} f(x)\le\frac{2}{3}\sum_{m>M}2^{-m/20}=\frac{2r}{3(1-r)}2^{-M/20}<19\,2^{-M/20},\quad r=2^{-1/20}.$$
Here $r<57/59$ follows from $2\cdot57^{20}>59^{20}$. For arbitrary $X\ge1$ use the previous dyadic cutoff and $19\cdot2^{1/20}<20$ (exact twentieth power test), obtaining
$$\boxed{\sum_{x>X} f(x)<20X^{-1/20}.}\tag{7}$$
In particular, using the source's component energy identity (Proposition 5.2), an escaping component with least odd member $u$ has energy $F_D\ge\ell(u)>1/(3u+1)$; a nontrivial cycle with least **cycle** member $u$ has $L_C\ge\ell(u)>1/(3u+1)$. In either case the component contains a permanent winner at some
$$x\le[20(3u+1)]^{20}.\tag{8}$$
Otherwise all its limiting shares would be in the tail (7), smaller than $1/(3u+1)$, a contradiction. This is a very large, but effective, polynomial detection bound for a witness of any component of those types meeting the stated height (for the periodic case $u$ is on the cycle, not an arbitrary incoming tree vertex). It needs no unknown stabilization horizon or global birth estimate. It is not a proof that such a component exists or that its witness is below the verified convergence floor.

## 3. Sharper numerical certificate using the published floor (explicitly conditional)

Assume all positive integers through $F=2^{71}$ reach 1, as reported by Bařina's published computation (the endpoint $2^{71}$ itself is trivial). Every member and every future state of a nontrivial permanent label's component is then greater than $F$. Restrict phase transversals to such components. The above recursion starts with zero counts for dyadic heights at most $F$. It can be sharpened by necessary parity-prefix floors: if $x\le X$ and a $t$-bit prefix has $j$ ones, its affine numerator's additive term is at most $2^{t-j}(3^j-2^j)$ (put the $j$ one positions as late as possible). So a prefix cannot occur on a failing path if
$$X3^j+2^{t-j}(3^j-2^j)\le F2^t.$$
Use the ordinary two-branch binomial DP over $(t,j)$, deleting impossible prefixes and keeping the initial bit odd. These overcounts substitute for the exceptional binomial tails (2). The dyadic checker computes that refinement through $m=199$, and uses the ordinary binomial count beyond. Together with (5), it gives upper logarithmic mass $0.162185897938$ above $2^{71}$ for **all** phase-representative sets (upper decimal rounded up), not just a single injective ray.

A finer grid distinguishes odd unit starts from all odd starts. For a chosen clock $k\le768$, every starting member of a failing component has
$$\exp E_k(x)=\prod_{i<k}(1+1/(3U^i x))\le(1+1/(3F))^k\le C=1+2^{-61}.$$
The last bound follows from $(1+u)^k\le1/(1-ku)$ for $ku<1$ by the binomial/geometric comparison and the stated cutoff. There is no no-repeat hypothesis here. For a grid height $X$, if $S_k(x)\ge h$ then the image is an odd unit at most $Y=\lceil C3^k X/2^h\rceil$. Images from a transversal remain a transversal, whether or not it was forward closed. So at the next grid point at least $Y$ (strictly below $X$), use the previous **unit** bound for the low images of either an all-odd or unit collection.

For the high part $S_k<h$, let $a$ count the necessary $h$-bit parity classes with at least $k+1$ ones, by the ordinary binomial tail or the prefix-floor filter. In $(F,X]$, write $X-F=2^h q+b$, $0\le b<2^h$. There are at most $q a+\min(a,\lceil b/2\rceil)$ such odd origins. For unit origins replace $q$ by $q-\lfloor q/3\rfloor$ and multiply the last minimum by $(q+1-\lfloor(q+1)/3\rfloor)-(q-\lfloor q/3\rfloor)$, because repetitions of a binary class cycle among residues modulo 3. This is the same elementary interval count as Notes 170b–c, now applied recursively to the image unit *phase transversal*. Also cap both counts at the dyadic upper bound just proved. On a grid of 64 subdivisions in each octave, try $h$ from $\max(2,m-7-4)$ to $m+1$, and up to thirteen $k$ values just below $h/\log_2 3$ that ensure $C3^k<2^h$. For the first ten octaves the exact prefix-floor filter is used at each actual height $X$ and trial length $h$; otherwise use the ordinary binomial tail. Select the minimum of all certified smaller-grid recurrences and the trivial count. Integrate each upper count staircase against $dt/(3t^2)$ up through $2^{768}$, then use the analytic bound $(2/3)(483/500)^{769}/(1-483/500)$ for the entire remaining integral (since $483/500>2^{-1/20}$). No unseen heights are dropped.

The exact grid gives the following rational ceilings of the upper logarithmic mass past the indicated cutoff. Every value is an upward rounding to $10^{-12}$, not a fitted numerical estimate. These bounds apply to every phase transversal in failing components, including nondisplayed permanent winners and phase minima.

| Cutoff | Unit-only | All odd |
|---:|---:|---:|
| $2^{71}$ | 0.074160741221 | 0.094065242800 |
| $2^{72}$ | 0.074044955851 | 0.093904861698 |
| $2^{80}$ | 0.060624115547 | 0.076434985020 |
| $2^{128}$ | 0.009592398157 | 0.012122435141 |
| $2^{256}$ | 0.000084481886 | 0.000107041785 |
| $2^{512}$ | 0.000000008641 | 0.000000010949 |

In particular, because the nontrivial permanent-label set is such a transversal and $f(x)\le\ell(x)$, the published floor and Wang's component-energy identity imply the **global bound $\Delta<0.094066$**. This is not the total energy including the fixed point. The bound concerns simultaneous shares of all extra components, not the already studied selection of one phase-closed ray per component. The exact grid count used 44,609 points and 7,533,333 candidate transitions; each selected recurrence and integral ceiling is checked using integer/Fraction arithmetic. This upper bound is positive and cannot settle the problem. The unconditional version (7) and the detection bound (8) do not use the published floor.

## 4. Forward-only upper margin algorithm (no full inverse table)

For finite observed histories from any collection of positive odd starts, put $P_n(x)=\exp E_n(x)=2^{S_n(x)}U^n(x)/(3^n x)$. It is an exact positive rational. At an endpoint $y$ of a checked candidate's path of length $n$, take the maximum $p_{<n}(y)$ of all **observed** energy factors reaching $y$ at strictly shorter lengths, including the empty factor 1. Also take the maximum among observed paths of length exactly $n$. The following tests use only verified forward transitions:

* If a same-length observed factor is strictly larger than $P_n(x)$, or a strictly shorter factor is at least $P_n(x)$, then $x$ is not a strict record at $n$ and can be discarded from permanent candidates forever. Same-length ties from distinct starts are impossible by the odd-part identity.
* Otherwise the eventual mass $f(x)$ is at most $\log(P_n(x)/p_{<n}(y))$, since the true maximum of shorter histories is at least this observed one. It is also at most $\ell(x)$, so keep the running minimum of all observed upper factors, starting at $1+1/(3x)$ and setting it to 1 on a loss.

This gives for every checked positive odd $x>1$ a rational upper factor $R^{obs}_x\ge\exp f(x)$, nonincreasing as more observations are included. In a layer-by-layer implementation sort/group the new endpoint rows at each odd clock $n$; the old maximum stored at each endpoint is always strictly shorter. Only after the current comparisons are complete, update that stored maximum. This avoids a same-depth row incorrectly acting as a shorter competitor. Retain even losers' forward paths as possible useful competitors of other starts; their own upper factor can never increase. For a finite horizon, this is just a grouped forward calculation, not an exhaustive inverse optimization.

For exhaustive observation of all positive odd seeds and all finite times by increasing rectangles (or any dovetail covering each finite path), each fixed upper factor eventually equals $\exp f(x)$. For a nonpermanent label, some finite losing competitor is attained by the exact history maximum, so that observation eventually discards it. For a permanent label, Wang's Proposition 5.1 gives a finite depth at which its score equals the limiting one, and an actual shorter history attains the competing maximum there (Lemma 2.2). Eventually that finite comparison is observed; the running minimum is then exact. Even without the exact stabilization conclusion, the existence of finite row maxima and monotone convergence of the scores would prove convergence of these upper factors. There is **no known uniform observation time** for the equality across a bounded set.

For any height cutoff $X$, an upper bound for the total extra energy is therefore
$$\boxed{\Delta\le\sum_{1<x\le X\,\mathrm{odd}}\log R^{obs}_x+20X^{-1/20}.}\tag{9}$$
Use the sharper rational grid tail at matching cutoffs when relying on the published floor: for example at $X=2^{128}$ the tail is at most $0.012122435141$. In case $X\ge F$ any known converging start contributes zero. For symbolic implementation logs may be enclosed by alternating Taylor bounds for $\log(1+t)$ with $0\le t\le1/(3x)$, taking error tending to zero, or left as exact logarithms of rational numbers. As the observation expands and the cutoff tends to infinity (dovetail over all earlier cutoffs), the running minimum of these valid upper bounds tends to $\Delta$. This is a label-margin method using forward path intersections and a **static phase-transversal tail**, different from the inverse-table correction from births in Note 175q and the ray-energy graph upper in Note 174y. It can certify loss of a prospective permanent label without waiting for that label's own convergence, but it does not certify a positive limiting mass by finite non-loss.

## 5. Independent finite controls and reproduction

Run from repository root:

```sh
python3 collatz/checks/phase-transversal-packing.py
python3 collatz/checks/phase-transversal-grid.py 768 7
python3 collatz/checks/phase-margin-forward.py
```

The first checker performs exact tests of (1) on 43,133 qualifying odd-clock prefixes, 50 floor-prefix count controls via actual binary residues, and 364 finite-injectivity split comparisons on independently assembled sets with unique depth-$d$ images, including 63 non-forward-closed collections. It compares the height arrays with the rational envelope and computes the exact sufficient-budget table. The grid checker enumerates 720 mixed binary/ternary interval tests and 63 arbitrary-height prefix-filter comparisons, then verifies all selected grid transitions and the analytic tail. The grid requires the supplied floor hypothesis; none of these finite controls simulates a known failing component.

The forward-label checker separately compares grouped maximum calculations against literal observed histories and against exact full ternary-row recursion at 630 cases each. Four complete finite controls are as follows (first all-loss moment can precede the last first arrival at 1). Each early loss is certified by the stated same-depth or shorter energy comparison, not by silently labeling a bounded survivor a failure.

| Checked odd starts through | Competing seeds through | All nontrivial labels discarded by odd depth | Last arrival among checked starts | Discarded strictly before own arrival |
|---:|---:|---:|---:|---:|
|511|511|40|52|241 of 255|
|4095|4095|68|87|2018 of 2047|
|4095|8191|68|87|2018 of 2047|
|32767|32767|81|113|16344 of 16383|

For the largest finite example the causes were 11,496 strict same-depth comparisons and 4,887 shorter-history comparisons. The greatest observed lead over arrival at 1 was 100 odd steps (start 31419). This illustrates a real difference between losing a record and already reaching 1; it is not evidence that any such start fails convergence. Decimal logs in the forward checker are for display only, not used in the comparisons. All outputs retained. The checks establish exact arithmetic and agreement on their stated finite scopes, not formal verification or independent peer review of the proofs.

## 6. Obstruction that remains

The phase-transversal argument sharply restricts both the abundance of permanent winners and their total possible high-label mass, even for multiple components and arbitrarily large starts. The forward margin index gives a distinct way to reduce that positive upper bound without computing full inverse tables. It still does not exclude an individual permanent winner other than 1. At every fixed positive cutoff unknown labels may appear beyond it; at every finite horizon a surviving label may later lose or remain permanent. A theorem forcing the extra-energy limit to vanish, or a complete independently verified failing orbit, is still required. No claim of resolution.
