# Sparse exact inverse screens at longer native horizons

2 January 2027 (Toronto) · [Sparse recursion](../checks/native-frontier.cpp) · [Independent certificate checker](../checks/native-frontier-verify.cpp) · [Results and digests](../checks/native-frontier-summary.txt) · [Log](../LOG.md)

**Result.** Extend the all-endpoint, no-extra-odd-depth inverse screen of [Note 175e](175e-directed-and-inverse-descent-cover.md) from 22 to 30 native shortcuts, without constructing the full table of cost-30 compositions. The 52,176 surviving binary classes at precision 22 lift to 13,357,056 classes at precision 30. Of these, 4,014,212 are removed by ordinary descent, 2,408,078 by a strictly better competing coefficient and 19,585 by an equal-coefficient, larger-intercept competitor (first encountered witness). The exact remaining count is **6,915,181**, or about 0.6440% of all residue classes modulo 2^30. Every exclusion is valid for the entire corresponding positive residue class above the previously used verified floor F=2^71. These are not tests of starts only below 2^30. Two algorithm variants agree byte-for-byte; a separate checker verifies all newly excluded prefix cylinders and samples absence in the remaining classes. No claim of convergence for those remaining classes.

The mathematical additions are a floor-aware pointwise slope certificate, an exact budgeted inverse recurrence with a fixed short lookup, and a first-new-meeting restriction to the other immediate predecessor branch. The last restriction preserves completeness even with a fixed allowance of extra odd departures, so is potentially useful for the mixed ternary projection of 175f–i.

## 1. Floor-aware comparison with arbitrary native clock

Write the shortcut map as T(x)=x/2 (even), T(x)=(3x+1)/2 (odd). At native clock s write

$$
x= T^s(M)=\frac{3^q M+C}{2^s},\qquad
\beta=C/3^q=\frac13\sum_{j\text{ odd departure clock}<s}\frac{2^j}{3^{q_j}},
$$

where q_j counts the odd departures strictly before clock j, and q=q_s. On a prefix for which all earlier native homogeneous coefficients 3^{q_j}/2^j are at least one, each summand (including the factor 1/3) is at most 1/3. Hence beta <= q/3 <= s/3. This also holds at the first clock with subunit native coefficient. At that clock the coefficient is at most 1-2^(-s), so actual descent follows if M>s 2^s/3:

$$
x\le (1-2^{-s})(M+\beta)<M.
$$

Given a competing reverse word of k positive-gap odd departures, total elapsed cost t and intercept P, the odd source is

$$
y=\frac{2^t x-P}{3^k}=\rho(M+\beta)-P/3^k,
\qquad \rho=2^{t-s}3^{q-k}.
$$

For k<=q the legal congruence 2^t x = P (mod 3^k) is stable across the full native binary cylinder of precision s. As proved in 175e, integrality implies every reverse step is legal, positive and odd; the last forward gap may be a partial halving run. If rho<1, its integer numerator over 2^s is at most 2^s-1, so the same floor inequality implies y<M, independently of P. Equality rho=1 implies exactly k=q and t=s by unique prime factorization, and y<M iff P>C. For k=0 an all-even competing history has source 2^t x>=x, so the ordinary test suffices.

Thus for any finite H and any M>H 2^H/3, these screens through H are valid without a distinct-product premise. In particular they apply to M>F through all implemented clocks H<=35 (indeed the inequality holds at H=66). For a given M one can allow H to increase with M as long as the inequality holds; no numerical cap on a hypothetical counterexample is required by the lemma. No assertion that the screens cover all such M follows. For k>q, the slope denominator has additional factors of 3, and the strict-gap bound above must instead be adjusted (cf. 175f); the present experiment does not use those histories.

For a fixed k<=q the exact integer cost cap is

$$
B=\left\lfloor\log_2\left\lfloor\frac{2^s}{3^{q-k}}\right\rfloor\right\rfloor
$$

if the inner floor is positive. Skip B<k. A minimum-cost legal word suffices: any strictly lower coefficient immediately certifies descent, and if the minimum is on the equality boundary, maximize P among words tying that cost. This is a certificate criterion, not an assertion that every possible actual smaller-source comparison (including slope >1) is detected.

## 2. Sparse bounded-cost inverse dynamic program

For target residue r mod 3^k and cost cap B, let A(k,r,B) be the pair (t,P) of smallest total cost t<=B and largest intercept P among that cost, or failure if no word exists. The empty word is (0,0). For k>0, r divisible by 3 or B<k implies failure. Otherwise the last gap e must be odd if r=2 mod 3, even if r=1 mod 3. Enumerate these e in [1,B-k+1]. The preceding target residue is

$$
r'= (2^e r-1)/3\pmod {3^{k-1}}.
$$

This computation is independent of the representative r. The child is A(k-1,r',B-e); a successful pair (t',P') yields (e+t',3P'+2^{t'}). For fixed e, the lexicographic objective (smallest t, then greatest P) is preserved by this composition. Induction on k proves that choosing the best of these answers is exact. During iteration the cap may be reduced to an incumbent cost, **including** ties. A success at any cap is the global optimum independent of larger caps. Failure at cap B implies failure at every smaller cap.

Precompute all nonempty positive-gap compositions of total cost <=B0=22, storing only the optimum per (k,r). There are 2^22-1=4,194,303 words, 889,179 stored rows. The residue recursion is the same as in 175e. If a row exists, it gives the globally optimal pair, since a better or tied cost would also be <=B0. If no row exists and B<=B0, fail. Otherwise recurse using the preceding formula. Successful pairs and largest failed caps may be memoized; limiting the cache does not affect completeness.

This replaces a new full 2^H composition table with the fixed 2^B0 table and a short branching search per query. Without memoization, internal reverse prefixes before reaching cap <=B0 have total cost <B-B0; the number of possible positive-gap compositions of these costs is O(2^(B-B0)), with at most B outgoing e choices per node. Hence a crude query bound for B>B0 is O(B 2^(B-B0)) reverse branches, plus fixed-table access, not a global overall running-time claim. The number of surviving source cylinders can itself grow exponentially. Arbitrary-precision arithmetic would be needed to take these formulas beyond the explicit program limits.

Minimum-cost inverse recurrences are not new: see [Paper 127](https://rstation.ai/problems/collatz/papers/127) and the inverse-cost recurrence of [Growth constants for Collatz iteration, v1](https://hexagonmath.org/2612.10637v1). The objective here includes the exact largest-intercept tie and the application to the native all-endpoint cylinder search of 175d–e. [Paper 139/v2](https://rstation.ai/problems/collatz/papers/139/v2) addresses a different critical balanced-word family; its reported horizon is not the same as all-residue coverage here.

## 3. The new-meeting branch lemma

Suppose the native endpoint x=T(z) comes from predecessor z, and prior screens at z were complete. A competing word starting at y<M and reaching x has last inverse gap e.

* If z was odd, x=(3z+1)/2. A candidate with e=1 would pass through z immediately before x. Deleting its last odd departure and shortcut would give an already-disallowed meeting at z. This takes (s,q;k,t) to (s-1,q-1;k-1,t-1), preserving both rho and k-q. If k=1 it reduces to the ordinary k=0 test. Since x=2 mod 3, the remaining possible gaps are e=3,5,7,... .
* If z was even, x=z/2. A candidate with e>=2 passes through 2x=z; shorten the last gap by one to obtain a prior meeting. This takes (s,q;k,t) to (s-1,q;k,t-1), again preserving rho and k-q. The only possible new gap is e=1, and this is legal only for x=2 mod 3.

Thus a strict smaller-source comparison that first passes the screen cannot arrive through the native predecessor. This is an immediate-path identity, including partial runs and even endpoints. For the fixed shallow screen, parent completeness implies that restricting the first inverse gap as stated loses no successes at a surviving node: the earlier affine comparison has precisely the same source function and coefficient, including equality and its intercept order. If the first native subunit slope occurs, ordinary descent handles it directly. For a parent not previously screened, use the unrestricted search.

The argument also holds for a fixed allowed extra depth R (k-q<=R), on source cylinders where all relevant inverse congruences and comparisons are known: the deleted segment preserves k-q and rho. Any actual first meeting with a smaller source, with no gain requirement, also has to use the other branch, provided all previous actual smaller-source meetings are ruled out. This is a structural restriction, not a proof that the other branch contains such a source.

The implementation uses the restricted first branch only, with unrestricted recursive child queries. At H=30 it reduces recursive calls from 1,074,078,083 to 337,117,029 and loop counts inside the unrestricted recursion from 839,225,519 to 105,564,713 (restricted top-level gaps are not included in the latter counter); the full witness stream is unchanged.

## 4. Exact run and independent checks

For the 175e control file, all 52,176 surviving residues agree exactly with a new full traversal at H=22. Unlike 175e, this traversal records the first exclusion at any endpoint rather than prioritizing ordinary descent throughout the entire horizon, so exclusion labels need not match at precision 22. At H=30 start directly from the original survivor list and lift the next binary digit; at each clock the two lift choices have current endpoint representatives x and x+3^q. Process all surviving children; the counts below are at the indicated clock, not projected to 30.

| Clock | Live binary classes | First ordinary | First strict inverse | First equal-slope inverse |
|---:|---:|---:|---:|---:|
|22|52,176|—|—|—|
|23|97,978|4,828|1,523|23|
|24|172,868|21,764|1,293|31|
|25|322,021|0|23,585|130|
|26|602,780|32,257|8,837|168|
|27|1,061,510|136,497|7,360|193|
|28|1,976,972|0|145,469|579|
|29|3,699,761|197,622|55,804|757|
|30|6,915,181|0|481,906|2,435|

Double every previous live count before subtracting the three new columns. Weight each removed prefix at clock s by 2^(30-s) to obtain the quoted precision-30 counts. Inverse witnesses account for 2,427,663 exclusions besides this first-witness ordinary column (some of these could also have a later ordinary witness; no marginal comparison to an ordinary-only H30 sieve is asserted).

Verification:

* Run the unrestricted and other-branch variants separately, both with B0=22. They emit 8,038,242 byte-identical rows at H30, SHA-256 091b845c01c011c7292632cb528e186652b49c98b0fa25764e4bc040b7d0b701.
* At H22, using B0=14 (16,383 input words, 5,424 stored rows), both variants also emit byte-identical streams to the unrestricted B0=22 run. H22 survivor sets agree with 175e exactly (symmetric difference zero).
* Separate C++ verifier reconstructs each new inverse gap word from (k,t,P) by valuations; replays the actual positive odd inverse steps on M=F+r, checks the symbolic affine identity and the strict/equal-slope comparison, and checks all earlier native gains. Congruence stability and the slope lemma in §1 extend each certificate to every positive M>F in its source cylinder. Every root and its prefix-free partition of descendant leaves are verified by interval arithmetic in reversed digit order: 52,176 roots, 392,968 ordinary prefixes, 725,777 strict inverse prefixes, 4,316 equal-slope prefixes, 6,915,181 survivors. Total positive inverse transitions replayed: 2,143,881.
* Separately, the verifier exhaustively enumerates all legal reverse gaps within the cost cap for every s=23,...,30 and eligible k at 97 hash-selected surviving residues. 284,708 recursion nodes, 776 completed words, no smaller source. This is an absence **sample**, not an independent exhaustive absence proof on every survivor; exact absence classification relies on the complete recurrence and its implementation. No Lean executable was available for formal checking.

Run from collatz/checks in the repository with GCC or Clang supporting 128-bit integer types and assertions enabled (the output streams are generated locally, not stored in the repository):

```sh
g++ -O3 -std=c++17 directed-inverse-control.cpp -o old
./old > baseline.out
g++ -O3 -std=c++17 native-frontier.cpp -o nf
g++ -O3 -std=c++17 -DUNRESTRICTED_BRANCH native-frontier.cpp -o nfu
./nf 30 22 baseline.out > frontier.out 2> frontier.summary
./nfu 30 22 baseline.out > full.out 2> full.summary
cmp frontier.out full.out
sha256sum frontier.out
g++ -O3 -std=c++17 native-frontier-verify.cpp -o verify
./verify 30 baseline.out frontier.out
# Smaller-table consistency control
g++ -O3 -std=c++17 -DBASE_COST=14 native-frontier.cpp -o nf14
./nf14 22 2 > frontier22-small.out
./nfu 22 2 > frontier22-full.out
cmp frontier22-small.out frontier22-full.out
```

See the prior note for the baseline's own independent certificate replay. The large files are regenerated deterministically. The finite old baseline, exact arithmetic lemmas and new witnesses together yield a conditional exclusion of a least counterexample on the listed cylinders, with the verified floor as premise.

## 5. Remaining problem

At H=30 even the full shallow inverse screen leaves millions of classes. Moreover the all-odd formal native prefix still passes at every horizon: its compatible source is the 2-adic integer -1, not a positive integer (175d). A decreasing fraction of binary classes does not show that their infinite intersection has no positive integer. The extra-depth inverse problem of 175f–i is not eliminated by extending the native horizon. The branch lemma offers a reduction for that work, but not a bound on all relevant extra depths. The arithmetic remains conditional on the floor for the reported counts and is not Lean certified. Classical Collatz remains unresolved.
