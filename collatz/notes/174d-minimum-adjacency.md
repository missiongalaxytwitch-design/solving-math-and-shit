# A signed adjacent-odd comparison for the minimum tail

1 January 2027 · Working deductions · [Exact controls](../checks/minimum-adjacency.py) · [Log](../LOG.md)

We rewrite the source identity of [Note 174c](174c-minimum-clock.md) as **one signed comparison of actual minima of nearby odd integers**, rather than a signed sum across ternary residues of all integers. The difference between that comparison and the root-flux identity is an error measure whose first absolute moment is finite. More strongly, each unit minimum label's error is at most a constant times its density divided by the label. This yields a sign test at high barriers and an exact directional constraint on a hypothetical escaping component. No upper bound with the opposite sign is obtained.

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$, $m(x)=\min_{i\ge0}T^i x$, $\mu(y)=d\{x:m(x)=y\}$, $F(Y)=\sum_{y\ge Y}\mu(y)$, and $K=\frac12\ln(4/3)$. A unit means an integer not divisible by three. As before a root is an integer $u$ with $m(u)=u$. All roots are odd; put $r(u)=m(Tu)$. Then $r(u)$ is also a root, is a unit, and is at least $u$. The signed flux vector is
$$
              \psi(y)=\sum_{u:\ m(u)=u,\ r(u)=y}\frac1u
                       -\frac{\mathbf1_{m(y)=y}}y .
$$
The roots have a finite reciprocal sum by Note 108, so this is an absolutely summable vector. Its tail sum is
$$
             \Psi(Y)=\sum_{u:\ m(u)=u,\ u<Y\le r(u)}\frac1u
                           \ge0.                                 \tag{1}
$$
This is the *threshold* flux; integrating it over thresholds gives the capped-mean flux of Note 174c.

**Inputs and prior work.** We use the strict arrival count and the limiting head probabilities from [Note 108 (4) and §3](108-slopes.md), and the unweighted residue cancellation and signed source identity of Note 174c, which in turn use Note 106. The finite-cycle consequence uses the strict-arrival lower estimates in [Note 174a](174a-minimum-resolvent.md). No improved high-path exponent is needed here. A related relative-density domination for unions of unit-root predecessor basins was described in the October 2026 [rStation discussion of the uniform Wirsching bound](https://rstation.ai/r/collatz/posts/19?after=dYYuLbam1FX1XAw8); the argument below uses the existing uniform actual-height head count to treat individual *minimum labels*, including the zero-density nonunit exception. [Long's recent antichain manuscript, §4](https://hexagonmath.org/pdf/2612.09277v1) independently gives logarithmic lower growth for the truncated first mean in the presence of escape. [Same Shadows, Different Forests](https://www.preprints.org/manuscript/202610.2552/v1) discusses modified additives and basin structure; our modified-additive computations are finite controls only. We make no priority or formal-verification claim.

## 1. Relative empirical domination of the minimum law

Fix one of the positive tilts $b$ from Note 108, and denote its earliest global tilted minimizer by $Y_b(x)$ and its set of heads by $H_b$. We use three facts:
$$
 \begin{split}
 m(x)&=m(Y_b(x)),\\
 \#\{x\le X:Y_b(x)=w\}&\le C_b X/w\quad(w\in H_b),\\
 \mu_b(w)&\ge c_b/w\quad(w\in H_b,\ 3\nmid w).
 \end{split}                                                      \tag{2}
$$
The second inequality is the uniform sum of strict actual-height arrival counts in Note 108 §3, since the prefix to the earliest global tilted minimum is strict. The probabilities $\mu_b$ sum to one, vanish at nonunit heads and push forward under $m$ to $\mu$.

Let $A$ be **any** set of unit minimum labels. For unit starts $x$, their head is a unit because units remain units. Equations (2) give
$$
 \begin{aligned}
 \#\{x\le X:3\nmid x,\ m(x)\in A\}
   &\le C_b X\sum_{\substack{w\in H_b,\ 3\nmid w\\m(w)\in A}}1/w\\
   &\le C_b'X\mu(A).
 \end{aligned}                                                     \tag{3}
$$
Now consider inputs divisible by three. Write each uniquely as $x=2^k v$, with $v$ an odd multiple of three. The integer $Tv$ is a unit at most $2v$. If $m(x)$ is a unit, all discarded sites through $v$ are nonunits, so $m(Tv)=m(x)$. For each fixed $k$, the map $v\mapsto Tv$ is injective. Apply (3) at height $2X/2^k$ to those $Tv$ with minimum in $A$, then sum the geometric series over $k$. This proves an absolute constant $C$ (fixed once the tilt has been fixed) with
$$
 \boxed{\displaystyle
       X^{-1}\#\{x\le X:m(x)\in A\}\le C\mu(A)
       \quad(A\subset\{y:3\nmid y\},\ X\ge1).}               \tag{4}
$$
There is no required onset depending on $A$. The same proof, for the threshold event $m(x)\ge Y$, works on nonunit starts since $m(Tv)\ge m(x)$ even when their minimum is a nonunit. Thus
$$
 \boxed{\displaystyle
       X^{-1}\#\{x\le X:m(x)\ge Y\}\le C F(Y)
                  \quad(X,Y\ge1).}                              \tag{5}
$$
In (5) it is not necessary to estimate the right side by a power of $Y$. In particular if the limiting density of a threshold event is zero, the event itself is empty.

For completeness, labels divisible by three are different. A nonunit minimum must be the odd part of its start, since the first odd step goes to a unit and all later sites remain units. For a nonunit root $y$ the exact empirical atom is
$$
       \#\{x\le X:m(x)=y\}
            =\max(0,1+\lfloor\log_2(X/y)\rfloor).
$$
At nonroots the count is zero. Such labels have zero limiting mass but may have positive finite-range counts: without the unit restriction (4) would be false. For example, (4) plus the pointwise minimum law implies convergence in weighted total variation on the unit labels for **any** nonnegative weight integrable against $\mu$, by dominated convergence. It is (5), not an assertion of relative domination for arbitrary nonunit atoms, that controls threshold events.

We will use the following consequence, by summing dyadic ranges above $y$ and using (4) at each upper end:
$$
 \boxed{\displaystyle
        \sum_{x:m(x)=y}\frac1{x^2}\ll\frac{\mu(y)}y
                       \quad(3\nmid y).}                         \tag{6}
$$
This is uniform in the label, including nonexistent labels. No power-saving high-path estimate was used in (4)–(6).

## 2. Regrouping the signed source by odd parts

For each integer $x$, write $e_{m(x)}$ for the probability-vector basis element at its minimum label. All series of vectors here use the ordinary increasing integer cutoff, unless explicitly absolutely convergent. Define
$$
 D=\lim_{X\to\infty}\sum_{x\le X}e_{m(x)}
                 \left(\frac{3\mathbf1_{x\equiv2\pmod3}}{2x-1}
                                    -\frac1{2x}\right).
$$
By Note 174c this limit exists in $\ell^1$ and
$$
                             D=K\mu+\psi.                        \tag{7}
$$
Split off the nonnegative absolutely summable adjustment
$$
 C_*(y)=\sum_{\substack{x\equiv2\pmod3\\m(x)=y}}
                                     \frac3{2x(2x-1)}.
$$
Then $D=C_*+\frac12\lim_X G_2(X)$, where
$$
        G_c(X)=\sum_{x\le X}
                 (3\mathbf1_{x\equiv c\pmod3}-1)e_{m(x)}/x.
$$
Note 174c (4) for $p=0$, using Note 106 (4) for *each* residue $c$, proves convergence in $\ell^1$ of $G_c(X)$. Let $G_c^{\rm odd}(X)$ restrict to odd integers. Since $m(2x)=m(x)$ exactly,
$$
          G_c^{\rm odd}(X)=G_c(X)-\tfrac12G_{2c\bmod3}(X/2).
$$
These odd-restricted vectors converge in norm and in particular are uniformly bounded. Thus we may first partition the finite $G_2(X)$ by the exact power of two dividing each integer, then pass to the limit across those pieces using the summable factors $2^{-k}$:
$$
 \frac12\lim_X G_2(X)
       =\frac12\sum_{k\ge0}2^{-k} G_{2^{1-k}\bmod3}^{\rm odd}(\infty)
       =\tfrac23G_2^{\rm odd}(\infty)+\tfrac13G_1^{\rm odd}(\infty).
$$
This justifies the regrouping of the conditionally convergent residue sums; no absolute convergence of the original individual integer terms is required. The resulting coefficient at an odd core $u$ is respectively $-1,0,+1$ according as $u\equiv0,1,2\pmod3$, times $1/u$. Consequently
$$
             D=C_*+
              \sum_{v\text{ odd}}\left(\frac{e_{m(3v+2)}}{3v+2}
                                      -\frac{e_{m(3v)}}{3v}\right). \tag{8}
$$
Here pairing the adjacent odd positions $3v$ and $3v+2$ changes at most one unmatched endpoint with norm tending to zero.

Use the same reciprocal denominator for both members of the pair. Define
$$
 \nu(y)=\lim_{V\to\infty}
       \sum_{\substack{v\le V\\v\text{ odd}}}
          \frac{\mathbf1_{m(3v+2)=y}-\mathbf1_{m(3v)=y}}{3v}.
$$
The entire vector has a limit in $\ell^1$ by (8) and the absolutely summable change of denominator,
$$
            J_*(y)=\sum_{\substack{v\text{ odd}\\m(3v+2)=y}}
                                      \frac{2}{3v(3v+2)} .
$$
Both adjustment vectors are nonnegative and supported on **unit** minimum labels, because the inputs in their sums are units. Their coefficients are at most a fixed constant times $1/x^2$ at the corresponding input $x$. Equation (6) therefore gives the exact vector identity and relative error bound
$$
 \boxed{\displaystyle
     \nu=K\mu+\psi+E,\qquad E=J_*-C_*,
     \qquad |E(y)|\ll\mu(y)/y .}                                \tag{9}
$$
For a nonunit label both sides of the error inequality are zero. In particular $\sum_y y|E(y)|<\infty$. This conclusion is more than a bounded total error; it allows comparison of arbitrarily high tails **relative to their own density**. Since the pair numerators each have total sum zero, $\sum_y\nu(y)=0$. The root flux also sums to zero, so (9) gives $\sum_y E(y)=-K$, consistent with the harmonic normalization in Note 174c.

## 3. Consequences at a barrier

For real $Y\ge1$ put
$$
  S(Y)=\lim_{V\to\infty}\sum_{\substack{v\le V\\v\text{ odd}}}
       \frac{\mathbf1_{m(3v+2)\ge Y}-\mathbf1_{m(3v)\ge Y}}{3v}.
$$
This is a signed comparison, not the sum of absolute discrepancies between the two starts. Equation (9) implies the following new equivalent target:
$$
 \boxed{\displaystyle
         S(Y)=K F(Y)+\Psi(Y)+O(F(Y)/Y).}                           \tag{10}
$$
The implied constant is independent of $Y$. The formula follows by summing the vector on labels at least $Y$; in particular $\sum_{y\ge Y}|E(y)|\le C F(Y)/Y$. It also follows that for sufficiently large $Y$,
$$
                      S(Y)\ge (K/2)F(Y)+\Psi(Y).                 \tag{11}
$$
Thus $S(Y)=0$ at such a barrier exactly when there is no start whose actual minimum is at least $Y$: if $F(Y)=0$, use (5) to exclude even a single such start, which also kills the flux. Conversely a nonempty threshold event has positive $F(Y)$ and hence strictly positive signed comparison.

If an escaping component has least site $u_E<Y$, its successive increasing suffix minima cross $Y$ at some consecutive pair $u<Y\le r(u)$. This pair contributes $1/u>1/Y$ to (1). Distinct components have disjoint crossing roots. Hence
$$
                Y S(Y)\ge\#\{E\text{ escaping}:u_E<Y\}
                                                                  \tag{12}
$$
for all sufficiently large $Y$, first for finite families and then by a supremum. In particular any escape forces a positive signed excess at every sufficiently high barrier, not just divergence of an absolute pair series.

Together with the minimum-tail lower bound of Note 174a, (10)–(12) imply the following equivalences under the stated inputs:
* every orbit is eventually periodic and there are only finitely many cycles;
* $S(Y)\le0$ along an unbounded sequence of $Y$;
* $Y S(Y)\to0$;
* $\sum_{Y\ge1}|S(Y)|<\infty$, with integer $Y$ in the last test.

For the first two, bounded minima imply that the comparison is eventually zero; conversely (11) and (5) imply bounded minima. For the third, if escape exists apply (12), and if infinitely many cycles exist use the fixed positive lower contribution to $YF(Y)$ along their minimum sequence from Note 174a. For the last, a failure of finite-cycle/no-escape implies divergence of the truncated first mean by Note 174a, and (11) compares the series to that mean. This does **not** exclude any particular extra cycle in the bounded-minimum case. There is no proof of any of the required signed upper bounds.

The vector form also identifies two types of labels. At a nonunit root $y$ there can be no incoming root flux because every $r(u)$ is a unit; also $r(y)>y$, so (9) reduces exactly to $\nu(y)=-1/y$. At a sufficiently large unit root $y$ which either is fixed by $r$ or has an incoming root $u<y$, its net inflow $\psi(y)$ is nonnegative, and $\mu(y)>0$ by the strict-arrival floor for the unit root itself. Thus $\nu(y)>0$. In particular every sufficiently late suffix minimum on an escaping ray has positive signed pair mass. These facts exhibit the signed transport on the root labels; they do not show that only one root can exist.

For capped means $f_Y(y)=\min(y,Y)$, (9) can be tested equivalently on the corresponding bounded pair weights, $\sum_y f_Y(y)\nu(y)$. Even when the mean might diverge, the error stays **uniformly** bounded because $\sum_y y|E(y)|<\infty$. The weighted comparison equals
$$
       K\sum_y f_Y(y)\mu(y)
        +\sum_{u:m(u)=u}\frac{f_Y(r(u))-f_Y(u)}u+O(1).
$$
This connects the growth in Note 174c to a single type of neighboring odd pair.

## 4. Exact finite controls and limits

Run `python collatz/checks/minimum-adjacency.py`. The code follows classical paths from 8,192 seeds until a repeat or a previously certified finite path, labels their minima, and checks dyadic invariance, the nonunit-to-unit projection, the exceptional nonunit labels and root successors. For explicit nontrivial controls it repeats the same finite procedure for additives 5 and 7; all those sampled paths were certified finite, with 12 and 3 distinct roots respectively, including three nonunit roots for additive 5. The relative-density proof is **only** asserted for the classical rule, not these modified maps.

For the grouping it considers a finite support of odd cores and all of their powers-of-two multiples. Labels are the finite-path minima or, in a separate example, first entry to the odd stopping set $\{1,5,17\}$. There are 16,384 direct checks of dyadic invariance for the latter label. At 12 doubling levels the code compares the leading residue term with an exact geometric remainder, and compares (8)–(9)'s two reciprocal denominators by rational arithmetic. All 24,576 dyadic terms across four supports and the exact grouped pair identities passed; on each support the uncomputed positive affine-correction tail is at most $1.0\cdot10^{-7}$ by a geometric reciprocal-square sum.

The finite supported checks test the algebra and the need for conditional regrouping, not the asymptotic cancellation of genuine infinite labels. They do not give an effective constant in (10), decide a high-barrier comparison, or independently verify Note 106's analytic input. No Lean executable was available and no proof or counterexample is claimed.
