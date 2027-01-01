# What a guaranteed density estimate would decide

1 January 2027 · Elementary reduction and conditional consequences · [Finite sieve](../checks/heads.js) · [Log](../LOG.md)

[Note 043](043-profile.md) counts arrival times with a limiting constant proportional to the fraction of starts that reach 1. Suppose we could approximate that fraction with guaranteed errors tending to zero. How much would this tell us about one starting number?

Under the cited landing law, **one sufficiently accurate estimate, to about $\log_2 N$ bits, would settle membership for every start through $N$**, given unlimited computation. The time required for the deduction is unspecified. A separate version uses a weighted sum in place of natural density and has an entirely elementary proof.

## 1. A computable set of representatives

Use the shortcut $T$ that halves even inputs and sends odd $x$ to $(3x+1)/2$. Following [Plasma's definitions and elementary facts](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L23-L138), let $\Lambda(x)$ be the site at the earliest minimum of
$$
2^{t/16}T^t x,\qquad t=0,1,2,\ldots .
$$
Compute the minimum by comparing the integers $2^t(T^t x)^{16}$. Once $2^t>x^{16}$ no improvement is possible. Write
$$
\mathcal H_0=\{z:\Lambda(z)=z\},\qquad
\mathcal H=\{z\in\mathcal H_0:3\nmid z\}.
$$
The second set consists of the **heads**. All fixed labels are odd since one halving strictly reduces the tilted value. Restarting at the minimum multiplies all later tilted values by a common factor, so $\Lambda(x)\in\mathcal H_0$ and $\Lambda(x)\le x$.

Every positive $x$ has a representative in $\mathcal H$ on its forward orbit. Remove powers of two from $x$, apply $T$ once to its odd part $u$ and take
$$
r(x)=\Lambda(Tu)\le 2x .
$$
The value $Tu$ is prime to three and this remains true under $T$. Thus membership of $x$ in **any invariant set** $A$, meaning $x\in A$ exactly when $Tx\in A$, is equivalent to membership of $r(x)$. Visiting 1 is invariant because 1 returns to itself. Removing powers of two and applying the extra step avoids zero-mass labels divisible by three. To check an entire initial interval by direct iteration we can instead keep all of $\mathcal H_0$, using the bound $\Lambda(x)\le x$.

## 2. An explicit tail estimate

For $z\in[2^l,2^{l+1})$ let $j$ be the number of odd departures in $l$ shortcuts. The affine branch formula gives
$$
T^lz\le 3^j(z+2^l)/2^l\le2\cdot3^jz/2^l.
$$
Indeed each addition to the numerator at step $i$ contributes at most $2^i3^j$, for $0\le i<l$. A fixed label therefore needs $j\ge(15l/16-1)/\theta$, where $\theta=\log_2 3$.

The first $l$ parities are in bijection with starts in this interval. At depth $k$, two lifts differing by $2^k$ have identical first $k$ parities and their states then differ by an odd power of three, giving opposite next parities. Induction proves the bijection. Weight each word by $(3/2)^j$. Summing over all words gives $(5/2)^l$. Hence
$$
\#(\mathcal H_0\cap[2^l,2^{l+1}))\le
2\cdot2^{(1-\xi)l},\qquad
\xi=\frac{15}{16}(1-1/\theta)-\log_2(5/4)>1/42.
$$
Here $\theta>84/53$ and $\log_2(5/4)<19/59$ by integer powers. Summing the geometric series gives
$$
\sum_{z\in\mathcal H_0,\ z\ge2^L}\frac1z
\le 128\cdot2^{-L/42}. \tag{1}
$$
For the constant use $2^{-1/42}<63/64$. We will also use that weighting each term by $1+\ln z$ still gives $O(2^{-L/42})$, since $\xi$ is strictly larger than $1/42$.

## 3. What one real number encodes

Suppose a weight $w(z)$ on $\mathcal H$ is uniformly computable and
$$
c/z\le w(z)\le C/z
$$
for fixed positive constants. Uniform computability means a single procedure can enclose $w(z)$ in a rational interval of any requested positive width. Take rational bounds for the constants in the appropriate directions. For an invariant set $A$ whose members can be enumerated, put
$$
s(A)=\sum_{z\in\mathcal H\cap A} w(z).
$$
Enumeration need only certify members eventually. For instance, running many trajectories in parallel certifies the starts reaching 1, without a deadline for all eventual hits.

**Forward deduction.** As more members are certified, sum lower approximations of their weights on distinct heads, refining earlier approximations as well. The running maximum of such rational sums increases to $s(A)$. If given a rational $q$ with $|q-s(A)|\le c/(8N)$, wait for a lower sum $L$ satisfying
$$
q+c/(8N)-L<c/(2N). \tag{2}
$$
The test terminates since the limiting left side is at most $c/(4N)$. No as yet uncertified head at most $2N$ can belong to $A$, because that would leave at least $c/(2N)$ of omitted weight. Checking $r(x)$ now decides every $x\le N$.

**Reverse deduction.** With a decision procedure for $A$, use (1) to cut the sum at $2^{42(b+O(1))}$, making the remaining weight less than $2^{-b-1}$. Testing membership through that bound and approximating the finite sum to within $2^{-b-1}$ gives error at most $2^{-b}$.

Thus $s(A)$ and the membership problem compute each other. In the reverse direction only finitely many bounded membership queries are required for each precision. In the forward direction the proof gives a precision bound, with no corresponding bound on the length of the enumeration. Without supplied constants one may search for a positive rational lower bound on the finitely many weights through $2N$, and use that bound in place of $c/(2N)$ in (2) with a quarter of it as the requested precision.

**Unconditional example.** Use $w(z)=1/z$. This gives an explicit, elementary version of both deductions. If $V$ is the set of starts reaching 1, then
$$
s(V)=\sum_{z\in\mathcal H}1/z
$$
is equivalent to Collatz. Indeed any exception produces a head of positive omitted weight. The right side is computable by (1). No equality follows from agreement of two finite truncations.

## 4. Natural density version

Here the further input is the [landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L387) of Plasma, its [rate estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L526-L549) and its [mass comparisons](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L947-L978). They state that the distribution of $\Lambda(x)$ for $1\le x\le 2^v$ converges in total variation to a probability $\varpi$ on $\mathcal H$, with error $O(v^{-25/206})$. The masses satisfy $\varpi(z)\asymp 1/z$ on $\mathcal H$. We use these as conditional inputs. We have not verified all their dependencies or computed the implicit constants.

The finite distributions are computable by §1. The rate supplies a computable modulus once a sufficiently large integer constant is fixed. This is an existence argument for an algorithm. A usable numerical error certificate would require such a constant or a separate explicit estimate. For invariant $A$, membership agrees with membership of its label, so $d(A)=\varpi(A)$. Applying §3 with this weight gives the following conclusions.

* The density of the basin of 1 can be approximated from below. It is a computable real **if and only if** membership in that basin is decidable.
* The same holds for eventual periodicity, enumerable by finding a repeat. Consequently the density of escaping paths can be approximated from above and computes exactly the same membership information as the set of escaping starts.
* Any computable sequence of certified upper bounds decreasing to $d(1)$, together with the lower sums, would decide whether each individual integer reaches 1. This includes any effective convergence rate for the finite statistic in [Note 043, §8](043-profile.md#8-a-test-using-only-finite-sums), assuming that note's hypotheses.

A shorter range of queries works for the reverse deduction under another input. The [minimum bound in Plasma's Sparse values chapter](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p05_non_reaching_orbits/sparse_values.tex#L2341-L2369) permits $g=0.0917$ in
$$
\#\{x\le X:\min_{t\ge0} T^t x>Y\}\ll X Y^{-g}.
$$
The ordinary minimum of a trajectory is unchanged on restarting at $\Lambda(x)$. Earlier sites are strictly larger than that label. Thus the same bound on the proportion applies to the limiting head weight of paths never visiting $[1,Y]$, by total variation.

Take $Y$ of size $2^{(b+O(1))/g}$ giving omitted mass less than $2^{-b-2}$. Simulate all heads in parallel, recording the first visit to $[1,Y]$ for each. Stop when rational lower sums of routed weights exceed $1-2^{-b-1}$. This happens eventually. Query membership only at the recorded destinations and sum the lower weights assigned to positive answers. The error is less than $2^{-b}$. Again the cutoff presupposes a sufficiently large constant, with no numerical value claimed here.

## 5. A single number for whether two trajectories ever meet

Write $x\sim y$ when $T^i x=T^j y$ for some $i,j\ge0$, possibly unequal. This is an equivalence relation. Its classes are invariant and meetings can be enumerated. Take any computable head probability $w$ satisfying the bounds in §3. Two choices are the normalized reciprocal weights, unconditionally by (1), and the natural label law, conditionally by §4.

For each class $D$ sum its head weights to $p_D$, and consider the entropy in bits
$$
S=\sum_D p_D\log_2(1/p_D).
$$
It is bounded by the entropy of the individual heads, which has an effective tail $O(2^{-L/42})$ beyond $2^L$ by §2 and the two weight bounds. Each class contains a head of positive weight. Thus $S=0$ exactly when every start reaches 1.

Even if $S$ is positive, **knowing it to arbitrary precision is equivalent to deciding the meeting relation**. For the forward direction start with separate heads. Enumerate meetings and merge the corresponding groups, leaving unexamined heads as singletons. Every finite stage has computable entropy by the effective tail. The entropies decrease to $S$. Indeed, viewing the entropy as the sum over heads of $w(z)$ times the negative logarithm of their current group mass gives pointwise convergence with the original summable entropy as majorant.

Merging two groups of weights $a,b$ reduces entropy by
$$
(a+b)H_2(a/(a+b))\ge2\min(a,b)
$$
by concavity of binary entropy. If two starts through $N$ eventually meet and their representatives have yet to be joined, the remaining entropy drop is at least $c/N$. At the first join the two groups each contain a head of weight at least $c/(2N)$. One approximation to $S$ with error at most $c/(4N)$ gives a lower bound within $c/(2N)$. Wait until a stage entropy, bounded from above, exceeds this lower bound by less than $c/N$. All pairs through $N$ are now decided. In particular the precision cost is $\log_2 N+O(1)$ bits even for deciding every pair.

Conversely, a meeting oracle groups the heads up to a chosen cutoff exactly. Collapse the remaining heads to one tail symbol and call the resulting grouped variable $Y$. The true class variable $D$ determines $Y$ given one extra bit specifying tail membership. In the other direction $Y$ determines the class unless it is the tail symbol, where specifying the individual head suffices. Thus
$$
H(Y)-H_2(q)\le S\le H(Y)+\sum_{\text{tail }z} w(z)\log_2(1/w(z))
$$
with $q$ the tail probability. Both errors vanish with effective bounds. This proves the reverse direction.

The same real also decides meetings at equal shortcut dates. First decide whether any meeting occurs. If so, find one $T^i x=T^j y=z$. When $i\ne j$, equal-date agreement occurs precisely if the tail of $z$ eventually enters a cycle of period dividing $k=|i-j|$. Enumerate the $2^k$ parity words of length $k$. Each branch gives at most one positive integer fixed point of $T^k$, by solving $(2^k-3^a)x=b$ for that branch and checking its trajectory. Decide whether $z$ meets any of these finitely many cycles.

## 6. Exact finite check

Run **node collatz/checks/heads.js**. The script compares sixteenth powers exactly and checks the rational inequalities in §2. For each odd residue modulo $2^{16}$ it first checks 16 steps at the least representative above $2^{16}$. A failed comparison stays failed for every larger lift in that class. Indeed the same branch gives $T^t x/x=(3^j+b/x)/2^t$ with $b\ge0$, decreasing or constant as $x$ grows. Exactly 3,815 prefixes survive. The smaller starts are handled directly. An independent pass without this filter gives the same heads below $2^{20}$.

| Exclusive upper bound | Heads through this range |
|---:|---:|
| $2^{16}$ | 1 |
| $2^{20}$ | 3 |
| $2^{22}$ | 11 |
| $2^{24}$ | 35 |
| $2^{26}$ | 86 |

The first three heads are 1, 704623 and 837799. The script bounds the sum of reciprocal weights of the 86 heads in the last row between $18446937442806070354/2^{64}$ and $18446937442806070439/2^{64}$ by rounding each summand outward. These are unnormalized reciprocal weights.

All 86 reached 1. The longest took 462 shortcuts from 64040575. Another 47 fixed labels divisible by three also reached 1 within 768 shortcuts. Since $\Lambda(x)\le x$, checking all 133 fixed labels proves arrival for every positive start below $2^{26}$. This is a small method check inside the [previously verified range](../SOURCES.md#why-the-target-matters).

**Gap.** The arguments explain what would follow from a guaranteed upper estimate converging to the density, or a lower estimate converging to the component entropy. They supply neither missing estimate. Even decidability would allow a computable set of exceptions. Can the next fixed label along the orbit impose extra restrictions on how the head weights can split into components?
