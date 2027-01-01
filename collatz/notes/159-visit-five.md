# Reading the fate of a small start from visits to 5 far away

1 January 2027 · Conditional result and finite controls · [Checks](../checks/visit-five.js) · [Log](../LOG.md)

Change one edge of the shortcut Collatz map. Make 5 a fixed point. A path is now marked if it lands at 5, which is the same as asking if the original path visits 5. For example 5 and 85 both reach 1 under the original rule, but only the former is marked.

Can we use just that distinction on very large inputs to read whether a small integer reaches 1 under the original rule? We obtain a conditional yes, with an important limitation. The rule works in a limit. **There is no known safe finite cutoff here.** Unlike the common endpoint in [Note 158](158-shifted-blocks.md), a single observed match does not certify success.

## 1. An experiment with a deadline

Use $T(2x)=x$, $T(2x+1)=3x+2$. For an integer $k\ge3$ set
$$
            Y=2^{k^2},\qquad t=20k,\qquad D=32(k^2+t+1).
$$
Choose $u$ uniformly in $[Y,2Y)$ and put $h=2^t u$. For $a=-1$ or $1\le a\le2^k$, let $V_a$ be one if the path from $h+a$ visits 5 by date $D$ and zero otherwise. Compare each $V_b$ with $V_1$. Use the left neighbor for calibration.
$$
               R_k(b)=\frac{\Pr(V_b\ne V_1)}
                            {\Pr(V_{-1}\ne V_1)} .
$$
If the denominator vanishes take the ratio to be zero. It will be bounded away from zero for all sufficiently large $k$ under the inputs below.

Write $J_t(b)$ for odd departures through the first $t$ steps, $\tau(b)$ for the first visit to 1, allowing infinity, and $\gamma=1-\frac12\log_2 3$. We obtain uniformly over $1\le b\le2^k$,
$$
 \boxed{\displaystyle
 R_k(b)=
 \frac{\operatorname{erf}(\sqrt\gamma\,|J_{20k}(b)-10k|/k)}
      {\operatorname{erf}(10\sqrt\gamma)}+o(1).}                     \tag{1}
$$
Here $\operatorname{erf}(x)=(2/\sqrt\pi)\int_0^x e^{-s^2}\,ds$. The absolute error in (1) need not be small relative to a vanishing numerator.

**Consequences.** For every sufficiently large $k$, simultaneously for the indicated $b$,
$$
 \begin{aligned}
      \tau(b)\le k/2 &\ \Longrightarrow\ R_k(b)<1/3,\\
      \tau(b)>20k   &\ \Longrightarrow\ R_k(b)>1/3 .
 \end{aligned}                                                       \tag{2}
$$
In particular, for fixed $b$ the bit $\mathbf1_{\{R_k(b)<1/3\}}$ eventually gives exactly its success label. One way to settle Collatz with this experiment would be to show that for arbitrarily large widths $H$ there are arbitrarily large $k$ with $R_k(b)<1/3$ for every $1\le b\le H$. We do not have that bound.

For the first implication, after hitting 1 a path alternates between 1 and 2, so the absolute count gap is at most $k/4+1$ in this case. For the second, the proof of [Note 158 §2](158-shifted-blocks.md) gives $J_{20k}(b)>11k$. We have $2/5<\sqrt\gamma<1/2$. In the first case the limiting upper bound for the ratio is at most
$$
        \frac{\operatorname{erf}(1/8)}{\operatorname{erf}(1)}
        \le\frac{1/8}{1-1/3}=\frac{3}{16}.
$$
In the second the lower bound is at least $\operatorname{erf}(2/5)>1/3$, using $e^{-s^2}\ge1-s^2$. Both inequalities leave room for the error in (1).

## 2. Why 5 can serve as a reference

For the permanent mark $f(x)=\mathbf1_{\{\text{the path from }x\text{ visits }5\}}$ we have $f(Tx)=f(x)$ except at 5 itself. We use the following inputs from a [pinned Plasma manuscript](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c). They are external dependencies. We have not independently verified their proofs.

* [Passing through five](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L916-L925) gives a natural mean $\rho$ strictly between zero and one. Thus the mark has positive variance even if every start reaches 1.
* [Permanent disagreement and changes of a mark](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L954-L1093) give the following comparison. Take two different formulas $x,3^d x+I$ with $d\ge0$ integral, $I$ integral. Sample $1\le x\le X$ in a prescribed class modulo $3^\ell$, requiring the second argument positive. For $B=\log_2 X$, $d=O(\sqrt B)$, $\log(2+|I|)=o(B)$ and $\ell=o(B)$, the probability of different marks is
$$
         2\rho(1-\rho)\operatorname{erf}(L_{d,I}\sqrt{\gamma/B})+o(1).
$$
The version allowing the parameters to vary matters here.
* [The fair count bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L746-L765) gives $0\le L_{d,I}-d\ll\sqrt{\log(2+|I|)}$. The constant $L_{d,I}$ is the limiting expected absolute adjusted count gap in [Note 157](157-mixtures.md).
* [The odd residue comparison and its proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L1064-L1100) allow the deadline in §3.

All first $t$ steps from the translated inputs stay above 5. At date $t$ their sites are
$$
          3^{10k}u+1,\qquad 3^{20k}u-1,\qquad
          3^{J_t(b)}u+T^t b,
$$
for offsets $1,-1,b$ respectively. The negative offset uses the signed identity $T(-1)=-1$ in the affine calculation only. Every actual trajectory is positive.

Compare either of the last two with the first. Use the smaller slope for $x$, so the slope ratio is $3^d$ where $d=10k$ or $|J_t(b)-10k|$. The smaller slope is $3^\ell$ with $\ell\le20k$. Since $T^t b\le 2^t b\le2^{21k}$, both its intercept and $|I|$ are at most $2^{O(k)}$.

The sample for $x$ is an interval in one ternary residue class. Subtract the prefix ending just before its first member from the prefix ending at its last. Both endpoints have $\log_2 X=k^2+O(k)$, and the two prefix lengths in the class are $(1+o(1))Y$ and $(2+o(1))Y$, respectively, even after enforcing positivity of the second formula. Hence in either prefix
$$
           L_{d,I}\sqrt{\gamma/B}=\sqrt\gamma\,d/k+o(1).
$$
The subtraction preserves the absolute $o(1)$ error in the probability. Identical formulas give zero directly. These estimates apply along every admissible choice $b=b(k)$ and hence uniformly. This proves (1) for permanent marks, with the common positive factor $2\rho(1-\rho)$ cancelling in the ratio.

## 3. Why the clock can stop

Here are details for replacing an eventual visit by a visit by date $D$. We need only $o(1)$ error on each arm.

Write $v$ for its site at the restart, of the form $q u+c$, where $q=3^\ell$ and $|c|\le2^{O(k)}$. As $u$ varies, $v$ occupies one residue class in the interval $[qY+c,2qY+c)$ of length $Z=qY$. We have $v\asymp Z$, $q=Z^{o(1)}$ and $\log_2 Z=k^2+O(k)$.

Set $j=\lceil(\log_2 Z)/4\rceil$. Throughout the full interval, the first $j$ shortcuts from $v$ cannot reach 5 since no step more than halves a site. Hence the event of reaching 5 eventually but missing the deadline is a function of $T^j v$, with remaining budget $D-t-j$. The [residue lemma, item (i)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p07_machinery/ternary_digits.tex#L634-L657) compares the law of the delayed site in this odd residue class to its law on the full interval with $o(1)$ total variation error. This step is for a varying event. Convergence of the mean of a single fixed mark alone would not justify it.

On the full interval use the earliest minimizer $\Lambda(v)$ of $2^{i/16}T^i v$ from [Note 108 §2](108-slopes.md), writing $\Lambda$ for the site there. Its date is at most $16\log_2 v$. The limiting law of this site is tight, also on these intervals by comparison with a prefix of comparable length. For fixed $r$, the finitely many sites at most $r$ that ever hit 5 have a finite maximum first hit time. For sufficiently large $k$ the remaining budget $D-t-16\log_2 v$ exceeds that maximum. A missed eventual visit therefore requires $\Lambda(v)>r$. Let $k$ tend to infinity and then $r$ to infinity. The miss probability goes to zero. This proves the deadline replacement and (1).

There is a simpler check in one direction. If a fixed $b$ succeeds, the two restarted formulas for $1,b$ have bounded exponent difference and intercepts 1 or 2 once $k$ is large. Apply [Note 158 §3](158-shifted-blocks.md) to the $k^2$ fresh bits of $u$. With probability $1-O_b(1/k)$ they synchronize by then, and neither can have visited 5 earlier during those steps since its initial size is at least $3^{10k-O_b(1)}Y$. The common deadline gives identical observations afterward. This upper bound for the **numerator** needs none of the external asymptotics.

## 4. A false alarm on the number 2

Run `node collatz/checks/visit-five.js`. In the first two rows the script checks **every** anchor. Later rows use 1,024 deterministically spaced anchors for illustration only. Entries count disagreements with the offset $+1$. The script checks selected paths again from their full translated starts, a step at a time.

| $k$ | Anchors checked | Offset $-1$ | Offset 2 | Offset 5 | Offset 27 |
|---:|---:|---:|---:|---:|---:|
| 3 | 512 | 57 | 23 | 30 | outside range |
| 4 | 65,536 | 7,612 | 2,828 | 3,716 | outside range |
| 6 | 1,024 | 114 | 42 | 46 | 70 |
| 10 | 1,024 | 118 | 22 | 33 | 66 |
| 16 | 1,024 | 120 | 24 | 35 | 58 |
| 24 | 1,024 | 138 | 15 | 33 | 44 |
| 40 | 1,024 | 106 | 17 | 19 | 28 |
| 64 | 1,024 | 120 | 8 | 11 | 16 |

In particular $R_4(2)=2828/7612>1/3$, though 2 reaches 1 immediately. The later subsamples give no certified estimate of the full ratios.

The novelty sought here is a way to read the success sequence from a different observation at distant inputs. The calculation is not a shortcut for testing an individual start. The missing step is a bound on the disagreements with 5 strong enough to force a pass for every fixed offset. Equation (1) makes clear how much information about the original odd counts such a bound would contain.
