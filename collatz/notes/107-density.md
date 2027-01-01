# The limiting peak and the density of escape

1 January 2027 · A direct proof for the single-orbit experiment · [Checks](../checks/record_density.js) · [Log](../LOG.md)

Suppose we look at every start up to a growing cutoff. At a record, we ask for a long run with no better score and group the accepted records by their next parity word. **The largest group, divided by the cutoff, tends to zero exactly if no positive orbit escapes.** In fact the entire list of group frequencies converges in sum of absolute differences. Its limiting mass is the natural density of escaping starts.

[Note 103](103-window.md) derived these conclusions using manuscript inputs. Here we prove the single-orbit conclusions directly with [Note 106](106-layer.md), using a smaller exponent in the tail bound. We also identify each limiting frequency up to a vanishing relative error by the inverse layers of Note 106. The joint experiment with neighbors and the stronger projection exponent in Note 103 remain separate.

**What is missing.** We do not know that the peak tends to zero. A positive limiting peak would disprove Collatz. A zero limit would still allow additional cycles. No finite peak value distinguishes these alternatives.

## 1. Experiment and results

Use $T(2v)=v$, $T(2v+1)=3v+2$. Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, $A_i=2^i/3^{J_i}$ with $J_i$ the number of odd departures before date $i$, and $\sigma(z)=\inf\{i\ge1:A_i(z)>1\}$. Allow infinity. For $k\ge2$ take
$$
 X=2^{k+1},\quad S=17(k+1),\quad
 a_k=\min\{z\ge1:3\nmid z,\ \sigma(z)>k\}.
$$
There is such a unit through $X$ by the two representatives of the all-odd word. For $1\le x\le X$, accept every date $0\le s\le S$ at which $A_s$ exceeds all earlier scores and $z=T^s x$ satisfies $\sigma(z)>k$. Count by $z\bmod2^k$, using codes $1,\ldots,2^k$. This is equivalent to counting the next $k$ parities. Divide by $X$ and extend by zeros to get $f_k(v)$. Write $B_k=\max_v f_k(v)$.

Let $\mathcal Z=\{z:\sigma(z)=\infty\}$. For $z\in\mathcal Z$ let $w_z$ be the natural density of starts having their all-time maximum score at $z$, and put $w_z=0$ elsewhere. We prove existence and
$$
 \sum_v|f_k(v)-w_v|\longrightarrow0,\qquad
 \sum_z w_z=e,\qquad \lim B_k=M=\sup_z w_z,                         \tag{1}
$$
where $e$ is the natural density of escape to infinity. For every fixed
$$
      0<g<\kappa=1-H_2(1/\theta)=0.05004447\ldots
$$
with $H_2$ binary entropy, we have
$$
 \frac{c}{a_k}\le B_k\ll_g a_k^{-g},\qquad
 M\le e\ll_g M^g,\qquad
             -\log_2 B_k=\log_2 a_k+O(\log(k+1)).                     \tag{2}
$$
In particular absence of escape, $M=0$, $e=0$ and $a_k\to\infty$ are equivalent. The constants are not optimized.

Write $\rho(z)=\lim_p Q_p^0(z)$ for the ordinary inverse layer limit in Note 106, evaluated on the ternary digits of the **actual integer** $z$. We prove $\rho(z)<\infty$ at every positive integer. For $z\in\mathcal Z$,
$$
 \rho(z)\le (\gamma\ln2)\,z w_z
           \le (1+O(z^{-\kappa}))\,\rho(z).                           \tag{3}
$$
Both sides vanish at multiples of three. The density factor comes from real sizes of starts, whereas $\rho$ uses only the inverse coefficients.

**Background.** Compare the [one-start landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L391), [strict arrival estimates](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index.md) and [sparse orbit counts](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p05_non_reaching_orbits/sparse_values.tex#L31-L154) in the Plasma research manuscript. We use the digit argument developed in Note 106 and give the renewal calculation below. No joint law, subspace theorem, or external computation of stopping times is assumed.

## 2. Distinct segments and last records

We recall a short form of [Note 095 §3](095-crossing.md). On any finite list of distinct consecutive sites let $N_m$ count those through $2^m$. Discard the last $m$ sites if necessary. The remaining sites have distinct images after $m$ steps within the list. For $1\le y\le2^m$ the value $y-2^m$ follows the same word into a nonpositive integer, so $T^m y\le3^{J_m(y)}$. Thus
$$
 N_m\le N_{m-1}+m+\sum_{3^j>2^{m-1}}\binom mj
       \quad(m\ge1).
$$
There is only one word per residue. The sum is $O(2^{(1-\kappa)m})$ by the fair binomial upper tail, with the threshold shifted by a constant. Hence $N_m\ll2^{(1-\kappa)m}$ by geometric summation.

Write $P_i=A_i T^i x/x$. This is the product of $1+1/(3y)$ over odd departures $y$. Summing reciprocals over dyadic intervals proves that on any distinct segment of departures all at least $Y\ge1$,
$$
                       1\le P\le \exp(CY^{-\kappa}).                 \tag{4}
$$
An orbit either repeats, and is eventually periodic, or tends to infinity by distinctness. A lap on a cycle increases $A$ by a factor strictly above 1. On escape $A_i=xP_i/T^i x\to0$ by (4). Thus exactly the escaping starts have a global maximum. It is unique by unique factorization, and a record is that maximum exactly when its site is in $\mathcal Z$.

After an odd departure one is at a unit, and units stay units. Starting afresh there on any escape gives a global maximum at a unit. Thus escape is possible exactly when $\mathcal Z$ contains a unit. This is also exactly when the nondecreasing $a_k$ remain bounded. The small check below verifies that every site through 128 visits 1. No escape visits any of them.

On a record path to $z$ with distinct departures, $T^i x=xP_i/A_i\ge z/P_s$ for $i\le s$. By (4) at $Y=1$ all these sites are at least $c_0 z$. Applying (4) again gives
$$
              1\le P_s\le1+C' z^{-\kappa}.                           \tag{5}
$$
For a finite accepted record that may repeat a site, any repetition through $s$ has gap greater than $k$. Otherwise a lap from $z$ violates $\sigma(z)>k$. The first $s$ departures split into at most 17 blocks of length at most $k+1$, each distinct. We still have $T^i x\ge c_1 z$ with an absolute constant.

## 3. Why the ternary limit is finite on positive integers

A legal inverse path from a positive integer stays positive. Fix the tilt $a=1/64$ of Note 106. For a nonempty minimum prefix counted in $G(z)$, let $h$ be its length, $y$ its endpoint and $W=2^h/3^j$ its final ratio. We have $y\le Wz$, $W<2^{ah}$ and $A_i(y)\le2^{ai}$ through $h$.

Group by $2^n\le W<2^{n+1}$, $n\ge0$. For each $y$ there is at most one visit time to a nonperiodic target. At a periodic target, visits differ by multiples of the least period and $W$ multiplies by a fixed factor greater than one per lap. Thus each $y$ contributes only $O_z(1)$ paths in each group. For $n\ge1$, the first $n$ parity bits of $y$ have at least $(1-a)n/\theta$ ones. On $y\le2^{n+1}z$ this leaves $O(z\,2^{(1-\delta_a)n})$ possibilities, where
$$
                \delta_b=1-H_2((1-b)/\theta)>0\qquad(0<b<\gamma).
$$
Their weights are at most $2^{-n}$. This proves $G(z)<\infty$ and hence finiteness of $\rho(z)$ by Note 106. The same argument applies to any fixed rational tilt $0<b<\gamma$. The constants here need not be uniform in the period.

## 4. Natural density for a strict tilted record

Fix a rational $0<b<\gamma$ and integer $y\ge2C_b$ with $C_b=1/(3(2^b-1))$. Call an arrival at date $t$ strict here if $D_t=\log_2 A_t-bt$ beats every earlier $D_i$. In reverse this is precisely $W_i>2^{bi}$ throughout the path. Each such arrival is a first visit by [Note 106 §7](106-layer.md). The proof of the clipped error estimate there applies to every such fixed $b$. It only needs $b>0$ and $(1-b)/\theta>1/2$.

Let $N_t(Y)$ count these arrivals to $y$ with start $x\le Y$, and set
$$
       F_t(v)=2^{-v}N_t(y2^v),\qquad
       P=\tfrac12(\delta_1+\delta_{1-\theta}),\qquad
       E_0=F_0,\quad E_{t+1}=F_{t+1}-P*F_t,
$$
where $\delta$ here denotes a point mass and $P*f(v)=\int f(v-u)\,dP(u)$. This $P$ is the fair increment law, separate from the correction product $P_i$.

**Summable errors.** With $Y=y2^v$ the even predecessor uses the parent cutoff $Y/2$ exactly. An odd predecessor requires a parent in class $2\bmod3$ at most $(3Y+1)/2$, and must pass the new coefficient test. The half-unit change from $3Y/2$ includes at most one extra parent at this date. For cutoff $3Y/2$, the error in replacing eligible odd parents by a third of all parents is $O_{b,N}(R(1+t)^{-N})$ per count cell with ratio $R=2^t/3^j$, by Note 106 §5. Indeed the clipped error there is $3/(2R)$ times this count difference. Every contributing cell has $R(y-C_b)\le3Y/2$, so the sum of $R$ is $O(2^v)$ by geometric spacing. The convolution's odd term is exactly $2^{-v}N_t(3Y/2)/3$.

Both the actual terms and the comparison terms vanish for $v<bt-O_b(1)$ by the same lower bound on parent and child sites. Thus even the extra half-unit costs $O_b(2^{-bt})$ after scaling when it contributes. We have
$$
    \|E_t\|_\infty\ll_{b,N}(1+t)^{-N},\qquad |E_t(v)|\ll 2^{t-v}
$$
by at most $2^t$ paths. Splitting at $v=2t$ shows
$$
        \sum_{t\ge0}\sum_{m\in\mathbb Z}
                   \sup_{m\le v<m+1}|E_t(v)|<\infty .                \tag{6}
$$

**Renewal calculation.** For clarity we give the limit for this particular walk. Write $U=\sum_{n\ge0}P^{*n}$. It has uniformly bounded mass on intervals of length one by the first-visit argument in Note 106 §7. For compactly supported piecewise continuous $f$ with finitely many pieces,
$$
                   (U*f)(v)\ \longrightarrow\ \gamma^{-1}\int f
                              \quad(v\to\infty).                    \tag{7}
$$
Indeed the $n$th summand uses $2^{-n}\binom nj f(v-n+\theta j)$, summed over $j$. Only boundedly many $j$ occur at each $n$, with $j=(n-v)/\theta+O_f(1)$. Put $n_0=v/\gamma$. Outside $|n-n_0|\le L\sqrt{n_0}$ the total absolute contribution tends uniformly to zero as $L$ grows and then $v$ is sufficiently large. To see it, the binomial probabilities are at most $C n^{-1/2}\exp(-c(j-n/2)^2/n)$ for $n\ge1$ by Stirling in the middle half and the fair tail bound outside. For $n_0/2\le n\le2n_0$ sum the resulting Gaussian tails, and for the rest the bound is exponential in $n+n_0$.

Inside the window with $L$ fixed, Stirling gives uniformly for those $j$
$$
 2^{-n}\binom nj=
 \sqrt{2/(\pi n_0)}
 \exp\!\left(-\frac{2\gamma^2(n-n_0)^2}{\theta^2 n_0}\right)
 +o(n_0^{-1/2}).
$$
The remaining factor $\sum_{j\in\mathbb Z} f(v-n+\theta j)$ is periodic of period $\theta$ and mean $\theta^{-1}\int f$. The unit step is irrational modulo $\theta$, so averages over consecutive blocks of growing length tend to this mean uniformly in initial phase. This follows for trigonometric polynomials by a geometric sum and then by continuous upper and lower approximations for the piecewise continuous function. Partition the window into blocks of length $\lfloor n_0^{1/4}\rfloor$, on which the displayed weight changes by $o(n_0^{-1/2})$. As $L$ grows the Gaussian weights sum in the limit to $\theta/\gamma$ by a Riemann sum. This proves (7).

Apply (7) to each $E_t$ truncated to bounded intervals. The interval bound on $U$ and (6) justify removing the truncations, summing over $t$, and regrouping $F_t=\sum_{j\le t}P^{*(t-j)}*E_j$. Thus strict arrivals at $y$ have natural density
$$
 d_b(y)=\lim_{v\to\infty}\frac1y\sum_t F_t(v)
       =\frac1{\gamma y}\sum_t\int E_t
       =\frac1{\gamma\ln2}\lim_{t\to\infty}
                   \sum_{\text{strict arrivals at date }t}\frac1x.    \tag{8}
$$
The last equality telescopes since each arrival contributes $y/(x\ln2)$ to $\int F_t$. In particular, by (6) of Note 106 and its limit $r_b$,
$$
       \frac{r_b(y)}y\le(\gamma\ln2)d_b(y)
                         \le\frac{r_b(y)}{y-C_b}.                    \tag{9}
$$

## 5. Exact sum for a permanent site

Take $z\in\mathcal Z$. For $b=1/64$ or $1/16$, cut a reverse ordinary record path at the minimum of $\log_2 W_i-bi$. Write $u$ for the prefix, including the possibility of the empty prefix, with endpoint $y_u$ and ratio $W(u)$. As in Note 106 the rest is any strict $b$ path from $y_u$. All these sites escape, so $y_u>128>2C_b$. Each start occurs only once, since $z$ is nonperiodic and the minimum is unique. Also $y_u\ge c_0 W(u)z$ by (4) and the correction identity. Note 106 bounds the contribution through $X$, divided by $X$, by $O(1/y_u)$. Section 3 makes this summable over prefixes. Dominated convergence proves
$$
                         w_z=\sum_u d_b(y_u).                        \tag{10}
$$
With $b=1/64$, (5) gives $W(u)z/y_u=1+O(z^{-\kappa})$ uniformly, and $y_u/(y_u-C_b)=1+O(1/z)$. Thus (9) and (10) give (3), since $\sum_u r_b(y_u)/W(u)=\rho(z)$ by Note 106. In particular a unit $z\in\mathcal Z$ has $w_z\gg1/z$ already from the empty cut.

For each fixed $z\in\mathcal Z$, imposing the deadline $S$ in §1 does not change the limiting density. Use $b=1/16$ in (10). For any fixed prefix of length $h$, the strict part has length at most $16\log_2(2X/y_u)$ by (6) of Note 106. Hence $h+16\log_2(2X/y_u)\le S$ eventually. The same summable domination applies. For fixed $z\notin\mathcal Z$ the finite experiment eventually rejects $z$ by definition.

## 6. Uniform tails and conclusions

Fix $g<\kappa$ positive. Choose a fixed rational $0<b<\gamma$ sufficiently small that $\delta_b>g$. Count either accepted records with actual site $z\ge Y$ in §1, or escapes with global record $z\ge Y$ through an arbitrary start bound $X$. The total divided by $X$ is
$$
                             O_g(Y^{-g})\qquad(Y\ge1).               \tag{11}
$$

For finite records take the maximum of $D_i$ through $s+k$. For escape take its maximum on the entire infinite orbit. In either case this is at a date $i\le s$, with $s$ the record in question. At that cut $w=T^i x\ge c_1Y$ by §2, and the next $k$ steps from $w$ have $D_j(w)<0$ for all $1\le j\le k$, with all lengths allowed in the escape case. Also $w\le X+C_b$ by (6) of Note 106. A given incoming pair $(x,i)$ can be used at most 18 times because accepted dates are separated by at least $k+1$, and only once on escape. This multiplicity also settles bounded $Y$.

For large $Y$ each $w$ costs $O_b(X/w)$ by the strict upper bound of Note 106. In an octave $2^m\le w<2^{m+1}$ use the first $m$ bits. At least $(1-b)m/\theta$ are odd, leaving at most $2^{(1-\delta_b)m}$ choices by the fair binomial bound. The normalized cost is $O_b(2^{-\delta_b m})$. In the finite experiment, if $m>k$ use blocks of $2^k$ sites instead. There are only boundedly many such octaves and blocks since $w\le2^{k+1}+C_b$. Their normalized cost is $O_b(2^{-\delta_b k})$, sufficient as any contributing $Y$ satisfies $c_1Y\le2^{k+1}+C_b$. Sum geometrically to obtain (11).

For escape, the density at each fixed site from §5 and (11) give existence of $e$ and $\sum_z w_z=e$. For the experiment on **actual** sites, §5 gives pointwise convergence, and (11) gives convergence in the sum of absolute differences by cutting at any fixed $Y$ and then letting $Y$ grow. Replacing sites by codes changes this sum by at most twice the mass above $2^k$, which vanishes. This proves (1).

For the peak upper bound, apply (11) at $Y=a_k$ to unit sites. At a multiple of three the only possible arrivals consist entirely of halvings. There is at most one start per date per such site. As in Note 103 the affine identity gives $z\le X+S/3$, so at most three sites share a code for $k\ge7$. The extra $O((S+1)/X)$ is absorbed by $a_k^{-g}$. For the lower bound, eventually $a_k>128$ by the small census. The strict lower bound of Note 106 at $b=1/16$ gives $\gg X/a_k$ distinct arrivals to $a_k$ by $16\log_2(2X/a_k)\le S$, all accepted. Adjust constants for smaller $k$, where date zero suffices. The elementary upper bound $12(S+1)^2/a_k$ from [Note 103 §2](103-window.md) gives the logarithmic comparison in (2).

Finally $M\le e$, and if $M>0$ each unit in $\mathcal Z$ is at least $c/M$ by §5. Nonunits have zero density by (3). The escape tail (11) proves $e\ll_g M^g$. If $M=0$ the sum in (1) is zero. This proves all the assertions.

## 7. Reproduction and open step

Run **node collatz/checks/record_density.js**. It checks that starts through 128 visit 1 within 75 shortcut steps. It independently compares forward and inverse record sets for starts through 65,536 and dates through 22, and checks the signed odd-branch error at eight real-size cutoffs for each of 22 transitions per target. The strict test uses $b=1/64$.

| Target | Ordinary records | Strict records | Strict mass at date 22, numerator over $2^{22}$ |
| ---: | ---: | ---: | ---: |
| 128 | 602 | 602 | 3,372,718 |
| 129 | 9 | 9 | 1 |
| 281 | 482 | 400 | 2,991,532 |
| 692 | 175 | 157 | 2,357,077 |

The first two count columns use the cutoff on starts. The last column sums coefficient weights over all starts at the specified date without that cutoff. No escape is inferred. The hard step is still to force the maximum frequency down on an unbounded sequence of horizons, or to exhibit a genuine permanent record.
