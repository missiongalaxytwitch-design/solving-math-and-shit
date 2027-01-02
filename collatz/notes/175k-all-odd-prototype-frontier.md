# Growing native horizons: a finite exact prototype criterion for all-odd runs

2 January 2027 (Toronto) · [Direct catalogue](../checks/all-odd-prototype.py) · [Trajectory-index catalogue](../checks/all-odd-prototype-index.py) · [Literal controls and lifts](../checks/all-odd-prototype-controls.py) · [Results](../checks/all-odd-prototype-summary.txt) · [Log](../LOG.md)

**Result.** For arbitrary integers H,L>=1, suppose a positive odd M satisfies

$$M\equiv -1\pmod{2^H},\qquad M\equiv m\pmod{3^L},\qquad M>m.$$

For m=0 or 1, no smaller positive odd source reaches **any** of the native shortcut endpoints through H using at most s+L odd departures at native clock s, including s=0. This is a proof for arbitrary H,L, with *no bound on halving cost* and no minimum-size floor beyond M>m. Any smaller source at these endpoints, regardless of odd depth, also needs an even-shortcut cost B with 2^B>(3/2)^L. Thus neither a fixed extra-depth budget nor a fixed even-cost reserve is enough, even when the native horizon grows proportionally to log M.

More generally, give an exact finite existence catalogue for each nonnegative integer prototype m, provided the finitely many positive odd starts J<=m have verified trajectories to one. The catalogue controls every all-odd native horizon and every agreement depth simultaneously. It includes non-gain-improving comparisons at small M when there are any, rather than assuming smaller source implies gain improvement. For m=0,...,8191 the finite computation verified those starts, found 25,085 records and **4,226 prototypes with no record**, including 1,571 ternary units. For each of these protected prototypes all the conclusions above hold. The first two cases have closed elementary proofs independent of any finite computation. This is an obstruction to a class of inverse proofs, not a counterexample or a proof of positive convergence.

**Relation to earlier work.** [Paper 1/v3](https://rstation.ai/problems/collatz/papers/1) Theorem 6 already proves a valuation-depth obstruction for a wider safe-word family, including the all-one word at prototype zero; its shifted anchor lemma uses m=6. [Paper 65/v1](https://rstation.ai/problems/collatz/papers/65) proves an extra-depth and unlimited-odd-depth even-cost obstruction for a different repeated word, with a finite positive/negative-shadow certificate. [Paper 148/v1](https://rstation.ai/problems/collatz/papers/148/v1) treats unrestricted valuations and negative-state inverse shielding, and [Paper 178/v1](https://rstation.ai/problems/collatz/papers/178) treats first meetings with smaller sources. Here we specialize the native word to all odd shortcuts (allowing the last endpoint to be even), but obtain an exact *arbitrary nonnegative prototype* decision procedure, including actual-source comparisons, through unbounded native horizons. This extends the fixed-H nonnegative prototype approach of [Note 175h](175h-ternary-prototype-rays.md); no priority claim on the underlying shadow methods or the m=0 obstruction.

## 1. Exact shallow comparison

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. For 0<=s<=H, all first s departures from M are odd, so

$$x=T^s(M)=(3/2)^s(M+1)-1.$$

For an odd inverse gap a>=1 use I_a(z)=(2^a z-1)/3 when this is a positive odd integer. The last forward gap may be a partial halving run; the endpoint x need not be odd. For positive z,

$$ I_a(z)+1=(2^a z+2)/3\ge(2/3)(z+1). $$

Any alternative odd start y reaching x in k<=s odd departures thus satisfies y+1>=(2/3)^k(x+1)>=M+1. An all-even alternative starts no lower than x. An even smaller source with at least one odd departure can be replaced by its first odd site, still smaller, so odd sources suffice. This argument uses actual values and all allowed costs.

## 2. Positive integer shadow for extra depth

Let a positive odd rival y<M have k=s+ell odds, 1<=ell<=L, in t shortcuts. Since t>=k>s, put d=t-s>=ell. Let P be its forward affine intercept, so 2^t x=3^k y+P. Put

$$
z=(M-m)/3^\ell\in\mathbb Z_{>0},\qquad
\rho=2^d/3^\ell,\qquad J=y-2^d z.
$$

J is an odd integer since d>=1. The first d shortcut parities of y and J agree, even for negative J, since their difference is divisible by 2^d. Count a odd departures in these d steps and write D=T^d(J), allowing the signed shortcut map for the moment. The first d steps of y end at 3^a z+D. In the remaining s steps there are q'=k-a=s-r odd departures, where r=a-ell>=0 counts the even shortcut departures. Necessarily 0<=r<=s.

Use the exact shifted affine coordinates X=x+1. On an odd departure X is multiplied by 3/2, on an even departure X goes to (X+1)/2. Let j_1<=...<=j_r count the preceding odds at the successive even departures within these last s steps (0<=j_i<=s-r). The normalized affine increment of the i-th even departure is 2^(i-1)(2/3)^j_i. Thus comparing to the native all-odd endpoint gives the identity

$$
\boxed{3^r(m+1)=D+1+\sum_{i=1}^r 2^{i-1}(2/3)^{j_i}.}\tag{1}
$$

To verify the cancellation explicitly: multiply the final shifted endpoint by 2^s. The native value is 3^s(M+1). The rival suffix gives 3^{s-r}(3^a z+D+1+sum), and 3^{s-r+a}z=3^{s+ell}z=3^s(M-m).

If J<0, all its actual signed shortcut states are negative integers, so D+1<=0. The sum in (1) is at most 2^r-1, whereas 3^r(m+1)>=3^r; this is impossible. J is odd, hence J>=1. The exact source formula and the positive intercept imply

$$
J=\rho(m+1)-(2^t+P)/3^{s+\ell}<\rho(m+1),\qquad
y-M=(2^d-3^\ell)z+J-m.\tag{2}
$$

If rho<1, then J<m+1, so J<=m. If rho>1, the inequality y<M instead implies J<m. The case rho=1 is impossible by unique prime factorization. Consequently **every actual smaller-source comparison in this regime projects to an odd positive J<=m**. This implication involves no large-M approximation, no negative-orbit assumption and no bound on d.

For m=0 the projected set is empty. For m=1 the only possible J is one. If d is even, D=1 and a=d/2. Equation (1) implies r=0: for r>=1 the required sum 2*3^r-2 exceeds 2^r-1. Therefore a=ell, d=2ell, and rho=(4/3)^ell>1, inconsistent with (2) and J=m=1. If d is odd, D=2; the required sum 2*3^r-3 is negative for r=0 and exceeds 2^r-1 for every r>=1. This proves the m=1 assertion. In particular no high ternary valuation of M itself is needed; these M have v_3(M)=0.

## 3. Complete finite catalogue for a prototype m

Given verified convergence of all positive odd J<=m, enumerate their true forward shortcut prefixes. For d>=1 let D,a be the resulting state and odd count. For each 1<=ell<=a put r=a-ell and

$$
K=3^r(m+1)-(D+1),\qquad g=2^d-3^\ell.
$$

For r=0 require K=0. For r>0, require 1<=K<=2^r-1 and solve the finite equation

$$ K=\sum_{i=1}^r 2^{i-1}(2/3)^{j_i},\qquad 0\le j_1\le\cdots\le j_r.\tag{3} $$

If g>=m-J, discard: (2) cannot hold for any integer z>=1. If g<0, all positive z satisfy (2) because J<=m. Otherwise 1<=z<=floor((m-J-1)/g). The case g=0 cannot occur.

**Exact suffix decision.** For r>0 the sum is positive. In a search over nondecreasing positions, if the preceding partial sum leaves residual R>0, then the next index j must obey

$$ (2^r-2^{i-1})(2/3)^j\ge R. $$

This inequality is necessary because later positions are at least j, and gives a finite bound for j at each recursion node. Evaluate by exact fractions or scaled integer residuals; zero residual before the last term is forbidden. Exhaust all valid choices and retain a solution with least final j_r. For r=0 use the empty solution. A solution of (3) gives minimal native s_*=r+j_r (s_*=0 if r=0). Adding trailing odd steps makes a valid suffix for all s>=s_*. Conversely each valid suffix necessarily satisfies (3) and has s>=s_*. Thus no cap on the original horizon is imposed by the search.

For a finite z bound additionally require that some positive z in that bound makes m+3^ell z congruent to -1 modulo 2^max(s_*,1), since M is odd and has the desired run. The congruence has one class and its least positive member is computed exactly; if it misses the bound, no longer horizon can succeed. For unbounded z this congruence is always possible. The catalogue records (m,J,d,ell,r,s_*,z_max,j-vector), with zero z_max denoting no upper bound.

**Termination in d.** Once the shadow J reaches the shortcut cycle 1,2, a full two-step lap multiplies 2^d by four and 3^a by three. Stop at a phase D=1 once both

$$ 2^d-3^a\ge m,\qquad 2^{d+1}-3^{a+1}\ge m. $$

Both hold eventually because (4/3)^n grows without bound. They persist on both phases in all future laps (each difference at least triples), and every ell<=a gives g>=2^d-3^a>=m. These prefixes cannot qualify. This is an explicit terminal argument, not a fixed clock cutoff. The assumption of convergence of all J<=m is only made after verifying those finite starting orbits in the reported ranges, never for arbitrary untested m.

**Converse, actual sources.** Suppose a record qualifies. For any supplied M>m with M congruent to m modulo 3^ell, an all-odd native prefix of length s>=s_*, and the stated z condition, choose y=2^d z+J. It is positive odd and smaller by (2). Its first d parities are those of J. Form the last s word from the recorded even positions and fill remaining slots by odd departures. Identity (1) shows that its *formal* affine endpoint equals the actual integer native endpoint. A prescribed length-s binary parity word determines exactly one starting residue modulo 2^s by its numerator congruence (the leading factor 3^{s-r} is odd); thus integrality of the endpoint forces precisely those parities. All actual states are positive. We have exhibited a genuine smaller orbit at k=s+ell odds. This proves necessity and sufficiency for each supplied M with an all-odd run and the stated agreement constraint; an empty catalogue gives a uniform barrier for every H,L.

**Trajectory index.** Rather than loop over every m at each (J,d,ell), for r=0 take m=D. For r>0, (3) requires

$$ D+2\le3^r(m+1)\le D+2^r. $$

This interval has width less than 3^r, hence at most one admissible integer m. Compute it directly by ceiling division and test the remaining conditions. Loop once over J<=P and prefixes, using P instead of m for the terminal difference test. This is a second exact compiler, with integer residuals instead of rational suffix arithmetic; it avoids a quadratic factor in prototype range.

## 4. Independent even-cost obstruction with unlimited odd depth

For a protected m (empty catalogue), M with agreement depth L has no smaller source at depth <=s+L. If a smaller odd source nevertheless reaches x with k>s+L odds, reverse exactly its last s+L odd departures, including their gaps, to reach an intermediate odd source w. The depth exclusion implies w>=M. For a positive inverse step,

$$ I_a(u)+1=(2^a u+2)/3\le(2^a/3)(u+1). $$

If that inverse block has cost t' and B'=t'-(s+L) even shortcut departures, multiplication gives

$$
M+1\le w+1\le 2^{B'}(2/3)^L(M+1).
$$

Consequently 2^{B'} >= (3/2)^L, with equality impossible for L>=1. The total competing even count B>=B' therefore satisfies

$$\boxed{2^B>(3/2)^L.}$$

Unlike the depth proof, this conclusion has **no upper limit on the rival's number of odd departures**, or on total elapsed time. It is a quantitative lower bound on resources needed for a smaller-source proof at a native all-odd endpoint, not an upper bound or an assertion that any smaller source exists.

## 5. Counts, genuine growing horizons, and convergent examples

The trajectory-index enumeration for P=8191 verifies every odd start through 8191 to one and checks all candidate prefixes until the two-phase terminal difference condition. 242,312 prefix visits, longest 165; 25,085 records with 4,226 protected prototypes (1,571 ternary units). All recorded comparisons happened to have negative g (no finite-z records); exact search includes positive g. Maximum ell=79, d=125, r=4, minimal native clock 4. Distribution by minimal native clock: 23,199 at zero, 1,854 at one, 29 at two, 3 at four. For 123 matched prototypes every catalogue record has positive minimal clock. Thus some comparisons require advancing the native endpoint, not just inverse search at M. All 25,085 rows replayed literally at two positive lifts (1,099,784 shortcut transitions). Both compilers produce byte-identical catalogues through P=511, 1,915 records/259 protected, and through P=1023, 4,149 records/520 protected; the latter is also precisely the <=1023 slice of the P=8191 index catalogue. Neither compiler assumes that every nonnegative prototype is protected.

The separate literal controls use every odd smaller start, independently of inverse or shadow recurrences, for 2,304 CRT starts (m=0,...,63; H=1,...,6; L=1,...,3; two lifts). Forward simulation checks every native endpoint at the full depth cap and also through four additional odd departures. All returned depth-capped coverage sets agree exactly with the catalogue. 8,220,111 actual shortcut transitions, 6,102 bounded-depth meetings, 972 observed deeper meetings on protected prototypes, all obeying the even-cost lower bound. This is an independent bounded control, not the proof of absence at arbitrary horizons.

For every protected m and H,L>=1, CRT gives a positive M=m+3^L z where 1<=z<=2^H and M congruent to -1 modulo 2^H. Choose H=L=N to obtain

$$ 3^N\le M-m\le6^N. $$

Thus the native horizon N and protected extra depth N grow proportionally to log M, and the minimum even count grows at least linearly in N too. The sources are not asserted to diverge or even to converge on the strength of this construction.

There are also **explicit convergent** lifts in every one of these CRT cylinders. Choose an odd exponent b such that

$$ 2^b\equiv3^H(m+1)2^{-H}-1\pmod{3^{H+L}}. $$

The right side is -1 modulo 3, so an odd b exists: 4 generates the subgroup 1 modulo 3 at every precision (by induction v_3(4^{3^j}-1)=j+1). Increase b by multiples of the order of 2 to ensure sufficient magnitude. Set

$$ M=2^H(2^b+1)/3^H-1. $$

It is integral, agrees with m modulo 3^L, and realizes the first H all-odd shortcuts, ending at 2^b; it therefore reaches one. The explicit convergent lifts need not have comparable size to the least CRT representatives, so no logarithmic-rate claim is made for their sizes. The lift checker verified 56 parameter pairs for seven protected m and H=L up to 128, materializing 21 convergent starts and using exact exponent congruences otherwise. The largest least CRT representative had 331 bits.

## 6. Reproduction and limitations

From collatz/checks, with Python 3 and assertions enabled:

```sh
python3 all-odd-prototype.py 511 small.keys >small.out
python3 all-odd-prototype-index.py 511 >small.index
cmp small.keys small.index
python3 all-odd-prototype.py 1023 medium.keys >medium.out
python3 all-odd-prototype-index.py 8191 >large.keys
awk '$1<=1023' large.keys >medium.index
cmp medium.keys medium.index
sha256sum small.keys medium.keys large.keys
python3 all-odd-prototype-controls.py large.keys
```

See [summary](../checks/all-odd-prototype-summary.txt) for expected digests and counts. Large catalogues can be regenerated exactly; no need to commit hundreds of kilobytes of rows. The two exact algebra implementations and direct forward control are independent program checks, not independent peer review or a Lean proof. No Lean executable was available. The finite seed verification is conditional only for prototypes outside the checked range.

The all-odd native prefix of an ordinary positive integer ends: its length is v_2(M+1), finite. Nothing in this note shows that a given remaining input has a smaller source after that prefix, or that a smaller source is required for convergence. The explicit convergent lifts demonstrate why a growing-horizon obstruction cannot be equated with divergence. Classical Collatz remains unresolved.
