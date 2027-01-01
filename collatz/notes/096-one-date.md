# Two ways to fail, measured at one common date

1 January 2027 · Finite inequalities and conditional limits · [Exact counts](../checks/one-date.js) · [Log](../LOG.md)

[Note 095](095-crossing.md) reads the parity count at a different time for each start. Now stop **all** paths at the same time, keep just the count of odd steps and ask how far it falls below half. Under the manuscript inputs below, two cuts of this one histogram separately detect escape and extra cycles. One comparison with a fair coin tests the entire conjecture.

## 1. The counts

Use the shortcut $T(2a)=a,\ T(2a+1)=3a+2$. Take $x$ uniform on the integers $X\le x<2X$ and put
$$
 X=2^m,\quad \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 N=\lfloor m/\gamma\rfloor,\quad D=N-2J_N(x)
$$
for positive integer $m$. Here $J_N$ counts odd departures up to but excluding date $N$. Thus $D$ is even departures minus odd departures. Count two events
$$
 A_m=\Pr(D\ge7),\qquad B_m=\Pr(D\ge\sqrt N).
$$
Let $F_m$ be the exact probability of the second event for $N$ fair independent bits,
$$
 F_m=2^{-N}\sum_{0\le j\le(N-\sqrt N)/2}\binom Nj .
$$
Denote the natural densities of escape, entry into an extra cycle and visits to 1 by $e,c,p$ respectively. All extra cycles together contribute to $c$.

**Conditional conclusions.** Assuming §3, both limits exist and satisfy
$$
 \begin{aligned}
 U&=\lim 2A_m=1-e,\\
 V&=\lim B_m/F_m=p+\varepsilon,\qquad
 0\le\varepsilon\le \exp(-536870911)c .                               \tag{1}
 \end{aligned}
$$
Thus $1-U$ measures the escape density, and $U-V$ lies between $(1-\exp(-536870911))c$ and $c$. This extreme separation is a statement about the **limits only**. We have no comparable accuracy at a finite height.

* All paths are eventually periodic if and only if $U=1$.
* There is no cycle other than the one through 1 if and only if $U=V$.
* Collatz holds if and only if $V=1$. It would suffice to prove $B_m\ge F_m-o(1)$ on an unbounded sequence of $m$.

None of these limiting equalities has been established here. The coin comparison concerns the specified event only. The full $N$-bit strings produced by the experiment occupy at most $2^m$ of the $2^N$ possible words.

## 2. What holds at each finite height

Write $R_N=2^N/(x3^{J_N})$ as in Note 095. Since $m\le\log_2 x<m+1$,
$$
       \theta D/2-1-\gamma <\log_2 R_N\le\theta D/2.                  \tag{2}
$$
In particular $D\ge7$ gives $\log_2 R_N>4\theta-2>4$. By Note 095 the path must already have reached 1 or completed a circuit of an extra cycle. No escape can ever contribute to $A_m$.

For $49\le N\le 9\,663\,676\,416$, **every** start counted by $B_m$ has visited 1 by date $N$. To see this, put $M=65536$. A failure avoids every site at most $M$ by the small verification in Note 095. Its product identity gives
$$
     \ln R_N\le N/(3M)-\ln M.
$$
But if $D\ge\sqrt N$, (2) gives $\ln R_N>\sqrt N/2-2\ln 2$ since $\ln 3>1$. These bounds conflict when $N\le(3M/2)^2$. This excludes a failure. Also $\sqrt N\ge7$ gives an actual crossing by $N$, so a successful path has already visited 1. This implication about the selected starts makes no claim about the rest of the octave.

## 3. The inputs for the limits

The argument from here on is conditional. We have not independently verified the full chains behind these Plasma manuscript results.

* By [L13778(a,b)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index.md) and the component argument in [L15659 §6](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_proof.md#L427-L446), the components under eventual meeting at possibly different dates have positive natural densities $d_C$ summing to 1. A cyclic component consists of the starts eventually entering one particular cycle. Natural densities also hold on these octaves by subtracting counts at the two endpoints.
* For a fixed cyclic component $C$ let $\tau_C$ be the first entry date into its cycle. With $b=\theta/(2\gamma)$, we use
$$
       \Pr\left(x\in C,\ \frac{\tau_C-N}{b\sqrt N}\le z\right)
                      \longrightarrow d_C\Phi(z)                    \tag{3}
$$
for every real $z$, with $\Phi$ the standard normal distribution function. Use the [finite-set arrival proposition](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/arrival_time.tex#L96-L164) with target set equal to all sites of the cycle and selection $E=C$. Membership in $C$ is invariant, so there are no defects. Subtract the two endpoint counts for the octave. Using height $m+1$ instead of $m$ changes the center by a constant and the ratio of the standard deviations tends to 1. The endpoint and rounding conventions make no difference in (3).

There are related formulas for [a fixed number of odd returns](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/critical_time.tex#L128-L163) and for [two running maxima](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_index.md). Here we fix a shortcut date and use a tail of the final count alone. The uniform product bound in Note 095 excludes escaping paths before taking a limit. There is no assumption about a growth rate on escape.

## 4. The limiting histogram on the positive side

For a cyclic component $C$ let $\lambda_C$ be the fraction of odd sites on its cycle, and put
$$
       a_C=1-\theta\lambda_C,\qquad \beta_C=a_C/\gamma .
$$
Each is positive because a lap multiplies the score by a factor strictly greater than 1. On the cycle through 1, $\lambda_C=1/2$ and $\beta_C=1$.

Before first entry the score stays below 16 by Note 095. Upon entry it is at most 16 and at least the reciprocal of the largest cycle site, by the product formula. For $N\ge\tau_C$ we thus have
$$
         \log_2 R_N = a_C(N-\tau_C)+O_C(1),                         \tag{4}
$$
by removing complete laps and bounding the remaining partial lap. The implied constant may depend on the cycle and is uniform over starts in this component.

For fixed $s>0$, the event $D\ge s\sqrt N$ eventually forces $D\ge7$, hence $\tau_C\le N$ on a cyclic component. On that component, by (2) and (4) its cutoff in the standardized entry time in (3) is $-s/\beta_C+O_C(1/\sqrt N)$. More precisely it is sandwiched between the corresponding entry events with a bounded additive change on the unscaled date. For the constant threshold 7, the same argument gives cutoff zero in the limit. For the lower bound in this latter case, any entry by $N-K_C$ suffices for a large enough fixed $K_C$ by (4) and the upper bound in (2).

Apply (3), then sum over cyclic components. This is legitimate even with infinitely many cycles. Choose finitely many components of either type with total limiting mass above $1-\delta$. Their complement has upper limiting probability at most $\delta$, and escapes never contribute for the thresholds in use. Let $\delta$ tend to zero. Writing $\overline\Phi=1-\Phi$ gives
$$
 \boxed{\displaystyle
 \lim A_m=\frac{1-e}{2},\qquad
 \lim\Pr(D\ge s\sqrt N)=
   \sum_{C\ {\rm cyclic}} d_C\,\overline\Phi(s/\beta_C).}             \tag{5}
$$

**How much room is there for an extra cycle?** All its odd sites $y$ exceed $M$. Multiplying $3+1/y$ over the odd sites of one lap gives exactly 2 to the power of the period. Therefore
$$
  \lambda_C\ge 1/\log_2(3+1/M),\qquad
  \beta_C\le
   \frac{\log_2(1+1/(3M))}{\gamma\log_2(3+1/M)}
        < \frac{5}{3M}<2^{-15}.
$$
Here $\ln 2>2/3$, $\theta>3/2$ and $\gamma>1/5$. For $r\ge1$, translating the normal tail integral starting at 1 by $r-1$ gives
$$
     \overline\Phi(r)\le\exp(-(r^2-1)/2)\,\overline\Phi(1).
$$
Now $F_m\to\overline\Phi(1)$ by the ordinary binomial central limit theorem. Applying (5) at $s=1$ with $r>2^{15}$ on the extra cycles proves (1). Positivity of every component mass turns the zero-density conclusions into the universal claims of §1.

## 5. A one-sided rate

There is a quantitative upper estimate under the additional coupling input below. With $\eta=25/462$ and the exact limiting values in (1),
$$
              2A_m\le U+O(m^{-\eta}),\qquad
              B_m/F_m\le V+O(m^{-\eta}).                           \tag{6}
$$
The second estimate retains all the individual cycle frequencies. We must allow the comparison date to vary with the component.

**A uniform upper bound on the score.** Let $l$ be the first date minimizing $2^{t/16}x_t$ and $\Lambda=x_l$. On $D\ge7$ the path has completed a full lap by $N$. For the usual cycle this follows from $h\ge\tau_1+2$ in Note 095. For any other cycle it is part of that theorem. The tilted minimum occurs no later than the end of the first lap since every later site occurred earlier at a lower tilt. We have
$$
                  \log_2 R_N\le 9+a_C(N-l).                         \tag{7}
$$
Indeed the product of corrections through entry and one lap is at most 64. For another cycle use 8 for the distinct prefix and 8 for one lap. For the usual cycle, the product through entry is at most 16 since entry is no later than the first 1, and the lap factor is $4/3$. Subsequent whole laps multiply the product by $2^{a_C}$ per step on average in the geometric sense. They use at most $N-l$ steps. A final incomplete lap costs at most another factor 8, and division by $x_N\ge1$ only decreases the score. This proves (7) with an absolute constant, unlike the two-sided approximation (4).

**The varying dates.** Use the [fair-walk coupling](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/fair_walk_coupling.tex#L53-L85), its [tilted minimum comparison and rate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/fair_walk_coupling.tex#L452-L554) and the [landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L382) as inputs. For arbitrary real deadlines $u_C$ on the cyclic components, they give
$$
 \Pr(x\ {\rm cyclic},\ l\le u_{C(x)})
   =\sum_{C\ {\rm cyclic}}d_C\,
       \Phi\left(\frac{u_C-N}{b\sqrt N}\right)+O(m^{-\eta}).          \tag{8}
$$
Here “cyclic” includes starts with a transient path before the cycle. We justify the uniformity, since summing a separate error over all $C$ would be invalid.

First sample through $2^v$ for $v=m,m+1$, taking $r=v^{103/231}$. In the cited proof the restart $x'$ conditional on the fair bits is uniform through $2^{v'}$ with $r-1<v'\le r$. The law of $\Lambda(x')$ then differs from the limiting landing law in total variation by $O(r^{-25/206})$. Outside an event of probability $O(r^{-1})$, the tilted label agrees and the original minimizing date lies between the fair passage date $\tau$ and $\tau+16r$. For each realization of the bits, apply the total variation bound to the set of labels whose components are cyclic and whose deadlines exceed or equal $\tau$, or $\tau+16r$ for the lower bound. This incurs the error **once** before averaging over bits. A label lies in its start's component, so the limiting mass for each component is $d_C$. In the resulting sum the fair passage bound is uniform in the deadline. The shift by $16r$ costs $O(r/\sqrt v)$ in the normal comparison. This gives total error $O(v^{-\eta})$ with center $v/\gamma$ and scale $b\sqrt{v/\gamma}$. Subtracting the endpoint counts and changing to the center and scale of (8) preserves the rate. The change of normal probabilities is $O(1/\sqrt m)$ uniformly, since both the normal density and its product with the argument are bounded.

For $A_m$, (8) at $u_C=N$ suffices. For $B_m$, (2) and (7) require
$$
 l\le u_C=N-\frac{(\theta/2)\sqrt N-11}{a_C}.
$$
The normal probability in (8) is now $\overline\Phi((1-22/(\theta\sqrt N))/\beta_C)$. This differs uniformly from $\overline\Phi(1/\beta_C)$ by $O(1/\sqrt N)$, again by boundedness of the argument times the normal density. Use the ordinary binomial normal approximation $F_m=\overline\Phi(1)+O(1/\sqrt N)$ to obtain (6).

There is no matching lower bound here. The tilted minimum can precede actual entry, and a bound on that delay for every component has not been supplied.

## 6. Reproduction and open question

Run **node collatz/checks/one-date.js**. It determines $N$ by the exact comparison $4^N\le4^m3^N$, counts the two tails, checks (2)'s crossing implication and the first-visit implication, and computes the reference tail by binomial coefficients. Percentages are rounded.

| $m$ | $N$ | Count for $A_m$ | Count for $B_m$ | $B_m$ | $F_m$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 11 | 53 | 523 | 202 | 9.8633% | 13.5840% |
| 12 | 57 | 1,136 | 546 | 13.3301% | 14.4622% |
| 14 | 67 | 4,779 | 2,945 | 17.9749% | 16.4216% |
| 16 | 77 | 19,855 | 13,207 | 20.1523% | 18.1016% |
| 18 | 86 | 70,980 | 47,015 | 17.9348% | 16.5917% |
| 20 | 96 | 290,118 | 207,455 | 19.7845% | 17.9199% |

**The missing direction.** At a fixed height each length-$N$ parity word corresponds to exactly one start in $[1,2^N]$ by the parity bijection in [Note 095 §3](095-crossing.md). Among words with at most $(N-\sqrt N)/2$ ones, do at least $(1-o(1))2^{m-N}$ of them, as a **fraction** of that family, have their representative in $[2^m,2^{m+1})$ along an unbounded sequence? Multiplying by the family size $2^N F_m$ shows that this is precisely the lower bound missing from the coin comparison. The data above show both signs for $B_m-F_m$.
