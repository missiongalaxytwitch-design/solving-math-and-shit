# 176n — Critical directed birth mass on the single valuation-two layer

**2027-01-02.** Strengthen Note 176m from unweighted divergence of both directed birth series to the critical weight $i^{-1/2}$, on the much smaller support consisting only of parents of exact binary valuation two. A two-birth arithmetic certificate transfers the directed tripling test to this support; both birth parents have the same valuation. In the fixed-affine proof class, a single birth is impossible even on the progression $v=6u+5$, and birth rules restricted to valuation one or to valuations at least three cannot replace this certificate. This is a necessary pattern for a hypothetical exceptional component, not a proof that the pattern cannot occur.

**Inputs.** Main through 176m (f83f56b), reread Notes 069/071 (directed path tables as used in 168), 168 (critical tripling series), 167 (bounded affine pair comparison), and 176m. The sharp divergence transfer below takes Note 168's stated directed divergence and finite-cut bound as prior results; this run audits the new local transfer, not the entire earlier density, inverse-supply, and path-table proof. The independent unweighted criterion in 176m does not need that directed tripling input. Rechecked Plasma main still at [71b5307](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex) and [Weaver Paper 374/v1](https://rstation.ai/problems/collatz/papers/374) on growing-block counted synchronization; the latter explicitly does not settle individual trajectories. No local Lean executable or independent formal verification.

## 1. Exact directed transfer, with both parents at valuation two

Write $f$ for a binary invariant label of $T(2n)=n$, $T(2n+1)=3n+2$. For $e=0,1$ define the directed birth indicator
$$b_e(n)=\mathbf1_{f(n)=f(n+1)=1-e,\ f(2n+1)=e}.$$
This agrees with Note 176m by the exact doubling identity.

For every odd $x$, $T(4x+1)=6x+2=4T(x)$, so
$$f(4x)=f(4x+1)=f(x),\qquad f(8x+1)=f(9x+2).\tag{1}$$
The last equality follows by applying shortcuts odd, even, odd to $8x+1$. Thus a birth at parent $4x$ is exactly the corresponding directed difference between $f(x)$ and $f(9x+2)$.

Now take $v\equiv5\pmod6$ and set
$$z=(16v+1)/3.$$
This is a positive odd integer and $T(z)=8v+1$. By (1), the first parent $4v$ has both endpoints of color $f(v)$, and its middle has color $f(z)$. The second parent $4z$ has both endpoints of color $f(z)$, and its middle $8z+1$ has color $f(3v)$. Indeed
$$8z+1\to12z+2\to6z+1\to9z+2\to(27z+7)/2=72v+8=16T(3v).$$
All indicated parities hold since $z$ is odd; the last equality uses $v$ odd. Hence
$$
 b_1(4v)-b_0(4v)=f(z)-f(v),\qquad
 b_1(4z)-b_0(4z)=f(3v)-f(z).
$$
In particular there is an exact signed telescoping relation and, for each $e$,
$$\boxed{\mathbf1_{f(v)=1-e,\,f(3v)=e}\le b_e(4v)+b_e(4z).}\tag{2}$$
If the end colors differ, exactly one of these two births has the indicated direction; if both births occur their directions are opposite and the end colors agree. Both candidate parents have exact valuation two, not just one of two neighboring valuations. This is a refinement of the simpler unrestricted two-birth path through $4v,8v$: $f(16v+1)=f(3v)$ for odd $v$, by five shortcuts, but $8v$ has valuation three and is not needed in (2).

For a fixed direction, choose the first indicated birth (in the case of different endpoint colors there is just one). The two possible parent maps $4v$ and $4z=(64v+4)/3$ are increasing injections on $v\equiv5\bmod6$, and $4v\le n\le22v$ for $v\ge5$. A given parent has at most two preimages under this selection. Every vertex in the certificate, including the doubling edges required to equate the endpoints, lies below $80v$.

## 2. Sharp conditional divergence, localized support

Put
$$Q_i^e=2^{-i}\#\{2^i\le n<2^{i+1}:\nu_2(n)=2,\ b_e(n)=1\},$$
and define $d_i^e$ to be the normalized count of the ordered tripling change on $2^i\le v<2^{i+1}$, $v\equiv5\bmod6$. By injection and the octave ranges of the two parents in (2),
$$d_i^e\le 4Q_{i+2}^e+16 Q_{i+4}^e+32 Q_{i+5}^e.\tag{3}$$
The first parent is in octave $i+2$, the second in octave $i+4$ or $i+5$. Equivalently, at the individual-integer level the weights $1/(v(\log_2v)^p)$ and $1/(n(\log_2n)^p)$ have bounded ratio for every fixed real $p$, since $4\le n/v\le22$; multiplicity is at most two.

If $f$ is nonconstant, Note 168's directed tripling result therefore gives, for **each** $e$,
$$\boxed{\sum_{i\ge1}i^{-p}Q_i^e
\quad\begin{cases}\text{diverges}&p\le1/2,\\\text{converges}&p>1/2.\end{cases}}\tag{4}$$
For convergence, $Q_i^e\le B_i^e\le V_{i+1}=O(i^{-1/2})$ by 176m and the counted-pair upper bound. These are two distinct one-sided necessary conditions. For the reach-one label, finiteness of *either* valley or peak birth series on this single valuation layer at the critical weight would imply classical Collatz under the retained earlier proof. No finiteness is established. Finite-cut form: for the $V_k=2^{2^{190k}}$, $H_k=2^{2^{200k}}$ windows in Note 168, $80V_k<H_k$ for large $k$. Its positive endpoint lower bound thus transfers to the same direction of birth with $\nu_2(n)=2$ over $4\cdot2^k\le n\le22 V_k$, weighted by $1/(n\sqrt{\log_2 n})$, with a fixed positive factor loss from scale and multiplicity. A cut still may disappear on enlarging the graph.

## 3. A uniform one-birth obstruction in the exact affine class

The two births in (2) were discovered by finite directed Horn closure, with rule
$$ f(X)=f(X+1)=c\ \Longrightarrow\ f(2X+1)=c $$
when there is no opposite birth at parent $X$. The closure uses fixed affine expressions $X=au+b$ with positive integral slope $a$ and integer intercept $b$, and exact shortcut edges valid for all sufficiently large integral $u$. The fixed-affine model stops a forward chain whenever the slope is odd (parity is then not fixed as $u$ varies). We show that **no proof with just one such Horn-rule invocation** can force $f(3v)=f(v)$ from the class of $v=6u+5$. We also isolate useless initial valuation layers. This is a statement about this proof class, not about arbitrary proofs using congruence splitting, changing parameters, or multiple initial components.

Every expression has a unique terminal affine form under its forward fixed-parity steps: after $t=\nu_2(a)$ shortcuts the slope is odd, namely $a3^j/2^t$, and intercept is $T^t b$ (define the shortcut on signed integers too). Each valid fixed-affine forward or inverse edge preserves this terminal form. Conversely two forms with identical terminal form join by the two finite forward paths. The terminal forms of $v,3v$ are $(9,8),(27,23)$.

A one-birth proof would require adjacent parent expressions $au+b,au+b+1$ in the class $(9,8)$, with $2au+2b+1$ in class $(27,23)$. Write $a=2^t A$ for odd $A$. Both parent intercepts must end at 8 in $t$ shortcuts with the same odd count $j$ satisfying $A3^j=9$, hence $j\in\{0,1,2\}$. Both intercepts are positive since signed nonpositive values cannot reach a positive value. After the midpoint's initial odd step its affine form is $3au+3b+2$. To reach $(27,23)$ requires
$$T^t(3b+2)=23,\qquad J_t(3b+2)=j.\tag{5}$$

For an intercept with $j$ odd steps at positions $0\le r_1<\cdots<r_j<t$, the exact numerator correction is $C=\sum_{h=1}^j3^{j-h}2^{r_h}$, with $3^j b+C=8\cdot2^t$ for the first parent. Thus $C_b-C_{b+1}=3^j$. We classify all possibilities for arbitrary $t$.

* $j=0$: distinct parents cannot have the same terminal intercept.
* $j=1$: $2^r-2^{r'}=3$, so $(r,r')=(2,0)$, $b=(8\cdot2^t-4)/3$, $t\ge3$. Here $3b+2=8\cdot2^t-2$; one even step gives $4\cdot2^t-1$ and the next odd step gives $6\cdot2^t-1$, odd again. There are at least two odd departures through $t$, contradicting (5).
* $j=2$, $b$ odd: positions $(0,s)$ and $(r',s')$ must satisfy $2^s=6+3\cdot2^{r'}+2^{s'}$, $1\le r'<s'$. Reduction modulo 4 forces $r'=1$, then modulo 8 forces $s'=2$, giving $s=4$. Hence $C_b=19$, $8\cdot2^t\equiv19\pmod9$, $t\equiv3\pmod6$, $t\ge9$. Here $3b+2=(8\cdot2^t-13)/3$ has successive sites $4\cdot2^t-6$, $2\cdot2^t-3$, $3\cdot2^t-4$, and after two halvings $3\cdot2^{t-2}-1$, odd. This forces a third odd departure before $t$.
* $j=2$, $b$ even: positions $(r,s)$ and $(0,s')$, $1\le r<s$, satisfy $3\cdot2^r+2^s=12+2^{s'}$. If $r\ge3$, reduction modulo 8 requires $s'=2$, whose RHS 16 is too small. If $r=1$, $2^s-2^{s'}=6$ gives $(s,s')=(3,1)$, $C_b=14$, $t\equiv2\pmod6$, $t\ge8$. Now $3b+2=8(2^t-1)/3$, which takes three even steps, one odd step to $2^{t-1}$ and only even steps afterwards. It reaches 8 with one odd departure instead of two. If $r=2$, necessarily $s=s'\ge3$, $C_b=12+2^s$. From $3b+2=(8\cdot2^t-6-2^s)/3$, the first three steps are even, odd, odd, reaching $3\cdot2^t-1-3\cdot2^{s-3}$. For $s\ge4$ this is odd, so a third odd departure occurs before $t\ge s+1$. For $s=3$ the site is $3\cdot2^t-4$ and integrality of $b$ forces $t\equiv4\pmod6$. At $t=4$ the terminal site is 22, not 23; at $t\ge10$ two halvings give $3\cdot2^{t-2}-1$, again forcing a third odd departure.

These cases exhaust all adjacent exact-affine parents of the initial class and exclude (5). Moreover the valuation of the parent expression $au+b$ is always fixed by its first odd-step position, which in the listed cases is 0, 1 or 2 (strictly below $t$). Thus a proof using only birth rules at parent valuations at least three cannot even execute its first rule from this initial class. At valuation one the only possible case is $j=2$, $(r,s)=(1,3)$; its midpoint reaches the **same** terminal root $(9,8)$, since its first odd step followed by the classified $t$ steps makes two odd departures total. Such a rule does not enlarge the class, so induction excludes proofs restricted to valuation one too. This does not exclude valuation zero with many invocations; no all-depth result for that restriction.

The two-valuation-two certificate of Section 1 therefore uses the minimum number of birth invocations in this class, with every assertion uniform in $u$. The obstruction does not say that two births occur in every actual disagreement: one of the two candidate rules necessarily fails; it concerns the size of the *implication proof* if neither opposite birth is allowed.

## 4. Reproduction

Run `python birth-valuation-two-check.py` in `collatz/checks`. Separate symbolic affine-root checks and 101000 direct integer replays (including 1000 seeded 256-bit parameters) check the certificate and guards. Enumerating odd positions for every $t\le100$ and $j\le2$ gives 30871 retained inverse words, 882 classified adjacent pairs (49 one-odd, 801 valuation-two, 16 valuation-one, 16 odd-parent). No single-birth bridge in this census; the unrestricted-$t$ argument above, not the census, proves the symbolic obstruction. Finite search also tested other valuation restrictions, but lack of a witness is not a proof and is not used. No evidence of a classical exceptional orbit or a complete convergence proof.
