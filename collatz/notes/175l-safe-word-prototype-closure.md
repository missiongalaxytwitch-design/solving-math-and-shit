# Exact prototype closure for arbitrarily long safe shortcut words

2 January 2027 (Toronto) · [Indexed shadow candidates](../checks/safe-prototype-candidates.py) · [Bounded-state exact lower/upper reachability](../checks/safe-prototype-reach.py) · [Independent literal closure](../checks/safe-prototype-reach-check.py) · [Record replay and independent enumeration](../checks/safe-prototype-record-check.py) · [Forward endpoint controls](../checks/safe-prototype-controls.py) · [59 witness pairs](../checks/safe-prototype-witnesses.txt) · [Results](../checks/safe-prototype-summary.txt) · [Log](../LOG.md)

**Result.** Extend [Note 175k](175k-all-odd-prototype-frontier.md) substantially beyond the all-odd native prefix. A *safe* word of odd-departure gaps has letters in {1,2}, starts with one, and has no consecutive twos. Allow its last gap to be a partial halving run terminating at an even shortcut endpoint. If a positive odd M>1 agrees with 1 modulo 3^L, then through **every** endpoint of an arbitrarily long safe native prefix, any smaller odd source requires more than q+L odd departures, where q is the native odd count at that endpoint. The statement has no size floor, no bound on the rival's halving cost, and no restriction on native length. It holds with prototype zero as well. Moreover at all such endpoints, any smaller source of arbitrary odd depth needs total even cost B satisfying

$$
2^{B-b}\ge(3/2)^L\frac{M+1}{M+5},
$$

where b is the native even count. Thus the *extra* even reserve grows with ternary agreement even when the native word itself contains arbitrarily many evens.

More generally, give an exact finite classification of all nonnegative prototypes m<=8191 for this entire family of safe native words. A simple cone overapproximation initially leaves 5,893 potentially active prototypes; a matched-word reachability calculation settles all 353 queried discrepancy/offset pairs by exact lower and upper certificates, obtaining **3,879 protected prototypes** (1,534 ternary units) and 4,313 admitting an explicit smaller-source certificate on some safe-word cylinder. All 32,764 retained records are constructive and independently replayed on two positive lifts. Relative to the preceding all-odd catalogue, 347 previously protected prototypes are now active on a safe word; the obstruction at prototype one persists.

**Relation to prior work.** We use and reproduce the matched-depth comparison cone of [Paper 1/v3](https://rstation.ai/problems/collatz/papers/1), Lemmas 1 and 3 and Theorem 2. That paper's Theorem 6 already establishes the zero-prototype depth statement for safe *accelerated* words, and its shifted-anchor result uses m=6 with a size threshold. [Paper 65/v1](https://rstation.ai/problems/collatz/papers/65) gives related two-shadow and unlimited-depth even-cost bounds for another repeated word. [Paper 148/v1](https://rstation.ai/problems/collatz/papers/148/v1) develops finite cone checks for unrestricted reference valuations. The present work specializes to the safe-word language, extends zero to unit prototype one without a size threshold, permits even last endpoints, gives actual-source prototype reduction, and uses a high-boundary completion argument to decide the relevant low discrepancy states for *all finite safe words*. No priority claim on the comparison cone, inverse shadow method, or zero-prototype obstruction.

## 1. Matched-depth cone, including partial terminal gaps

Use T(x)=x/2 when even and (3x+1)/2 when odd. At an endpoint x=T^s(M), split the first s shortcuts of the odd M into q positive gaps (each starts at an odd departure, includes the subsequent even departures, and may have a final partial gap). Write s=q+b with b the native even count. Suppose the gap word is safe. The empty word at s=0 is allowed separately. For a native or alternative gap e, inverse action on the target is I_e(x)=(2^e x-1)/3, whenever it gives a positive odd integer. All earlier intermediate endpoints are odd; a terminal x may be even. Legality is a ternary congruence with the required parity of e and does not require x odd.

Reversing the native and alternative words together, put y=A x+c with A=2^delta, where delta is the elapsed halving-cost discrepancy. The reversed safe word is a concatenation of blocks (1) and (2,1), since the forward word starts at one and has no consecutive twos. At a block boundary the following exact cone holds:

$$
\delta\ge0,\qquad 0\le c\le5(A-1),\qquad
\delta=0\Rightarrow c=0,\qquad\delta>0\Rightarrow c\text{ is odd},\qquad
\delta=1\Rightarrow c=1.\tag{1}
$$

Here is a reproduction of the primary comparison proof in the shortcut convention. Start at (delta,c)=(0,0). For one native inverse exponent u and rival exponent v, the update is

$$
\delta'=\delta+v-u,\qquad
c'=(2^{\delta'}+2^v c-1)/3.\tag{2}
$$

For a block (1) and v>=1, delta'>=0 and c'>=0. The upper bound follows from 4*2^delta'+5*2^v>=14 after substituting c<=5(A-1). For block (2,1), let V=v_1+v_2>=2. Nonnegative discrepancy holds at each of its two steps: if delta>=1 this is immediate; if delta=0, c=0, so the first rival inverse exponent is even and at least two (same target as the reference). The total update is

$$
\delta'=\delta+V-3,\qquad c'=(2^V c+5\cdot2^{\delta'}-2^{v_2}-3)/9.
$$

Again c'>=0 by the individual steps. For V>=3, the upper cone follows since 5*2^V+2^v_2+3>=45. For V=2 the estimate exceeds 5(2^delta'-1) by at most 20/9; the integer c' is congruent to 5(2^delta'-1) modulo four, giving the same bound. At each new state parity gives odd c for positive discrepancy and the cone forces c=0 at zero.

The last part of (1) follows by induction: for a block (1) ending at delta'=1, either delta=1,v=1 preserves c=1 or delta=0,v=2 has the wrong parity at the shared target. For a (2,1) block the possibilities for (delta,V) are (0,4),(1,3),(2,2). The first would require v_1=v_2=2, but the second exponent has the wrong parity after the common inverse of exponent two. The second gives 11/9 or 13/9, not integral. In the third, c'=(4c+5)/9 with odd 1<=c<=15. Integrality forces c=1, so c'=1. All arguments apply if the initial terminal endpoint is even.

The matched-depth ancestor is thus M itself or A M+c with A>=2 and c odd positive. Shallow depths k<=q cannot yield a smaller source either: apply the same cone to the reversed suffix of length k (possibly with a final unpaired two, whose last step preserves nonnegative discrepancy and offset by the parity argument above). Its observed odd ancestor is >=M, since every nonempty native prefix has b<=floor(q/2), hence 3^q/2^(q+b)>1 and positive intercept. This is true also at a partial final gap. A zero-odd history starts at least as high as the endpoint. For the empty native word the matched state is M.

## 2. Nonnegative integer prototypes and the actual-source inequality

Let M>m>=0, M=m mod 3^L. Consider any smaller rival with q+ell odds, 1<=ell<=L, first reverse the final q odd departures. By (1) the intermediate state is A M+c. Reverse ell more gaps, total cost E. Simultaneously reverse these gaps from Z=A m+c. At each partial depth i the difference of the actual and shadow states is A 2^{E_i}(M-m)/3^i. It is integral, and even for i>=1. Z is nonnegative; if zero, no first inverse is integral for an actual multiple of three, so no rival. If Z>0, an integral inverse of a positive integer gives a positive odd integer (the endpoint before the first inverse may be even). Thus after ell inverses the shadow is an ordinary positive odd J. With z=(M-m)/3^ell>0,

$$ y=A2^E z+J,\qquad
y-M=(A2^E-3^\ell)z+J-m.\tag{3} $$

Write rho=A2^E/3^ell and g=A2^E-3^ell. The nonempty inverse word has a strictly negative affine constant, so J<rho(m+c/A). If rho<1, then J<m+5. If rho>1, the actual comparison y<M forces J<m, and g<m-J since z>=1. Equality rho=1 is impossible (ell>=1). In particular, **all actual smaller sources project to positive odd J<m+5, even without a gain premise**. For g<0 any sufficiently large positive z makes (3) negative; for g>0 check z<=floor((m-J-1)/g). This is an exact finite size bound, not a claim that gain alone governs all comparisons.

For m=0, the usual cone proof applies: if A=1,c=0 the initial shadow is zero; if A>=2, rho<1 is necessary and J<5, so J=1 or3. The odd orbit of one is constant; of three it is 3,5,1,1,... . A target Z=c different from one can only be five from J=3 in one odd step of exponent one; then rho>=2*2/3>1. If Z=1, any forward first arrival from J=1 or3, including laps, has inverse coefficient >=1 and cannot give rho<1. Thus no comparison.

For m=1, A=1 implies Z=1; rho>=1 cannot give y<M, and rho<1 would force J<1. If A>=2 then rho>=1 is also impossible because J>=1; for rho<1, J<6, so J=1,3,5. The target Z=A+c>=3 is odd and cannot be one. The only possible target on these odd orbits is five from three in a single exponent-one step, with rho>=4/3. This proves the unit-prototype barrier without any finite search or minimum source-size premise. The same argument applies at every safe prefix including partial even endpoints, with L arbitrary.

## 3. Complete finite candidate enumeration for m in a verified range

For a prototype m, provided all finite odd seeds J<m+5 have verified forward paths to one, enumerate their actual shortcut prefixes with ell>=1 odd departures and cost E. Include even endpoints, since when A=1 an even prototype m can arise although the actual matched ancestor is odd. For each prefix ending at Z, try A=2^delta with A2^E<3^ell+m (necessary from (3) for g>=0, automatic for g<0). Set c=Z-A m. Keep those satisfying (1) and either g<0 or g<m-J. No additional cost or native horizon cap is introduced.

After the seed reaches the shortcut cycle 1,2, stop at phase one once 2^E-3^ell>=m and 2^{E+1}-3^{ell+1}>=m. On both cycle phases each additional two-shortcut lap multiplies the 2 term by four and the 3 term by three, so both differences remain >=m forever. Since (4/3)^n grows without bound, such a stop is guaranteed after the verified arrival at one. Every possible A>=1 then fails the necessary source budget. This terminal certificate is exact.

For all m<=P, instead loop once over J<=P+4 and each prefix, with P in the stopping and A cap. For A=1 use m=Z. For A=2 use c=1. For A>=4, only integers m with

$$ (Z-5(A-1))/A\le m\le (Z-1)/A $$

need be tried, and c must be odd. This interval has width less than five: a finite, fast trajectory index. It produces a **necessary** record universe until the native matched-word pair (delta,c) is decided. Unlike Note 175k, these records don't fix an individual native word; they ask whether *some* safe word can realize the pair.

## 4. Complete low-state reachability with an unbounded native word

The discrepancy/offset state (delta,c) at complete reverse block boundaries is governed by (2). From (0,0) a block (1) chooses any rival v>=1; block (2,1) chooses v_1,v_2>=1. Require at each intermediate step nonnegative integer discrepancy, integer offset with the correct parity and nonnegative value, and enforce (1) at complete blocks. These are necessary conditions. They are also sufficient for a path from (0,0): every reference word formed by such blocks, read forward, is safe and is realized on an exact binary cylinder of positive odd starts with terminal odd endpoint. Each inverse step then has an integral, positive odd rival (its value is 2^delta times the true native predecessor plus the computed offset). Induct to the full inverse word. Thus a lower reachable state has an explicit matched-word witness. Partial last even endpoints do not enlarge the necessary state set; sufficiency can be witnessed at odd endpoints.

Let the discrepancy cap be D. Exhaust all paths staying at complete block states delta<=D, starting from (0,0); this gives a finite lower reachable set. It may miss paths that rise above D and return. To obtain a *rigorous upper* set, note that the only complete block decreasing discrepancy is the block (2,1) with rival (1,1), and it decreases delta by exactly one. Any actual path entering delta<=D from above must enter at delta=D from a cone state at delta=D+1 through precisely this block. Enumerate **all** such feasible incoming states, including those not known to be reachable globally. Seed the finite upper closure with them and (0,0). A path with a low end state either never exceeded D or has a last entry from above, after which it stays within the cap. Hence every actual state with delta<=D belongs to the upper set, no matter how large the earlier discrepancy was. This is a finite *boundary completion* proof, not an assumption about the effectiveness of a depth cutoff.

The complete block transitions are finite under a cap since their final discrepancy bounds the rival total cost V. The intermediate discrepancy of (2,1) is at most its final discrepancy (second rival exponent >=1), so our enumeration misses no legal interior step. If a queried state is in the lower set it occurs; if outside the upper set it never occurs; states in the difference are unresolved unless a larger cap or sharper invariant settles them.

For the P8191 candidate universe, all queried delta<=9. Already D=9 settles **every** queried pair: 353 distinct pairs, 59 in the lower closure and 294 absent from the upper closure; zero ambiguous. Lower has 547 states, upper 905, incoming boundary 284; formula transition edge counts 692 and 961 respectively. Independent literal-block implementation chooses native representative target five for (1), thirteen for (2,1), and evaluates the actual inverse integers instead of (2); legality depends only on the target mod 3 or 9. It reproduces all three finite sets byte-for-byte. Caps 11,13,15 give the same conclusions on all queries. We do not claim lower=upper for every state in the cap, or an unconditional finite algorithm settling every possible prototype beyond the checked universe.

## 5. Exact classification and constructive witness lifts

The P8191 seed check visits 242,424 shortcut prefixes from 4,098 positive odd J<=8195 and stops at the certified cycle phases; longest 165. 57,292 deduplicated cone records, 2,299 prototypes already excluded by the cone alone. Independent literal per-prototype enumeration of all candidates through P511 agrees row-for-row on 6,631 records.

Intersect the records with the 59 reachable discrepancy/offset pairs. Every possible survivor of the upper test is also lower reachable. All retained records have g<0 (the necessity filter included g>0 without assuming positive gain). Thus each is sufficient for some safe native word as follows. Take the explicit matched-word witness W,B for (delta,c), with common odd count q and costs S,S+delta. Its affine identity is b_mid=A M+c. Let M=m+3^ell z with z>0 and the exact binary residue for W, including an odd terminal endpoint. CRT always permits choosing z large enough that g z+J-m<0. Put y=J+A2^E z. Its first E actual shortcut bits match J's; they reach A M+c with ell odd departures, then B reaches the native endpoint with q more. The result is a genuine smaller positive odd source. If a g>0 row had survived reachability, its bounded z constraint and binary cylinder would need further checking; none did in the reported range.

| Prototype range | Complete cone records | Distinct matched pairs | Exact active prototypes | Exact protected prototypes |
|---|---:|---:|---:|---:|
| 0–8191 | 57,292 | 353 queried; 59 reachable | 4,313 | 3,879 |

There are 32,764 retained rows; 1,534 protected prototypes are ternary units. A protected prototype has no actual smaller rival at any safe endpoint within agreement depth; an active prototype has a witness on at least one safe-word cylinder, not necessarily on every safe word. Independent algebra and forward verification checks all 59 witnesses, then all 32,764 retained records on two positive CRT lifts each: 717,053 shadow shortcuts, 1,610,046 lifted shortcut transitions, maximum selected witness native odd depth 18, extra depth 79, magnitude 132 bits. Exact absence at the other pairs follows from the finite boundary completion lemma and checked upper graph, in addition to the finite candidate enumeration.

Relative to Note 175k (4,226 protected prototypes in this same range for the all-odd family), 347 more prototypes become active with safe words. Concrete example: m=45 was protected for all-odd native prefixes. Take ell=6, J=31, E=8, A=2,c=1. The shadow path 31,47,71,107,161,121,91 has gaps (1,1,1,1,2,2). W=(1,2,1) and B=(1,1,3) from M and 2M+1, respectively, meet. Thus

$$ M=729z+45,\qquad y=512z+31,\qquad z\equiv30\pmod{32},\quad z>0 $$

gives an entire smaller-source cylinder (M follows W exactly). At z=30, M=21915 and y=15391; the proof is the affine identities, not a finite verification of starts. This exemplifies the benefit of moving forward into a non-all-odd prefix; it does not give a selector for arbitrary M.

## 6. Unlimited rival depth and growing native horizon

If m is protected, suppose a smaller odd source reaches a safe native endpoint x with k>q+L odd departures. Reverse its final q to A M+c, then reverse L further to w. This intermediate w reaches x with q+L odd departures and therefore w>=M. On every positive inverse step I_e(u)+1<=2^e(u+1)/3. If the L gaps have total cost E,

$$ M+1\le w+1\le(2^E/3^L)(A M+c+1)\le(2^{E+\delta}/3^L)(M+5). $$

The total rival even count B exceeds or equals b+delta+E-L, since the final matched suffix costs s+delta and all other positive gaps contribute nonnegative even count. Hence

$$ 2^{B-b}\ge(3/2)^L (M+1)/(M+5). $$

This bound has no cap on k or total cost. If a rival began even, strip initial even shortcuts and use the same bound (they only increase B). Earlier depth arguments use q=0 and the empty matched history for s=0. This is a necessary resource bound at a native safe endpoint, not an existence assertion.

Independent literal forward tests: every odd smaller start for 25 protected prototypes below 64, all safe native words of odd length 1–5, L=1,2, two positive CRT lifts each, all native shortcut endpoints including even partial runs. 1,900 complete cases, 10,878,356 actual steps, 3,639 observed deeper meetings, zero violations of the depth or even-cost statements; largest source 4,519. These supplement, not replace, the algebra and state-closure proof.

For every protected m, choose a safe word of odd length N, for example alternating 1,2 starting at one. Its shortcut cost S=N+floor(N/2). Every word gives a binary residue mod 2^(S+1) with final odd endpoint. CRT with L=N gives M=m+3^N z with 1<=z<=2^(S+1), so log M=Theta(N) as N grows. Native horizon, protected additional depth and necessary extra even reserve all grow proportionally to log M even though the native prefix contains a positive proportion of even shortcuts. Again this does not assert that a supplied positive source can follow a safe word forever.

Explicit convergent lifts in any such CRT cylinder also exist by the exponent-lifting construction of 175h: take the desired final odd endpoint (2^p-1)/3 for even p, choose p with 2^p=1+3*2^(-S)(C+3^q m) modulo 3^(q+L+1), where C is the native affine intercept, using that four generates the 1-mod-3 subgroup. Increase p by its period for positivity. Then M=[2^S(2^p-1)-3C]/3^(q+1) is a positive start realizing the prescribed word and agreeing with m, and reaches one. This does not promise their magnitudes are comparable to the least CRT representatives.

## 7. Reproduction and limits

From collatz/checks, with Python 3 and assertions enabled:

```sh
python3 safe-prototype-candidates.py 8191 >records.out
python3 safe-prototype-reach.py records.out 9 8191 witnesses.txt
cmp witnesses.txt safe-prototype-witnesses.txt
python3 safe-prototype-reach-check.py 9 >literal-sets.out
python3 safe-prototype-record-check.py enumerate 511 >small.out
awk '$1<=511' records.out >small-index.out
cmp small.out small-index.out
python3 safe-prototype-record-check.py records.out witnesses.txt
python3 safe-prototype-controls.py witnesses.txt records.out
```

The exact closure comparison and additional caps can be reproduced using the commands in the summary. No Lean executable was available. The proof uses the published cone reproduced above, exact finite seed verification for this prototype range, finite over- and under-reachability and independent literal controls; it is not a Lean certificate or an external peer review.

The native safe-word condition is restrictive. If a positive source could realize a safe word indefinitely, the homogeneous gains would diverge, but neither this closure nor the earlier all-odd catalogue proves that such a positive integer cannot exist. At the first departure from the safe language, a different argument is needed. These results bound, classify, and sometimes construct smaller-source certificates at safe endpoints; neither their absence nor a decreasing residue density is a verdict about convergence. Classical Collatz remains unresolved.
