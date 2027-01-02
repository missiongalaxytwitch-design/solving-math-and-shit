# Note 175n — Short Rauzy components are isolated directed cycles

**2027-01-02 (Toronto)** · Working proof and independent finite arithmetic controls · [Checker](../checks/rauzy-short-scc.py) · [Output](../checks/rauzy-short-scc.out)

This is an independent audit and refinement of the finite-language interface in [Weaver, Paper 173/v1, §§3–4, 19 November 2026](https://rstation.ai/problems/collatz/papers/173/v1). That paper presents a proof of a much stronger *qualitative* finite descent theorem by the Subspace Theorem and deduces superlinear factor complexity for any aperiodic rational Collatz orbit with odd denominator. We do **not** claim that its overall proof has been independently checked or that the consequence is new. Here we prove a stronger, elementary structural statement about its short-arc graph and an explicit bound on the duration of short excursions and number of necessary long-arc traversals. The statement is finite, but applies at arbitrary scales and starts. The obstacle remains access to the language of an arbitrary positive-integer trajectory.

The basic parity separation and linear complexity bound are prior work: [Bernstein–Lagarias (1996)](https://doi.org/10.4153/CJM-1996-060-x), [Dubickas (2009)](https://doi.org/10.1017/S0017089508004655), and the recent [Lee, v3, 30 December 2026, §5.3](https://doi.org/10.20944/preprints202404.1570.v3). Lee's Theorem 3 gives the familiar linear lower bound, including a general odd additive constant; its §5.4 explicitly says that Theorem 3 was not among the formalized Lean results. The public [Sharpe Lean repository](https://github.com/msharpe248/collatz), PrefixPower and Ladder entries, likewise records parity-prefix separation and an aperiodicity obstruction. We checked those statements and the relevant Paper 173 sections; we do not claim to have rerun their Lean developments. Note 174s (variable block obstruction) already cites Paper 173's qualitative consequence. No claim of priority for periodic-word congruences or ordinary Rauzy compression is made.

## 1. Finite graph statement

Let $w$ be any finite binary word of length $N$ and let $1\le k\le N$. Form its order-$k$ Rauzy graph: vertices are distinct $k$-factors, edges distinct $(k+1)$-factors, from their prefix to suffix. The observed walk consumes $N-k$ graph steps. Mark all vertices with two outgoing edges and the final $k$-factor, even when the latter has outgoing edges. Write $V$ for the number of vertices and $B\ge1$ for the number of marks.

Every unmarked vertex has exactly one outgoing edge: before the last factor an occurrence has a successor. A sequence of unmarked vertices before its next mark cannot repeat a vertex, since repetition would trap it in a deterministic unmarked cycle and prevent reaching the terminal mark. Therefore each outgoing edge at a mark compresses to one directed arc ending at the next mark, with all interiors unmarked. Distinct arcs out of a mark start with distinct edges. These arcs have length (number of graph steps) at most $V+1$; likewise the initial path to the first mark has length at most $V$. There are at most $2B$ compressed arcs. Parallel arcs are permitted.

For an integer cutoff $\ell\ge1$, call a compressed arc short if its length is at most $\ell$. Consider the subgraph consisting of these arcs (not just the arcs traversed consecutively by the observed walk). Suppose
$$
                     k\ge (B+1)\ell.                         \tag{1}
$$

**Theorem.** Every cyclic strongly connected component of the short-arc subgraph is a simple directed cycle, including possible one-arc loops. There is no short-arc path leaving a cyclic component and reaching any cyclic component, including the same one. Here *leaving* means taking an arc other than that component's cycle arc; the components need not be sinks among all marks.

Consequently every short walk consists of a simple acyclic portion, a possibly empty consecutive segment following one cycle, and a simple acyclic portion. If it visits no cyclic mark its total length is at most $(B-1)\ell$. If it visits a cyclic mark, the total length outside the segment from first to last cyclic visit is at most $(B-1)\ell$. One may enter at any phase, including when no complete cycle is actually traversed.

This strengthens the sufficient short-length threshold $k\ge(3B+1)\ell$ used in Paper 173 §3 for its overlapping short-excursion argument. We obtain an explicit graph property, not just agreement along the observed walk. Neither bound is claimed optimal.

### Proof

A directed graph path expands to overlapping $k$-factors, determining a word of length $k$ plus its total number of steps. Any simple compressed cycle with $r$ marks expands to a periodic word of period length $p\le r\ell$; repeating its graph path proves that every vertex on the cycle is the specified phase's $k$-prefix. This is a symbolic graph assertion, not a statement that the original integer follows that cycle.

We use only two elementary periodic-agreement facts. Two two-sided periodic sequences of period $p$ agreeing on $p$ consecutive bits agree everywhere. More generally, sequences of periods $p,q$ agreeing on $p+q$ consecutive bits agree everywhere: on the common interval, compare each of the first $p$ positions with its translate by $q$. Periodicity of the second sequence gives equality in the first, so the first also has period $q$; the two now agree for a full $q$-period. The facts apply at the actual shifted phases.

First fix a simple short cycle $C$ of $r$ marks and expanded period $p$. Suppose an alternative departure from a mark of $C$ can return to any mark of $C$ along short arcs. Choose an exit-return path whose interior is outside $C$ and has no repeated marks, by truncating at the first return and deleting any interior loops. It retains the first alternative departure. Its expanded length $d$ is at most $(B-r+1)\ell$. The endpoint factors of this path are phases of the same period-$p$ sequence. They overlap in $k-d\ge r\ell\ge p$ positions, by (1). The first agreement fact implies compatibility of the two phases, so the complete $k+d$ word and hence every graph edge of the path agree with following the cyclic phase from its first mark. The initial graph edge cannot be the alternative departure. Contradiction. In particular a strongly connected component containing $C$ has no vertices or arcs other than that simple cycle (any additional arc inside the component could return).

Now suppose a short path leaves a cycle $C$ and enters a different cycle $C'$. Choose a segment with endpoints cyclic and interior noncyclic; its interior has no repeated mark, because a repeat would make that mark cyclic. Let the two simple cycles have $r,r'$ marks and periods $p,q$ respectively. They are disjoint by the preceding argument. The segment length satisfies $d\le (B-r-r'+1)\ell$, so $k-d\ge (r+r')\ell\ge p+q$. The second agreement fact again identifies the overlapping phases on the entire $k+d$ word. The path must follow $C$ from its initial mark, a contradiction. This also rules out any short departure and later return, by applying the first argument to the departure-return segment. Thus the cyclic visits of any short walk are contiguous and on one cycle. All other marks in that walk are distinct (a repeated mark is cyclic). The number of arcs outside its cyclic interval is exactly the number of noncyclic marks it visits, at most $B-1$. If there are no cyclic visits, it has at most $B-1$ arcs. Multiplying by $\ell$ proves the duration assertions. $\square$

The constant $B\ell$ alone does not suffice: the word 01001010 at $k=3$ has exactly one mark 010, with two compressed return loops of lengths 2 and 3. At $\ell=3$, both loops are short despite $k=B\ell$.

## 2. Exact cycle-phase height certificate

Now suppose $w$ is the actual parity word of a shortcut rational trajectory $x_t=a_t/d$, using a fixed positive odd denominator $d$ (not necessarily reduced), with
$$
 T(x)=(3^b x+b)/2,\qquad b=a_t\bmod2.
$$
For a positive integer use $d=1$. The shortcut map reaches 1 exactly when the classical positive integer map does, and the signed rational extension is only an auxiliary setting.

Consider a short excursion starting at graph time $a$ and ending at graph time $b$. If it has cyclic visits, let $r$ and $r+D$ be the times of its first and last cyclic visit. Let $u$ be the period word of the cycle at the entry phase, of length $p\le B\ell$, with $j$ odd bits. The graph theorem gives an exact common parity prefix of length $k+D$ between the state at $r$ and this periodic phase (the last cyclic vertex supplies a whole $k$-factor). Also
$$
 (b-a)-D\le (B-1)\ell,\quad r-a\le(B-1)\ell.                 \tag{2}
$$

The affine map of $u$ is $(3^j z+c_u)/2^p$, where
$c_u$ is an integer with $0\le c_u\le3^p-2^p$ (the upper bound is the all-odd composition, by induction). Set $q=2^p-3^j$, which is odd and nonzero, and $Q=c_u/q$. The inverse branches $z\mapsto (2z-b)/3^b$ preserve 2-adic integrality, prescribe bit $b$, and their composition fixes $Q$; hence $Q$ has the periodic parity phase $u^\infty$. By the elementary parity difference congruence, with fixed odd denominators,
$$
                    2^{k+D}\mid (q a_r-d c_u).                \tag{3}
$$
For clarity, two trajectories with the same $L$ initial bits have difference after $L$ steps equal to $3^h/2^L$ times the initial difference, for their shared number $h$ of odd bits. Clearing odd denominators shows their numerator difference is divisible by $2^L$.

If the right side of (3) is zero, $x_r=Q$, so the actual state repeats at time $r+p$ (inside the observed window, since $p\le k$). Otherwise
$$
\begin{aligned}
 2^{k+D}&\le |q a_r-d c_u|\\
 &\le 3^p(|a_r|+d)\\
 &\le 3^p(3/2)^r(|a_0|+d).
\end{aligned}                                                   \tag{4}
$$
The last inequality follows at every branch from $|a_{t+1}|+d\le(3/2)(|a_t|+d)$. This bound is source-sensitive and uses no endpoint height.

There is an exact certificate in the original numerator as well. If the prefix of length $r$ has affine numerator $3^{J_r}a_0+d c_r$, then
$$
 2^{r+k+D}\mid q(3^{J_r}a_0+d c_r)-2^r d c_u.                \tag{5}
$$
The expression is zero precisely in the periodic-anchor case. The checker independently replays the recurrence and the scaled affine expression.

## 3. Explicit bound on the number of long traversals

Let $P=B\ell$, $U=(B-1)\ell$, $S=|a_0|+d$, and use the following monotone integer function of a time upper bound $A\ge0$:
$$
 F(A)=A+U+\max\left(0,\left\lfloor\log_2\!\left(3^{P+A+U}S\right)\right\rfloor-A-U-k\right).              \tag{6}
$$
The logarithm is computed exactly with integer bit length, not floating point.

For an excursion beginning by time $A$, equation (2) bounds the time of entry by $A+U$. In the nonzero case (4), this bounds $D$ by the inner integer in (6). The whole excursion therefore ends by $F(A)$; the acyclic case follows directly from the duration theorem. The remaining alternative is an actual repeated state from (3).

Let $L$ be the number of long compressed arc traversals in the observed walk (counting multiplicity). Start $A=V$, repeat the update $A\leftarrow F(A)$ exactly $L+1$ times, adding $V+1$ after each but the last update. If $N-k>A$, the trajectory must contain a repeated state. This is a finite conditional certificate using symbolic graph counts, the original source, and the exact integer bound (6). It does not require computing intermediate state heights. It can be evaluated with a cutoff at $N-k$, since the update is nondecreasing and never decreases $A$. The initial unmarked path and every long arc are covered by their respective $V,V+1$ bounds.

For a convenient analytic consequence, set $\lambda=\log_2 3$ and
$$
 K=\lambda U+\max(0,\lambda P+\log_2 S-k).
$$
Then $F(A)\le\lambda A+K$ and a distinct finite observed window must satisfy
$$
 N-k\le\lambda^{L+1}
       \left(V+\frac{K+V+1}{\lambda-1}\right).                \tag{7}
$$
Indeed, substitute the bound for $F$ in the updates and sum the geometric progression (charging $V+1$ even at the final update, which only enlarges the bound). For example, when $V=O(k)$, $\log_2 S=O(k)$ and (1) holds, the parenthesized term is $O(k)$ with explicit constants. A sequence of distinct windows with $(N-k)/k\to\infty$ then needs at least logarithmically many long traversals, with a calculable lower bound from (7). This is an effective version of the fixed-group completion step in Paper 173 §4 for this graph interface. For its signed rational no-small-state hypothesis, the equality branch is also excluded whenever $3^{P}<|x_0|^\eta$, because $|Q|\le3^p$ (the nonzero denominator has magnitude at least one).

None of this excludes windows with enough long-arc traversals; it does not bound their order or construct a decreasing certificate for every positive source. The more general Paper 173 theorem uses deep Diophantine arguments beyond this graph stage. We did not establish an effective version of those arguments, nor exclude nontrivial cycles. In particular no new full-conjecture claim follows.

## 4. Reproduction and scope

Run `python3 collatz/checks/rauzy-short-scc.py`. The independent Python controls construct the graph directly from literal factors; find a shortest return for every mark by BFS; test every possible short departure from a cyclic mark by separate reachability; and inspect the actual compressed walks. They enumerate every binary word through length 14 (lengths 2–14 and all nontrivial factor orders), using all cutoffs at which the short-arc subgraph changes within (1), plus the maximal cutoff. The counts are graph-cutoff tests, not counts of distinct finite words. Longer deterministic randomized periodic-block fixtures supply graphs with multiple cycles and exits. Those fixtures are separately realized by the exact affine parity residue and checked by literal integer replay, along with explicit signed rational lifts with odd denominators 3, 5 and 7. For each cyclic excursion the checker verifies (3)–(5), the exact bound (6) for nonzero cases, and the whole-window recurrence when none of the tested cycle anchors equals its actual starting state. It checks genuine equality cases and two below-threshold negative controls. See the output file for counts. These are finite controls of the proved interface, not a proof of its use at all scales or of convergence. No Lean executable was available locally, and no independent peer review of this new working proof is claimed.
