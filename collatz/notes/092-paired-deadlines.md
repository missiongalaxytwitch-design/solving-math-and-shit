# Two deadlines with the same predicted pass rate

1 January 2027 · Conditional arithmetic reduction and a probability estimate · [Exact walk checks](../checks/paired-deadlines.js) · [Log](../LOG.md)

[Note 091](091-clock-windows.md) asks for a lower bound of one half. Here we remove the need to prove any specified absolute pass rate. We compare two tests. The second gives the starts less time to reach 1 but requires fewer successes. If Collatz holds, these two changes exactly balance in the limit. Under the cited assumptions, **a single failing orbit would tip the balance strictly toward the second test**.

## 1. A relative test

Take the shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Partition $[2^m,2^{m+1})$ into blocks of $2^h$ consecutive starts. Use integral $m,h$ with $\sqrt m=o(h)$, $h=o(m)$, for example $h=\lfloor m^{3/4}\rfloor$. Write
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 \sigma_m=\frac{\theta\sqrt m}{2\gamma^{3/2}} .
$$
For a fixed target, count first visits including date zero. A block passes if the required fraction meets the deadline. Round the deadline down and the required number of hits up.

| Test | Deadline in shortcuts | Required fraction |
| --- | ---: | ---: |
| 1 | $m/\gamma-\sigma_m/2$ | $\exp(-m/(8h))$ |
| 2 | $m/\gamma-\sigma_m$ | $\exp(-m/(2h))$ |

Let $C_{10}(m)$ and $C_{01}(m)$ be the proportions passing only test 1 and only test 2 respectively. Let $p$ be the visiting density of the target. Under the arithmetic inputs of Note 091, the difference has a limit satisfying
$$
   \boxed{\quad \tfrac12 D\,p(1-p)
       \le \lim_{m\to\infty}(C_{01}(m)-C_{10}(m))
       \le D\,p(1-p) \quad}                                            \tag{1}
$$
for the explicit positive constant $D$ in §2. The tests need no adjustment based on $p$.

For target 1, $p>0$ and $p=1$ exactly when Collatz holds under those inputs. Thus it would suffice to show
$$
                  C_{01}(m)\le C_{10}(m)+o(1)                           \tag{2}
$$
on **any unbounded sequence** in this regime. The error is absolute. The theorem supplies the opposite inequality up to $o(1)$.

For comparison, target 5 must give a strictly positive difference. The [visiting-density bound for 5](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L916-L933) uses the fact that the predecessors of 5 and of 32 are disjoint and both have positive density. A proposed proof of (2) applying equally to either target would fail this control. The ability to return to 1 after reaching it is one distinction worth testing.

## 2. A bound for adding starting points

Keep the arithmetic limit first. More generally at $L>0$ and fixed real $s$ use
$$
     \text{deadline } m/\gamma-(L/2+s)\sigma_m,\qquad
     \text{fraction } \exp(-L^2m/(8h)).
$$
In [Note 091 (2)](091-clock-windows.md) take $A=L^2/8$. Translating the Brownian interval and the cutoff together by $L/2$ shows that the limiting pass probability is
$$
       B_p(L,s)=1-\mathbb E(1-p)^{N_L},\qquad 0^0=1 .
$$
Here $N_L$ counts distinct time-one endpoints at or below $-s$ from a dense set in $[0,L]$ including its ends. Use standard Brownian motions coalescing on contact. Give each distinct endpoint an independent mark with probability $p$. At $L=0$ we use just one motion, so $B_p(0,s)=p\,t$ with $t=\Phi(-s)$ and $\Phi$ the standard normal distribution function. This zero-length value is a Brownian convention only.

Use the standard normal density $\phi$. Define
$$
 \begin{aligned}
 I(v)&=\int_{x<y\le-v}(y-x)\phi(x)\phi(y)\,dx\,dy,\\
 M(L,s)&=\int_0^L I(s+a)\,da,\qquad
 D=M(2,0)-M(1,0)>0.
 \end{aligned}                                                           \tag{3}
$$
For any $0\le L_1<L_2$ write $\Delta$ for the value at $L_2$ minus the value at $L_1$ with $s$ fixed. We will show
$$
   p(1-p)(1-t)\Delta M\ \le\ \Delta B_p\ \le\ p(1-p)\Delta M.          \tag{4}
$$
In particular (1) follows at $s=0,L_1=1,L_2=2$. For the **difference of probabilities** the common passes cancel. Translating separately to compare the two marginal laws does not assert that the two tests on an actual block are nested.

## 3. Proof of the probability estimate

This part concerns only Brownian motions. Start with a finite ordered mesh containing $0,L_1,L_2$. Read it from left to right. The first motion contributes an endpoint below or at the cutoff with probability $t$. A subsequent point $b$ with predecessor $a$ contributes one precisely when
$$
                      U(a)<U(b)\le -s ,
$$
where $U$ denotes the final position. This uses order preservation. When the event occurs, all earlier points also end below or at the cutoff. Work with the same mesh restricted to $[0,L_1]$ for the shorter interval.

**Count new endpoints.** By consistency of coalescing motions under restriction, use just the pair $a,b$. Before contact they are independent. For $x<y$, reflection at their first contact gives the density of their distinct endpoints
$$
       \phi(x-a)\phi(y-b)-\phi(y-a)\phi(x-b).
$$
Indeed, exchanging their continuations after meeting identifies the paths lost to collision with the paths ending in reversed order. Set $b=a+\delta$. Dividing by $\delta$ and taking $\delta\downarrow0$ gives
$$
                    (y-x)\phi(x-a)\phi(y-a).
$$
For $a,b$ in a fixed compact interval the first two derivatives in $b$ are bounded by a polynomial in $|x|+|y|$ times $C e^{-(x^2+y^2)/4}$. Thus integrating over $x<y\le-s$ gives $\delta I(s+a)+O(\delta^2)$ for the pair probability, uniformly in the interval. Summing and refining the mesh gives $\mathbb E N_L=t+M(L,s)$ and expected increment $\Delta M$. Nested meshes give increasing counts with finite limiting means. Their increments converge in mean by taking the difference. The endpoint sets are unchanged by adding any fixed countable set as in [Note 091 §3](091-clock-windows.md).

**Control the rank.** A new endpoint contributed by an edge $a,b$ has rank at least two in order from the left. It has rank at least three exactly when
$$
                   U(0)<U(a)<U(b)\le-s.
$$
For $a=0$ this is impossible. For $a>0$ restrict to the three indicated paths. Up to their first meeting they are independent motions. Drop the condition that the first avoids the other two, keeping only that it ends below or at the cutoff. The probability is at most $t$ times the two-path probability for that edge. Thus at least a fraction $1-t$ of the **expected** increment consists of rank-two contributions.

Conditional on the motions, an endpoint of rank $j$ contributes $p(1-p)^{j-1}$ to the probability of a first marked endpoint by the cutoff. For an edge added to the right of $L_1$ this is at most $p(1-p)$ and is exactly that when $j=2$. This proves (4) on passing to the limit. Only the marginal arithmetic laws from Note 091 are needed.

### A refinement for short intervals

One can improve $1-t$ in (4) to
$$
                   1-t+e^{L_2s+L_2^2/2}\Phi(-s-L_2).                    \tag{5}
$$
For three ordered endpoints $x<y<z$ and starts $0<a<b$, set
$$
 A=y-x,\qquad B=z-y,\qquad u=e^{-aA},\qquad v=e^{-(b-a)B}.
$$
The density of the three paths without contact is the determinant of the three Gaussian transition densities, by the same reflection argument. In the signed sum over permutations, trajectories with a collision cancel in pairs by exchanging continuations of the first pair meeting. Dividing by the independent density, the determinant expands to
$$
        (1-u)(1-v)-uv(1-e^{-(b-a)A})(1-e^{-aB})\le(1-u)(1-v).
$$
The last factor $1-v$ accounts for pair avoidance at the right edge. The first factor, integrated over $x<y$ with density $\phi(x)$, gives
$$
    \Phi(y)-e^{-ay+a^2/2}\Phi(y-a).
$$
By its integral form this is increasing in $a$ and $y$. At $a=L_2,y=-s$ it equals $t-e^{L_2s+L_2^2/2}\Phi(-s-L_2)$. Use this improved triple bound in the rank argument to obtain (5).

## 4. Size of the effect

Integrating first in $x$ in (3), then integrating by parts in $y$, gives
$$
 I(v)=\frac{\operatorname{erfc}(v)}{2\sqrt\pi}-\phi(v)\Phi(-v).
$$
In detail the inner integral before multiplying by $\phi(y)$ is $y\Phi(y)+\phi(y)$. The outer integral is $2\int_{-\infty}^{-v}\phi(y)^2\,dy-\phi(v)\Phi(-v)$. Therefore
$$
 M(L,s)=G(s)-G(s+L),\qquad
 G(v)=\phi(v)^2-\frac{v}{2\sqrt\pi}\operatorname{erfc}(v)
                         -\tfrac12\Phi(-v)^2 .
$$
Indeed $G'=-I$. This gives $D\approx0.001574$. Even at $p=1/2$, the limiting difference in (1) is below $0.0004$. A finite excess well above this size cannot be read as an estimate of a limiting failure density.

Two consequences clarify the distinction between the first possible hit and later chances.

* **Small change of threshold.** At fixed $s$, take $L_1=0$ and $L_2=L\downarrow0$. The factor (5) tends to one, so
$$
             B_p(L,s)=p\,t+p(1-p) I(s)L+O_s(L^2).
$$
The error follows from smoothness in (3) and (5).
* **Very early deadline.** At fixed $L>0$, let $s\to+\infty$ after taking the arithmetic limit. Then
$$
     B_p(L,s)=p\,t+
      \frac{p(1-p)t^2}{4s^2}\big(1+O_L(s^{-2})\big).
$$
Indeed, in (3) put $a=u/s$, $y=-s-a-w/s$, $x=y-v/s$. This gives
$$
 M(L,s)=\frac{\phi(s)^2}{s^4}
 \int_{0}^{sL}\!\int_0^\infty\!\int_0^\infty
 v e^{-2u-2w-v}
 e^{-((u+w)^2+(u+w+v)^2)/(2s^2)}\,dv\,dw\,du .
$$
Omitting the second exponential and extending the $u$ integral to infinity gives $1/4$ for the integral. The error is $O(s^{-2}+e^{-2sL})$ by $1-e^{-x}\le x$ for $x\ge0$. Use $t=\phi(s)s^{-1}(1+O(s^{-2}))$ by integration by parts and (4) with $L_1=0$.

**What a failure would force.** If $n$ is the least start missing 1, (1) and [Note 044 §§1–4](044-heads.md) imply
$$
 \frac{c}{n}\ \le\ \lim_m(C_{01}(m)-C_{10}(m))\ \le\ C n^{-1/42}
$$
for some absolute positive constants under the stated mass comparisons. Indeed a failed representative at most $2n$ contributes at least a constant times $1/n$ in the limiting landing law. Conversely every failed representative is at least $n$, so sum the reciprocal tail there. The factor $p$ is bounded below by the fixed positive mass at 1. No effective arithmetic convergence rate for these pass probabilities is assumed.

## 5. Checks and limitation

Run **node collatz/checks/paired-deadlines.js**. The first check evolves coalescing simple symmetric walks from $0,2,4,6,8$ with integer path weights through nine steps. The two-unit spacing prevents crossings without meeting. It compares increments with a separate reflection count, checks the rank estimate and tests (4) in the discrete model using the corresponding one-path cutoff probability and expected increments. All 4,500 comparisons passed and 2,160 increments were strictly positive. This is a finite analogue. The proof above is for continuous paths.

The second check runs both arithmetic tests directly. At $m=16$ the deadlines are 60 and 43 shortcuts. The table counts blocks.

| Target | $h$ | Total | Neither | Only 1st | Only 2nd | Both |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | 4,096 | 2,162 | 349 | 1,153 | 432 |
| 5 | 4 | 4,096 | 1,989 | 319 | 1,319 | 469 |
| 1 | 6 | 1,024 | 849 | 18 | 136 | 21 |
| 5 | 6 | 1,024 | 776 | 12 | 219 | 17 |
| 1 | 8 | 256 | 253 | 0 | 3 | 0 |
| 5 | 8 | 256 | 247 | 0 | 9 | 0 |

At $h=4$ both exclusive events occur for target 1. The difference is far larger than the upper bound on the **limit**, so a pointwise inclusion of blocks or a finite-scale use of (1) would be unjustified.

**Remaining problem.** Prove (2) for target 1 using information specific to its basin, or find an actual exception. A promising comparison must explain why the target-5 control is allowed to have a positive excess. None of the probability estimates here forces $p=1$.
