# A recurring factor forces a restriction on growth

31 December 2026 · Working proof · [Checks](../checks/growth.py) · [Research log](../LOG.md)

[Note 011](011-alignment.md) turned a question about repeated meetings into a question about factors. Write every positive site of a shortcut orbit as

$$x_j+1=2^{b_j}3^{c_j}q_j,\qquad \gcd(q_j,6)=1.$$

Could the same $q_j$ occur infinitely often along an escaping path? **We can exclude that if the logarithmic growth rate exists and lies strictly between zero and the largest possible rate.** In this regime even the two exponents $b_j,c_j$ together account for a vanishing fraction of the logarithm of $x_j+1$.

There is no assumption here that all escapes must grow this way. Zero rate, maximal rate and some forms of irregular growth all remain possible under this argument.

## 1. The restriction

Use $T(x)=x/2$ at even inputs and $(3x+1)/2$ at odd inputs. Suppose a positive path $x_j=T^j(m)$ escapes. Write

$$B=\ln2,\qquad \lambda=\ln(3/2),\qquad
g=\liminf_{j\to\infty}\frac{\ln x_j}{j},\qquad
G=\limsup_{j\to\infty}\frac{\ln x_j}{j}.$$

Always $0\le g\le G\le\lambda$, by the one-step bound on $x+1$. If $0<g\le G<\lambda$, we claim

$$\liminf_{j\to\infty}\frac{\ln q_j}{j}
\ \ge\ \max\left(0,\left(1+\frac BG\right)
\frac{g(\lambda-G)}{\lambda-g}-B\right).\tag{1}$$

For $g=G$, the right side is $g$. Since $q_j\le x_j+1$, this implies

$$\frac{\ln q_j}{\ln(x_j+1)}\longrightarrow1,\qquad b_j+c_j=o(j).$$

More generally, if some fixed $q$ recurs, or even $\ln q_j=o(j)$ along a subsequence, then for $0<G<\lambda$ we must have

$$g\le\frac{B\lambda G}{\lambda(B+G)-G^2}<G.$$

This follows from (1) by rearrangement and is automatic at $g=0$. The denominator is positive since $G<\lambda$. This is a necessary amount of fluctuation, with no probability model.

## 2. Before the last odd run

First consider a late even site $x_j=3^c q-1$ with $q$ coprime to 6. Let $K_j$ count odd inputs before $j$ and $M_j=3^{K_j}2^{-j}$. By [Note 010, §2](010-targets.md), $\ln x_j=\ln M_j+O_m(1)$ on the escape. In particular $K_j-c\ge j\log_3 2-O_m(1)$, so there are enough odd inputs to go back through $c$ of them.

Let $i$ be the date of that $c$-th preceding odd input. Let $k$ be the start of the final consecutive odd run into $x_j$, with $r=j-k$. We have $r\le c$ by divisibility. When $c=0$ set $i=k=j$.

For $c>0$, replay the last $j-i$ steps backwards at $-1$ as in [Note 012, §2](012-records.md). The identity is valid without any record hypothesis. The resulting magnitude $s$ satisfies

$$x_i+s=2^{j-i}q,\qquad 1\le s\le 2^{j-i-c}.$$

Consequently $\ln x_i=(j-i)B+\ln q+O(1)$, also true at $c=0$. The magnitudes under the minus map $f(v)=-T(-v)$ first reach 1 at date $k$ in this replay. Indeed the last $r$ odd inverses stay at 1, and the first earlier even inverse, if present, leaves it.

On the part from $i$ to $k$ the minus path is simple. Its gain $M_k/M_i$ is at most an absolute constant. In fact it equals $F/s$, where $F$ is the bounded product of inverse correction factors in [Note 010, §3](010-targets.md). Comparing to the positive path gives the three relations

$$\begin{aligned}
\ln x_i&=(j-i)B+\ln q+O(1),\\
\ln x_k&\le\ln x_i+O_m(1),\\
\ln(x_j+1)&=\ln(x_k+1)+(j-k)\lambda.
\end{aligned}\tag{2}$$

The exact last equality uses the consecutive odd steps. Replacing it by a one-sided growth bound would not justify the next argument.

## 3. Passing to growth rates

Take a subsequence of even dates realizing the lower limit for $\ln q_j/j$ among such dates. Pass to a further subsequence so that $\ln x_j/j\to u$, $\ln x_k/j\to z$, $\ln x_i/j\to w$, and $i/j,k/j$ converge. Call the last two limits $I,J$ respectively. These quantities are bounded. The estimates below remain valid for index ratios tending to zero, by the global one-step bound.

From (2),

$$z\le w\le GI,\qquad z\ge gJ,\qquad u-z=\lambda(1-J).$$

Substitute $J=1-(u-z)/\lambda$ and $u\le G$. Since $g<\lambda$,

$$z\ge \frac{g(\lambda-G)}{\lambda-g}.$$

The first relation in (2) now yields

$$\lim\frac{\ln q_j}{j}=w-(1-I)B\ge(1+B/G)z-B.$$

For an arbitrary odd site $x_n$, follow its $b_n$ odd steps to the even site at $j=n+b_n$. The leftover factor stays unchanged and $\ln q_n/n\ge\ln q_j/j$ for $n>0$. This proves (1) on the entire path.

## 4. How small can a ternary remainder be?

Here assume a limiting rate $g=G>0$, allowing $g=\lambda$. Set

$$\sigma=\frac{g}{g+B},\qquad \Delta_j=\max_{0\le u\le j}|\ln M_u-gu|.$$

Then $\Delta_j=o(j)$. This follows by bounding all sufficiently late errors by $\epsilon u$ and keeping the remaining finitely many errors fixed.

Extend $T$ to signed integers. For a cycle of period $l$ with $p$ odd inputs, define its mean logarithmic multiplier to be $\nu=(p\ln3-lB)/l$. Let $E_g$ be the set of sites on negative cycles with $\nu=g$.

**Claim.** Whenever $1\le c\le K_j$, $x_j\equiv h\pmod{3^c}$ and the nonzero integer $h$ is outside $E_g$,

$$\ln|h|\ \ge\ \sigma c\ln3-C_g\Delta_j-C_0. \tag{3}$$

The constants do not depend on the chosen remainder $h$, which may change with $j$. In particular, if $c$ is at least a fixed positive fraction of $j$, a representative with $\ln |h|=o(j)$ must eventually be one of the finitely many exceptional negative integers. This includes the case of choosing the representative nearest zero. The residue zero is impossible after the first odd departure, since an odd step gives 2 modulo 3 and division by 2 preserves nondivisibility by 3.

**First, isolate possible cycle rates.** A positive cycle has $\nu<0$ by its positive additive offset. On a negative cycle, let $v$ run through the positive magnitudes and $m_0$ be the minimum magnitude. The minus-map product around one lap gives

$$0<\nu=\frac1l\sum_{v\ {\rm odd}}-\ln(1-1/(3v))\le\frac1{2m_0}.$$

Here $-\ln(1-1/(3v))\le1/(3v-1)\le1/(2v)$. Thus cycles with $\nu\ge g/2$ can have only finitely many minima, each determining one cycle. In particular $E_g$ is finite, and there exists $\delta_g>0$ separating $g$ from every different cycle rate. This is an existence statement. We do not need a classification of all negative cycles.

**Now replay at $h$.** Take the suffix starting at the $c$-th previous odd input and ending at $j$, with length $D$. The same reverse branches are legal at $h$ because the difference starts divisible by $3^c$. They give nonzero signed sites, all of the same sign. The gain of the whole suffix satisfies

$$\ln(M_j/M_{j-D})=c\ln3-BD,\qquad
|c\ln3-(g+B)D|\le2\Delta_j.$$

Consequently the log gain is at least $\sigma c\ln3-2(1-\sigma)\Delta_j$.

Split the signed forward path at its **first** visit to $h$. Up to and including that visit the sites are distinct. Its log gain is at most $\ln|h|+C_0$. For positive sites this follows from the positive affine offset. For negative sites multiply the minus-map ratios and use the uniform reciprocal sum in [Note 010, §2](010-targets.md). A possible odd magnitude 1 costs only a fixed factor.

Any remaining part consists of whole laps from $h$ back to $h$. If its length is $L>0$, its log gain is exactly $\nu L$. The same parity interval on the original trajectory gives $|\nu-g|L\le2\Delta_j$. Since $h\notin E_g$, this implies $L\le2\Delta_j/\delta_g$. Its log gain is at most $\lambda L$. Combining the two pieces proves (3) with $C_g=2(1-\sigma)+2\lambda/\delta_g$.

This is a restriction on divisibility by **3** for general offsets. The proof of (1) for $x+1$ also uses the special behavior of powers of 2 at that offset.

## 5. A finite list of exceptions above a specified rate

For $g\ge 1/2000000$, a matching negative cycle must have minimum magnitude at most one million. The [script](../checks/growth.py) follows every odd candidate minimum through that bound until it first returns or first drops below itself. Even candidates drop immediately. A drop excludes that candidate as a minimum. A return identifies the cycle.

| Minimum magnitude | Period | Odd inputs | Odd fraction |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 5 | 3 | 2 | $2/3$ |
| 17 | 11 | 7 | $7/11$ |

These are the only returns in the range. Thus for such a $g$ the exception set in (3) is empty unless the limiting odd fraction $(g+B)/\ln3$ equals one of those three fractions. At equality only the negative cycle with the indicated minimum is relevant.

**Why different shifts need care.** The signed cycle $-5\to-7\to-10\to-5$ has parity word OOE. For every $d\ge1$, a positive path from $2^{3d}-5$ follows $d$ copies of OOE and ends at $3^{2d}-5$. The starting difference from $-5$ guarantees parity agreement, and each block multiplies that difference by $9/8$. So the offset $+5$ can have a very large power of 2 at one end and a very large power of 3 at the other. These are different finite paths. They do not exhibit one escaping orbit.

## 6. Verification and scope

~~~sh
python collatz/checks/growth.py
~~~

Use Python 3.9 or later with assertions enabled. The program uses [align.py](../checks/align.py) and [targets.py](../checks/targets.py). The 500,000 odd candidates required 2,994,937 steps. The longest test took 199 steps at 482817. The script also checks 371,285 signed replays on 500 distinct starting values, including 20,333 with a cycle suffix and 11,014 full replays at $-1$. These are finite checks of the arithmetic. The script also replays the example with offset $+5$ at seven lengths through 512 blocks. It does not verify the limiting arguments.

For related work see [Plasma L982](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g2_divergence/L982_growth_exponent_odd_density/_index.md) on growth and odd density and [L14331](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit/_proof.md) on transporting a terminal word to a signed path at a ternary limit. We make no priority claim.

**Remaining gap.** We have no argument forcing any fixed factor to recur. Even a perfectly regular escape could avoid the small-factor targets altogether. Nor does the calculation of possible negative cycles exclude any undiscovered positive cycle.
