# 176e — Height moments of the signed forcing and bounded logarithmic discrepancy

**2027-01-02.** The two-clock Green inhomogeneity of 176d has an additional property: all its moments in the **height coordinate**, even though no moment in either total stopping time is known. A positive-drift renewal potential gives bounded errors in weighted and ordinary logarithmic basin counts and a direct late-depth estimate for the first-hit harmonic measure. A scalar version of the renewal identity gives bounded logarithmic discrepancy jointly over *all* components, not just a fixed one. None of these bounds controls the unbounded actual stationary trace tilt.

**Dependencies checked.** Main through 176d (20aec55); current Valbuena revision [a7275d5, basin densities](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), distinct-path correction product bound, first-hit density limits, component and weighted component mean; Shaik [v1](https://hexagonmath.org/pdf/2701.00789v1) Lemma 4 (6), which supplies the signed-shell input in 175t/v/x and 176d. The new results below follow conditionally on those analytic/arithmetic inputs; no local Lean toolchain or independent mathematical verification here.

## 1. The controlled coordinate of the two-clock forcing

Use the notation of 176d: $p,q$ are first-hit shortcut time and odd count to fixed target $N$, $W_N(x)$ is the product of the factors $3z/(3z+1)$ along the first-hit prefix, $M_{p,q}$ sums $W_N(x)/x$, $B_{p,q}$ is its centered ternary discrepancy with $s_0(x)=3\mathbf1_{x\equiv2\,(3)}-1$, and $J$ is the signed forcing in (2) of 176d. Set
$$\kappa=\log_2 3,\quad \mu=2-\kappa>0,\quad\lambda=\mu\log2=\log(4/3),\quad
H_{p,q}=\log_2 N+p-\kappa q.$$
The affine weight identity gives the **exact** height relation
$$H_{p_N(x),q_N(x)}=\log_2(x/W_N(x)).\tag{1}$$
Every first-hit prefix is distinct, including one ending at a periodic root: repeating any point before the first hit would prevent a later first visit. The uniform reciprocal-product bound of the source gives $1/P_0\le W_N(x)\le1$. Thus when $x\in[2^t,2^{t+1})$, its label's $H$ is in $[t,t+1+\log_2 P_0]$, even if either clock is enormous.

The all-power signed-shell estimate with **both clock labels** in 176d proves, for each fixed nonnegative integer $m$,
$$\sum_{p,q}(1+|H_{p,q}|)^m |B_{p,q}|<\infty.$$
To justify this, sum the shell vector norms multiplied by $O((1+t)^m)$ before identifying the signed coordinate sums. The weighted coordinate is constant on its label, and each shell meets only heights in the stated interval. Shifting a label by $(1,1)$ changes $H$ by the fixed constant $1-\kappa$. The root injection and possible periodic-root deletion are single atoms at finite coordinates. Consequently
$$\boxed{\sum_{p,q}(1+|H_{p,q}|)^m |J_{p,q}|<\infty\quad(m\ge0),\qquad
H_{p,q}\ge -\kappa\text{ on its support}.}\tag{2}$$
The lower support bound uses $x\ge1$ and $W_N\le1$ in (1); shifts and the fixed deletion obey it as well. These bounds do **not** give a moment in $p$ or $q$ separately.

There is an unweighted variant. Put hats on the arrays formed with weight $1/x$ instead of $W_N(x)/x$. Both-clock signed-shell summability holds without the prefix product. The odd inverse predecessor $x=(2y-1)/3$ now has $1/x=3/(2y-1)$; the positive affine correction compared with $3/(2y)$ is captured by
$$\widehat C_{p,q}=\sum_{\substack{p_N(y)=p,\ q_N(y)=q\\y\equiv2\ (3)}}
\left(\frac3{2y-1}-\frac3{2y}\right).$$
Each eligible source has just one first-hit pair, and the summands are $O(y^{-2})$. By (1), still valid for its actual first-hit path, $\widehat C$ has all moments in $H$. The exact unweighted Green equation is therefore
$$\widehat M=(S_p+S_p S_q)\widehat M/2+\widehat J,\quad
\widehat J=N^{-1}e_{0,0}+\tfrac12S_pS_q\widehat B+S_pS_q\widehat C
 -\mathbf1_{N\text{ periodic}}N^{-1}e_{s_N,r_N}.\tag{3}$$
The final deletion has weight $1/N$, not the weighted cycle factor. Both (2) and (3) have absolutely summable forcing with all height moments. Fixed odd-index rows of $\widehat M$ have finite mass because the first-hit product is bounded below; the same Green representation as 176d (4) applies.

## 2. Elementary positive-drift renewal potential

Let $G_1,G_2,\ldots$ be iid geometric$(1/2)$ on positive integers. For the auxiliary random walk $Z_r=\sum_{i\le r}(G_i-\kappa)$ (zero at $r=0$), define
$$V(t)=\sum_{r\ge0}\Pr(Z_r\le t).$$
Its increments have positive mean $\mu$ and a finite exponential moment around zero. There is $\eta>0$ with $\rho=\mathbb E e^{-\eta(G_1-\kappa)}<1$. For $t<0$, Chernoff gives $V(t)\le e^{\eta t}/(1-\rho)$. For $t\ge0$, let $\tau_t=\min\{r:Z_r>t\}$. Then $\tau_t$ is integrable, since $\Pr(\tau_t>r)\le\Pr(Z_r\le t)\le e^{\eta t}\rho^r$. At the crossing, conditional on the pre-crossing history and on the step crossing, the geometric variable exceeds an explicitly determined threshold; its expected overshoot in height is at most 2 by geometric memorylessness (integer rounding plus the mean one residual). Splitting on the crossing step therefore gives $0\le\mathbb E(Z_{\tau_t}-t)\le2$. Wald's identity follows directly by summing the independent expected increments on the events $\{\tau_t\ge i\}$, justified by integrability and the finite absolute increment mean. Thus $\mathbb E\tau_t=t/\mu+O(1)$. The entire occupation before crossing has exactly $\tau_t$ visits below $t$; by independence after the crossing, the expected additional occupation is bounded by the negative-height Chernoff estimate. Hence
$$\boxed{V(t)=\frac{t_+}{\mu}+O(1)\quad\text{uniformly in real }t.}\tag{4}$$
This is an auxiliary independent walk implied by the algebraic Green kernel, **not** an assignment of iid exponents along an arbitrary actual Collatz orbit. The same argument applies to a bounded-increment walk with positive drift, replacing the geometric overshoot bound by its largest positive increment.

## 3. Bounded first-hit logarithmic discrepancy and late mass

The $q$-row Green formula (176d (4)) represents a forcing atom at $(j,l)$ in later rows $q=l+r$ by twice the law of the sum of $r$ positive geometrics and one independent zero-based geometric $G_0$. In the height coordinate this is $H_{j,l}+G_0+Z_r$. Let $\mathcal M(L)=\sum_{H_{p,q}\le L}M_{p,q}$. Then by (4) and linearity,
$$\begin{aligned}
\mathcal M(L)&=2\sum_{j,l}J_{j,l}\,\mathbb E V(L-H_{j,l}-G_0)\\
&=\frac2\mu\sum_{j,l} J_{j,l}(L-H_{j,l})_++O(\|J\|_1).
\end{aligned}\tag{5}$$
All interchanges are justified absolutely: $V(t)\le C(1+t_+)$, the forcing has bounded-below height and finite absolute first height moment, and $G_0\ge0$. Replacing $L-H-G_0$ by $L-H$ in the positive part costs at most $\mathbb E G_0=1$. For $L\ge0$, (2) consequently gives
$$\mathcal M(L)=\frac{2J_*}{\mu}L+O_N(1),\qquad J_*:=\sum J.$$
The identical proof with hats gives the unweighted counterpart. By (1), the actual real-source cutoff $x\le R$ squeezes between the height cutoffs $L=\log_2 R$ and $L+\log_2 P_0$. Positivity allows this squeeze despite the signed representation. Identify the slopes by the already established weighted basin logarithmic density $D_N$ and ordinary one $d_N$ (source). In the weighted case 176d already identifies $J_*=\delta D_N$; in the unweighted case it follows from the slope that $\widehat J_*=\delta d_N$, where $\delta=\lambda/2$. We obtain
$$\boxed{\sum_{\substack{x\le R\\x\in\mathcal B_N}}\frac{W_N(x)}x
=D_N\log R+O_N(1),\qquad
\sum_{\substack{x\le R\\x\in\mathcal B_N}}\frac1x=d_N\log R+O_N(1).}\tag{6}$$
The same formulas for odd-only sums have half the respective coefficients: even sources come from doubling the sources below $R/2$ at half the reciprocal weight, with only the bounded even-root correction. These are bounded errors for fixed targets, not a uniform bound over unbounded target heights. The unweighted Green row limit of 176d now also holds with $D_N$ replaced by the ordinary density $d_N$ (apply its l1 kernel argument to $\widehat J$).

The renewal formula additionally gives a direct quantitative late-depth bound *without* a first moment of $q$ in $J$. Write $L=\log_2 R$ and $F_N(Q)=\sum_{j,l:\,l\ge Q}|J_{j,l}|\to0$. For any fixed $\epsilon>0$, divide forcing into $l<\epsilon L/(2\mu)$ and the complement. If $q\ge(1+\epsilon)L/\mu$, the first part has $r=q-l\ge(1+\epsilon/2)L/\mu$. Since $H_{j,l}$ is bounded below and $G_0\ge0$, Chernoff for the drift walk bounds each low-height kernel there by $e^{-c_\epsilon r}$, for all sufficiently large $L$ depending on the fixed cutoff constants. Sum over $r$ to get an exponentially small term in $L$. For larger $l$, sum all $r$ instead and use (4), hence a per-atom bound $C(L+1)$. Therefore
$$\boxed{\sum_{\substack{x\le R,\ x\in\mathcal B_N\\q_N(x)\ge(1+\epsilon)\log R/\lambda}}
\frac{W_N(x)}x\ \le\ C_{N,\epsilon}\big[e^{-c_\epsilon L}+(1+L)F_N(\epsilon L/(2\mu))\big]=o(\log R).}\tag{7}$$
It applies also to ordinary reciprocal weights with its corresponding forcing tail. The absolute forcing tails need not be summable in the threshold, nor is a rate asserted. For a fixed nonperiodic unit odd root the normalized depth-conditioned inverse word law divides by $b_q(N)\to\delta D_N>0$, so (7) controls its summed late-depth occupation below $R$ by $o(\log R)$. This independently recovers the relevant unweighted late-depth statement, rather than importing it from the first-hit natural clock. It does not involve the stationary $g$ tilt.

## 4. Uniform logarithmic discrepancy over the whole component partition

There is an even simpler scalar-height renewal argument which gives a uniform component-vector estimate without choosing spine bases or killed-root constants. Let $f(x)$ be the unit basis vector of its actual tail component, or for the weighted escaping case the vector $w_\infty(x)$ times that basis vector on escaping components and zero on periodic ones. In the first case it is forward invariant; in the second case it changes across an odd edge by the factor $c(x)$ and is invariant across an even edge. Both have norm at most one. Write
$$H(t)=\sum_{x\le2^t}f(x)/x,\qquad B(t)=\sum_{x\le2^t}s_0(x)f(x)/x.$$
The all-power signed-shell proof in 175t/v applies jointly over this countable label space; it also applies to partial shells of width at most one with uniform constants, since the interval length, periodic absolute-sum and endpoint-count bounds in that proof are uniform in that range. Thus $B(t)$ tends in $\ell^1$ to $B_\infty$ with error $O_A(t^{-A})$ for every $A>0$, by summing the subsequent shell bounds with a larger power.

Let $b=\log_2(3/2)=\kappa-1$, $z(t)=(3\cdot2^t+1)/2$, and $v(t)=\log_2 z(t)$. Change even and odd predecessors exactly:
$$H(t)=\tfrac12 H(t-1)+\tfrac12 H(t+b)+F(t),$$
$$F(t)=\tfrac12[H(v(t))-H(t+b)]+\tfrac12 B(v(t))+C(v(t)),\tag{8}$$
where $C(t)=\sum_{y\le2^t,y\equiv2\,(3)}(3/(2y-1)-3/(2y))f(y)$ in the unweighted case, and is zero in the weighted case. The two real cutoffs in the bracket differ in the original integer variable by exactly $1/2$, so that term costs $O(2^{-t})$ in norm for large $t$. The norm tail of $C$ is $O(2^{-t})$. The function $F$ is zero for sufficiently negative $t$ (direct cutoffs) and
$$\|F(t)-F_\infty\|_1=O_A(t^{-A}),\qquad F_\infty=B_\infty/2+C(\infty).$$
For every bounded interval it is bounded; hence the error after subtracting $F_\infty\mathbf1_{t\ge0}$ has summable sup norms on unit intervals.

Equation (8) is a one-dimensional renewal equation driven by a walk with independent increments $Y=1$ or $-b$ with equal probabilities, mean $\nu=(1-b)/2=\mu/2>0$. Iterate it. The residual $\mathbb E H(t-\sum_{i\le n}Y_i)$ tends to zero in norm for each fixed $t$: $H$ vanishes at negative height and has norm $O(1+t_+)$ by the ordinary harmonic sum; use the negative Chernoff moment as in §2. Thus $H(t)=\sum_{r\ge0}\mathbb E F(t-\sum_{i\le r}Y_i)$. The walk's potential $V_Y(t)$ has $V_Y(t)=t_+/\nu+O(1)$ by (4) with overshoot bounded by one, so the expected number of visits to any interval of length at most one is uniformly bounded, by taking a difference of cumulative potentials (enlarge slightly if endpoints matter). Convolve this interval bound with the summable sup norms of the error in $F$. It follows that
$$H(t)=F_\infty V_Y(t)+O_{\ell^1}(1)
      =F_\infty t/\nu+O_{\ell^1}(1)\quad(t\ge0).$$
The source's component density laws identify the slope in each coordinate as $\mu_D\log2$ for the unweighted vector, respectively $d_D\log2$ for the weighted escaping vector. Therefore
$$\boxed{\begin{aligned}
\sum_D\left|\sum_{x\le R,\,x\in D}1/x-\mu_D\log R\right|&=O(1),\\
\sum_{D\text{ escaping}}\left|\sum_{x\le R,\,x\in D}w_\infty(x)/x-d_D\log R\right|&=O(1).
\end{aligned}}\tag{9}$$
The constants are independent of the cutoff and component union. This is stronger than componentwise convergence of normalized log counts. It uses the complete signed-shell estimate, not just natural density existence or local phase approximate translation. The weighted vector may be zero if no escape; no assertion is made that its slope must be zero.

## 5. Exact controls and remaining obstacle

Run `python height-renewal-check.py > height-renewal-check.out` in `collatz/checks`. Reuses killed inverse rows from 176d to verify the height identity on 6,372 actual source records and 1,470 exact unweighted Green coefficients with the affine reciprocal correction and root-return deletion. Also encloses 21 finite-rational proxy walk renewal potentials using exact binomial tails and rational exponentially decaying Chernoff error terms; these are deliberate rational-drift regression controls, not a numerical proof for irrational $\kappa$ or for arbitrary paths.

The new height moment and renewal bound eliminate the need for a full time moment in the signed forcing **for the first-hit weights**. They do not bound the actual stationary occupation: its tilted weights contain $g(x)$, which is not a bounded invariant function or a covariant $w_\infty$ label. The signed shell estimates and height moment cannot simply be applied to that unbounded numerator. A direct weighted discrepancy theorem for that tilt, or a separate orbit constraint, is still needed to force the escape criteria to vanish; extra cycles remain separate. No independently verified Collatz proof/disproof.
