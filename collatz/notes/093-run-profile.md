# When does the number of runs peak?

1 January 2027 · Conditional criterion and exact recurrence · [Check the counts](../checks/run-profile.js) · [Log](../LOG.md)

[Note 092](092-paired-deadlines.md) compares two tests on blocks. There is a simpler statistic using only **neighbors**. Give each starting number a 1 if it has reached the target by date $t$ and a 0 otherwise. Count the changes along the row of bits. Under the stated arithmetic inputs, Collatz holds exactly when a certain central date is asymptotically optimal for producing changes. Any failing orbit would move the peak later on the scale of the standard deviation.

## 1. Two finite counts

Use $T(2x)=x$, $T(2x+1)=3x+2$. For target 1 let $\tau$ denote first visit time including zero and use infinity on avoidance. Define
$$
 f_t(x)=\mathbf 1_{\{\tau(x)\le t\}},\qquad X=2^m,\qquad
 V_m(t)=\sum_{x=X}^{2X-1}|f_t(x)-f_t(x+1)|.
$$
We include the edge to $2X$. Each run of ones contributes two changes except for the missing outer edges of runs touching the ends.

Take integral $m\to\infty$ and define
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 d_m=\frac{\sqrt m}{2\sqrt\gamma},\quad \sigma_m=\frac{\theta d_m}{\gamma},
 \qquad t_m(u)=\left\lfloor m/\gamma+u\sigma_m\right\rfloor .
$$
Under the inputs below the following are equivalent.

1. Every positive integer reaches 1.
2. Along an unbounded sequence of $m$,
$$
             V_m(t_m(1))\le V_m(t_m(-1))+o(X/\sqrt m).                \tag{1}
$$
3. Along an unbounded sequence, the count at $t_m(0)$ divided by the largest count over integer dates from $t_m(-1)$ to $t_m(1)$ tends to 1.
4. Along an unbounded sequence, a maximizing date on that same interval differs from $m/\gamma$ by $o(\sqrt m)$.

All tests here are finite at a given height. None has been verified along an unbounded sequence. In (1) the two deadlines are symmetric about the center before rounding. A slowdown in the growth of the number of changes is insufficient. The excess at the later deadline must be negligible on the indicated scale.

## 2. Inputs

We use the December 27 Plasma result [L16115, equations (1)–(3)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index.md) and its [high-prefix bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_proof.md#L351-L380). [L14417](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_index.md) studies when comparison at finite deadlines recovers permanent disagreement in **visiting 1**. Our statistic keeps deadlines in the central window, where two eventual visitors can give different answers. Our deductions are conditional on the manuscript inputs. We have not independently verified their whole proof chains.

Let $p$ denote the natural visiting density for the chosen target, 1 or 5. For $x$ uniform in the octave, let $J_t(x)$ count odd departures before $t$. Say the pair $x,x+1$ has joined if it has ever had the same site and the same count on a common date. This is a stronger requirement than visiting a common site. Let $A$ be the event of never joining. Define
$$
    L=\lim_{j\to\infty}\mathbb E_{\rm fair}
                   |J_j(x+1)-J_j(x)|,\qquad 1\le L<\infty ,
$$
where the expectation uses uniform low $j$ bits. The needed statements are as follows.

* With $N=\lfloor m/\gamma\rfloor$, $\Pr(A)\sim 2L/\sqrt{\pi N}$. For $n=\lfloor(m-m^{0.90})/\gamma\rfloor$ and $n'=n-\lceil4m^{0.60}\rceil$, the probability of remaining separate through $n'$ has that same asymptotic.
* Conditional on $A$, the two centered counts $(2J_n-n)/\sqrt N$ have limiting joint density
$$
             \frac{\sqrt\pi}{2}|v-w|\phi(v)\phi(w)
$$
on the plane, where $\phi$ is the standard normal density. Independently of these coordinates, the two eventual visiting indicators converge to independent Bernoulli variables with parameter $p$. Both targets give a label invariant outside a fixed finite set.
* On the same conditioning, first visits to $[1,K]$ have times $N+\theta r\sqrt N/(2\gamma)+o_{\Pr}(\sqrt N)$ on the row with centered count $r$, in the successive limits $m\to\infty$, $K\to\infty$, including a vanishing probability of a missing visit. On an eventual hit of our target, for $K$ at least the target, the extra time after that first entry is at most the maximum finite target time among integers through $K$. This is a fixed finite number for each $K$. Consequently on hits the normalized target time $(\tau-m/\gamma)/\sigma_m$ differs from the corresponding centered count by $o_{\Pr}(1)$ conditionally on $A$, in the sense of a vanishing joint probability of a hit and an error.
* For target 1, $p>0$ and any failure implies $p<1$ by positive mass of each component in L16115. For target 5, $0<p<1$ by the [disjoint predecessor sets of 5 and 32](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L916-L933).

The states on the joining event require a separate estimate. By the first item the probability of joining eventually but after $n'$ is $o(1/\sqrt m)$. By the high-prefix bound, except on a set of size smaller in probability than every fixed inverse power of $m$, each row has $|J_j-j/2|\le m^{0.6}$ through $n'$. Use exponent $0.8$ for the height reserve, since $m-\gamma j\ge m^{0.90}$ there. The shifted octave for $x+1$ costs at most $1/X$ in total variation. On these good prefixes,
$$
        \log_2 T^j x\ \ge\ m-j+\theta J_j(x)
                      \ \ge\ m^{0.90}-\theta m^{0.6},
$$
and likewise for $x+1$. Thus neither hits before joining if they join by $n'$. The contribution to any deadline difference from pairs outside $A$ is $o(1/\sqrt m)$ **uniformly** in the deadline.

## 3. The profile and its maximum

With $\Phi$ the standard normal distribution function, put
$$
    Q(u)=\int_{v<w\le u}(w-v)\phi(v)\phi(w)\,dv\,dw
       =\frac{\Phi(\sqrt2 u)}{\sqrt\pi}-\phi(u)\Phi(u).
$$
This is $I(-u)$ from [Note 092 §4](092-paired-deadlines.md). Uniformly for $u\in\mathbb R$,
$$
 \boxed{\displaystyle
     \frac{d_m}{X} V_m(t_m(u))
       = L\big[p\phi(u)+2p(1-p)Q(u)\big]+o(1).}                       \tag{2}
$$

On $A$ sort the two limiting time coordinates as $v<w$. Their density on that half-plane is $\sqrt\pi(w-v)\phi(v)\phi(w)$. There are two contributing cases.

* With $v\le u<w$, only the earlier coordinate can count. The probability that it does is $p$. The integral of $(w-v)\phi(v)\phi(w)$ on this region is $\phi(u)$ by integrating the two terms separately.
* With $v<w\le u$, both coordinates are eligible. Exactly one counts with probability $2p(1-p)$. The integral is $Q(u)$.

Multiply by $\sqrt\pi\,d_m\Pr(A)\to L$ and apply the last estimate of §2. For uniformity, express the probability of exactly one hit as the sum of the two single-hit probabilities minus twice the probability of both. These three subdistribution functions conditional on $A$ are monotone in $u$. Each converges to a continuous limit at every real $u$, and the total masses converge by the eventual label law. A finite mesh between two tails of arbitrarily small mass gives uniform convergence. Negative dates are allowed with no hits.

**Two dates.** The first term in (2) is even. For each $s>0$ the limiting difference at $s$ minus that at $-s$ is
$$
                    2Lp(1-p)[Q(s)-Q(-s)].                              \tag{3}
$$
The bracket is strictly positive by the integral. This proves the criterion (1). In particular both deadlines can have many changes even if $p=1$.

**Peak location.** Since $Q'(u)=\phi(u)(\phi(u)+u\Phi(u))$, the derivative of the profile divided by $Lp\phi(u)$ is
$$
                  -u+2(1-p)(\phi(u)+u\Phi(u)).
$$
The factor in parentheses equals $\int_{-\infty}^u (u-v)\phi(v)\,dv>0$. For $u>0$ the function
$$
                   \frac{u}{\phi(u)+u\Phi(u)}
$$
increases strictly from zero to one, since the numerator of its derivative after clearing the denominator is $\phi(u)$. Thus for $p=1$ the unique maximum is at zero. For $1/2<p<1$ the unrestricted maximum is the unique positive solution of the last ratio equaling $2(1-p)$. For $0<p\le1/2$ the profile increases strictly. On $[-1,1]$ the maximizer is therefore unique and, for $p<1$, strictly positive, with the right endpoint used when necessary. Uniform convergence and continuity imply convergence of the maximum and of every scaled maximizer on that interval. The maximum is positive. This proves criteria 3 and 4.

## 4. Two exact counting identities

These identities do not use a probability model.

**New stretches.** Look at the integers $X$ through $2X$ inclusive. Set $t_-=t_m(-1)$ and $t_+=t_m(1)$. Mark each integer early, new or remaining according as its first visit is by $t_-$, in $(t_-,t_+]$ or later, including a miss. For target 1 both endpoints are early for large $m$ since they are powers of two. For target 5 both endpoints are remaining.

Each maximal nonempty stretch of consecutive new sites is therefore bordered by two sites whose bits stay fixed. Let $I_m$ count stretches with remaining sites on both sides and $B_m$ count stretches with early sites on both sides. These respectively create an isolated run and bridge two earlier runs. A mixed pair of ends only moves a boundary. Summing the changes on the two outer edges of every stretch gives
$$
             V_m(t_+)-V_m(t_-)=2(I_m-B_m).                            \tag{4}
$$
Internal edges never contribute to the difference. Thus an upper bound $I_m\le B_m+o(X/\sqrt m)$ along a subsequence for target 1 would suffice.

**Doubling the range.** Let $E_m(t)$ count $X\le x<2X$ with
$$
                    f_t(x)=f_t(x+1)\ne f_t(3x+2).
$$
At the next scale, for $t\ge0$ and the starting interval above the target, each edge $x,x+1$ is replaced by the three bits at $2x,2x+1,2x+2$ at date $t+1$. The bits are precisely $f_t(x),f_t(3x+2),f_t(x+1)$ by the shortcut rule. An edge with opposite endpoint bits contributes one change after the insertion. Equal bits contribute either zero or two. Hence
$$
                 V_{m+1}(t+1)=V_m(t)+2E_m(t).                         \tag{5}
$$
Taking $t=t_m(u)$, its successor at height $m+1$ has scaled date $u+o(1)$ for bounded $u$. By (2) and (5), $d_m E_m(t_m(u))/X$ tends to half the profile in (2). This yields the same sign test with three arithmetic sites in place of adjacent edges. At target 1, the bit $f_t(x)$ for $t\ge1$ can also be read as membership of $T^{t-1}x$ in $\{1,2\}$, since the only positive predecessor of 1 is 2 and both sites stay on the cycle.

## 5. Exact checks

Run **node collatz/checks/run-profile.js**. For each edge whose two first visits occur at dates $i,j$, the edge contributes exactly for deadlines in $[\min(i,j),\max(i,j))$. Capping both dates beyond the last tested deadline keeps the computation finite even for unknown outcomes. The code sums these intervals, checks (4) by scanning the new stretches and checks (5) at every tested nonnegative deadline.

| $m$ | Target | Early / center / late dates | Early / center / late changes | First peak date in window | Isolated | Bridges |
| ---: | ---: | --- | --- | ---: | ---: | ---: |
| 12 | 1 | 28 / 57 / 86 | 618 / 1,362 / 942 | 51 | 292 | 130 |
| 12 | 5 | 28 / 57 / 86 | 786 / 1,374 / 968 | 51 | 266 | 175 |
| 16 | 1 | 43 / 77 / 110 | 9,866 / 19,688 / 11,472 | 72 | 3,442 | 2,639 |
| 16 | 5 | 43 / 77 / 110 | 11,218 / 19,666 / 13,094 | 70 | 3,857 | 2,919 |
| 18 | 1 | 51 / 86 / 122 | 40,182 / 75,868 / 42,766 | 81 | 12,754 | 11,462 |
| 18 | 5 | 51 / 86 / 122 | 43,772 / 75,502 / 49,258 | 88 | 14,733 | 11,990 |

For example, at height 18 with target 1 there were 1,292 more isolated stretches than bridges. This accounts for 2,584 extra changes at the later deadline. Finite data do not settle the scaled limit. Target 5 must exhibit a positive limiting excess by (3).

**Open step.** We lack an estimate forcing the isolated stretches to be balanced by bridges for target 1. Equation (5) by itself applies above either target. A next question is whether the recurrence can be combined with the exact cycle condition at 1 to compare the two types of stretches without assuming that every starting number eventually joins the cycle.
