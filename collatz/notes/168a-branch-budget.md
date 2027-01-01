# A disjoint-branch budget for the cumulative odd loss

1 January 2027 · Density-dependent bounds for escapes and cycles · [Checks](../checks/branch-budget.py) · [Log](../LOG.md)

The unused even predecessor at each odd shortcut departure carries a separate portion of the density of that orbit's component. On an escaping ray these portions cannot overlap. This gives a quadratic improvement on the small-escape comparison in [Note 116 §3](116-components.md), using a deterministic allocation rather than the entropy exponent of a distinct segment. It also gives a finite-prefix test applicable to either type of failure. Neither result excludes all failures.

## 1. Inputs and scope

Write $T(2v)=v$, $T(2v+1)=3v+2$. Let $B(v)=\{x>0:T^k x=v\text{ for some }k\ge0\}$, and let $E$ be one forward-meeting component (the meeting dates need not agree). Write $d(E)$ for its natural density and $\underline d$ for lower natural density. A unit means $3\nmid v$.

The only density inputs for the branch bound are

$$
 \underline d(B(v))\ge c/v\quad(3\nmid v),\qquad d(E)\text{ exists},                 \tag{1}
$$

with an absolute constant $c>0$. For the first use [Note 106 §7](106-layer.md), with a fixed tilt and the lower bound on first visits in the upper half. This applies to all units above its fixed threshold; for the finitely many smaller units one may pass to $2^k v$ above the threshold and reduce $c$, since $B(2^k v)\subseteq B(v)$. For the second use the limiting tilted-head law of [Note 108 §§2–3](108-slopes.md), as applied to invariant sets in [Note 116 §1](116-components.md). See also Valbuena's [basin-density manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex) and its [project statement of the uniform unit lower bound](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/README.md). We use (1) as a stated dependency; this note does not reprove the renewal estimates or independently build the external Lean project. The set identities below do not need those estimates. Where we mention individual basin densities, their existence is an extra input (as in the cited basin-density manuscript); the main inequalities only use (1).

## 2. The disjoint branch lemma

The positive predecessors of $z$ are $2z$ and, when $z\equiv2\pmod3$, $(2z-1)/3$. For a forward edge $y\to z$ call the other predecessor, if it exists, the spare $a$. In particular for odd $y$ the spare is $a=3y+1$, always a unit.

Let $x_i=T^i x$ be an escaping ray, so all $x_i$ are distinct. At each edge choose at most its one spare $a_i$. No spare lies on the ray: if $a_i=x_j$, the equality $x_{j+1}=x_{i+1}$ gives $j=i$, impossible. The sets $B(a_i)$ are mutually disjoint. Indeed any common ancestor forces one of the two spares to lie on the forward path from the other, which after its first step is on the ray. Also $B(a_i)$ and $B(x_0)$ are disjoint, since neither target can reach the other. All these sets lie in $E$. In any finite collection of unit spares, divide the disjoint counting inequality by the cutoff and pass to lower limits, using (1). Then take the supremum over finite collections. This proves

$$
 \boxed{c\sum_{i:\ a_i\text{ exists},\ 3\nmid a_i}\frac1{a_i}
 \le d(E)-\underline d(B(x)).}                                      \tag{2}
$$

There is a useful exact local version whenever $z$ is not periodic:

$$
 B(z)=\{z\}\ \sqcup\ B(y)\ \sqcup\ B(a).                          \tag{3}
$$

Omit the last term when the other predecessor does not exist. A first hit to $z$ necessarily uses one of the two predecessors, and if either predecessor's forward path could revisit a predecessor or $z$ this would make $z$ periodic. This proves (3) even before taking densities. If the individual densities $d_v=d(B(v))$ exist, it gives $d_z-d_y=d_a$. Along an escaping ray the basins $B(x_i)$ increase and their union is $E$. In general the density of such a union need not equal the limit of densities. Here it does by the tilted-head law: for any finite collection of heads in $E$, every head in the collection reaches some $x_i$ and hence the same sufficiently late $x_n$; all starts assigned those heads reach $x_n$. The sum of their limiting masses can approach $d(E)$ arbitrarily closely. Thus $d_{x_i}\uparrow d(E)$ under these density inputs. This also explains the budget for every tail of the ray.

## 3. The quadratic comparison

Put

$$
 Z(x)=\prod_{i:\ x_i\text{ odd}}\left(1-\frac1{3x_i+1}\right).
$$

This is the reciprocal growth correction already used in Notes 116 and 139. Equation (2) restricted to odd departures bounds $S(x)=\sum_{i:\ x_i\text{ odd}}1/(3x_i+1)$. Since $0<w\le1/4$ implies $-\ln(1-w)\le4w/3$, the product is positive on escape, with

$$
 1-Z(x)\le S(x)\le (d(E)-\underline d(B(x)))/c,
 \qquad Z(x)\ge \exp(-4d(E)/(3c)).                              \tag{4}
$$

The first inequality is the finite-product union bound followed by a limit. The same argument holds starting at any later site. If $E$ is an escaping component, use the representation in Note 116 §3 applied to $E$,

$$
 \Lambda(E)=\lim_{X\to\infty}\frac1{\ln X}\sum_{x\le X,\ x\in E}\frac{Z(x)}x.
$$

Partial summation gives logarithmic density $d(E)$, so (4) implies

$$
 0\le d(E)-\Lambda(E)\le d(E)^2/c.
$$

Write $e$ for the total natural density of escape and $\Lambda$ for the global remainder in Note 116. The countable tilted-head law and nonnegative sum for $\Lambda$ give

$$
 \boxed{0\le e-\Lambda\le c^{-1}\sum_{E\ \mathrm{escaping}}d(E)^2\le e^2/c.}       \tag{5}
$$

Moreover $\Lambda\ge e\exp(-4e/(3c))$ by (4); in particular $e\le\exp(4/(3c))\Lambda$, and $e-\Lambda=O(\Lambda^2)$. Thus the relative discrepancy tends to zero linearly as either density becomes small. Note 116's prior estimate had exponent $1+\kappa$ with $\kappa\simeq0.05$. Unlike that comparison, (5) can allocate its error separately to each component. It does not supply an upper bound tending to zero for $\Lambda$ itself. It gives no decision procedure for escape.

## 4. Finite prefixes and cycles

A finite prefix $x_0,\ldots,x_t$ of pairwise distinct sites need not escape. Among its spares, at most one can lie anywhere on the full forward orbit. Indeed, if the spare at edge $i$ lies on that orbit, the target $x_{i+1}$ must be periodic: the spare's occurrence cannot be earlier in the prefix than $x_t$, by pairwise distinctness and uniqueness of the indicated successor. If $x_i$ is also periodic, its successor has a unique predecessor on the cycle, excluding the spare. Thus such an edge must be the unique entrance from nonperiodic to periodic sites. All the other spare basins are disjoint by the same path argument as before (after one step every spare joins the full forward orbit).

Let $S_t$ be the sum of $1/a$ over all the unit spares in the prefix and $m_t$ their largest reciprocal (zero for an empty list). Even without knowing which case occurs,

$$
                 c(S_t-m_t)\le d(E).                              \tag{6}
$$

If $p$ is the density of success, a failing start belongs to a component of density at most $1-p$. Hence any certified $p\ge L$ together with $c(S_t-m_t)>1-L$ would certify that this start eventually reaches 1. No effective numerical value of $c$ is supplied here; using this test numerically requires a justified explicit lower constant. Nor is a uniform lower bound on $S_t-m_t$ proved for all starts. This is a one-sided criterion, not a cutoff for all orbits.

For one lap of any cycle every spare is off the cycle, and their basins are disjoint. If the lap uses $t$ shortcut steps and $J$ odd departures, the return identity is

$$
 t-\theta J=\frac1{\ln2}\sum_{y\text{ odd in lap}}-\ln(1-1/(3y+1)),\qquad \theta=\log_2 3.
$$

Consequently $0<t-\theta J\le4d(E)/(3c\ln2)$. Distinct cycles lie in disjoint components, and for any finite family of nontrivial cycles the sum of these positive defects is at most $4(1-p)/(3c\ln2)$; the bound extends by monotone summation. We have no lower bound on these defects adequate to exclude arbitrary additional cycles.

## 5. Reproduction and limitations

Run `python collatz/checks/branch-budget.py --cutoff 262144`. The checker uses exact integer orbit memberships (with independent direct forward replay of a sample of starts) and rational arithmetic for the product inequality. It checks (3) at each nonperiodic target on five paths into the known cycle, disjointness of the unit spare basins from one another and from the initial basin, and the unique on-orbit spare exception at $4\to2$. It also verifies disjointness of the other spares when that entry is included. Counts below are restricted to starts through the specified cutoff; the exact reciprocal quantities are rounded for display.

| Start | Edges before entry into 2 | Unit spares before entry | Sampled starts hitting these spares | Odd reciprocal sum | 1 minus finite product |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 27 | 68 | 44 | 262004 | 0.178902 | 0.165867 |
| 703 | 106 | 70 | 260476 | 0.187333 | 0.173518 |
| 871 | 111 | 71 | 261466 | 0.143929 | 0.136007 |
| 6171 | 163 | 107 | 261896 | 0.172547 | 0.160450 |
| 77031 | 219 | 148 | 261939 | 0.208450 | 0.191503 |

All assertions passed both at 65,536 and 262,144. These are finite controls on paths that reach 1, not evidence of an escaping component or an estimate of the asymptotic constant. The open target is still a uniform argument forcing zero mass for all failures, or an actual verified failing orbit.
