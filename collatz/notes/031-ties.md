# Two best inverse paths can stay tied for arbitrarily many steps

1 January 2027 · Working proof with finite certificates · [Extension check](../checks/extensions.py) · [Depth check](../checks/ties.py) · [Log](../LOG.md)

[Note 029](029-ceiling.md) constructed two paths that first reach rank 13 at the same time and state. A competitor arriving by a completely different path might have larger gain. Here we allow **all positive integer starts and all arrival times**, and show that two paths can remain joint maximizers through arbitrarily long finite runs of common first hits.

The targets and starts depend on the desired length. This does not give a single escaping orbit, or even a tie for the global minimum $K_R$ over all targets.

## 1. A family of ties

Use the shortcut map $T$, with odd step $O:x\mapsto(3x+1)/2$ and even step $E:x\mapsto x/2$. A path with $p$ odd departures in $d$ steps has gain $3^p/2^d$. For an odd target $Y$, allow every path to $Y$, including the empty path. A maximum exists. A path of gain at least one starts at most at $Y$, and repeated laps at $Y$ strictly decrease gain by the positive affine offset of any cycle.

For each integer $L\ge0$ put

$$
z=10934132036923,\qquad K=27,\qquad
G=3^{24}/2^{38}.
$$

Choose the unique $0\le n_0<2^L$ with $z+2\cdot3^K n_0\equiv-1\bmod 2^{L+1}$. For $m=1,2,\ldots$ define

$$
n=n_0+2^L m,\quad Z=z+2\cdot3^K n,\quad
Y=(3/2)^L(Z+1)-1.
$$

Thus $Y$ is odd and increases by $2\cdot3^{K+L}$ per unit of $m$.

**Claim.** For all sufficiently large $N$, for every $0\le L\le(\log_2 N)/50$, more than $67\%$ of parameters $1\le m\le N$ have exactly two maximum-gain paths to $Y$. The two starts are

$$
10641774107643 + 2^{39}3^3 n,\qquad
10641774107647 + 2^{39}3^3 n. \tag{1}
$$

Both take $38+L$ steps, have $24+L$ odd departures, and attain gain $G(3/2)^L$. The percentage is relative to the displayed progression. We make no percentage claim over all odd targets.

Here is the rank consequence. A prefix is eligible if all its nonempty prefix gains exceed one. Rank counts dates before the endpoint with gain smaller than every later gain through that endpoint. The two base starts meet at date 34 with ranks 4 and 2. Their next four letters $OEOE$ take both to $z$ at rank 1. Their previous ranks never exceed 12. The shifts in (1) preserve all 38 letters and move the common endpoint to $Z$. Its next $L$ steps are odd, each adding one to the rank.

For $L\ge12$ they therefore reach every rank from 13 to $L+1$ together for the first time, with identical normalized score. At each such endpoint they are already the only maximizers. Any path with equal or greater gain there could be continued along the common suffix to $Y$. The finite ranks and gains are checked directly in [extensions.py](../checks/extensions.py).

## 2. Bounding competitors of arbitrary duration

We detail the estimate used below, adapting [Plasma L16210, cutoff and first passage](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof.md). The point here is uniformity as the number of common odd steps grows.

Write $H=G(3/2)^L$, $D=K+L$. For each positive odd target, an even start can be improved by deleting its leading even steps. Read paths from odd starts backwards. An odd return of duration $1+b$, $b\ge0$, is inverted by

$$
y\longmapsto (2^{1+b}y-1)/3.
$$

Integrality suffices for a positive odd predecessor with that duration. Call $b$ its excess. Each inverse return consists of $b$ doublings and one move $v\mapsto(2v-1)/3$.

Suppose that through $D$ inverse returns the only paths of gain at least $H$ are the two proposed ones, both of smaller depth. For the paths $w$ at depth exactly $D$ define
$$
W_D=\sum_w (g(w)/H)^2,
$$
where $g(w)$ is forward gain. The paths at this cut, including inversions with arbitrarily many doublings, are the same for all $m$ as words. Each division by three spends one fixed ternary digit. After duration $t$ and depth $i\le D$ the change in the inverse state per unit of $m$ is $2^{t+1}3^{D-i}$. Thus at the cut a continuation with $j$ further divisions is possible on at most one residue class of $m$ modulo $3^j$.

**Short arrivals.** Set $u=\lfloor(49/50)\log_2 N\rfloor$. After the cut stop when the full gain first reaches or exceeds $H$. If this takes $\ell$ further elementary steps with $j$ divisions, then $g(w)3^j/2^\ell\ge H$. Thus the number of parameters up to $N$ allowing this continuation is at most

$$
N3^{-j}+1\le N(g(w)/H)^2\,3^j/4^\ell+1.
$$

For each cut path the stopped strings are prefix-free. Their weights $3^j/4^\ell$ sum to at most one by assigning probability $3/4$ to division and $1/4$ to doubling. Among complete strings of duration below $u$ the cut position is determined by the word, so fewer than $2^u$ rounding terms occur. The count is at most $NW_D+2^u$.

**Long arrivals.** We give a uniform estimate as $L$ varies. A competitor with gain at least $H>1$ starts below its target. Both lie in an interval $I=[1,V]\cap\mathbb Z$ with $N\le V\ll3^L N$, since $K,z$ are fixed. Put $A=T^u I$. Each parity word of length $u$ occupies a single residue modulo $2^u$, by lifting each prefix in its two ways. With $h$ odd letters the output is at most $3^h(V/2^u+1)$ by the affine formula. Distinct positive integers minimize their sum of square roots on the initial interval. Hence

$$
|A|^{3/2}\ll \sum_{x\in I}\sqrt{T^u x}
\le (V/2^u+1)^{3/2}(1+\sqrt3)^u,
\qquad |A|\ll V\theta^{2u/3},\quad
\theta=\frac{1+\sqrt3}{2\sqrt2}.
$$

If the path takes $r\ge u$ steps, take its last visit to $I$ at a time $s\le r-u$. At $s+u$ the state belongs to $A$. The target occurs among the first $u$ visits to $I$ from there, counting the starting site if applicable. Indeed there are no visits between $s$ and $r-u$ after $s$, and there are only $u$ dates strictly after $r-u$ through arrival. As the targets are distinct, these arrivals cost at most $u|A|$ parameters.

For $L\le(\log_2 N)/50$,
$$
u|A|/N\ll (\log N)\big(3^{1/50}\theta^{(2/3)(49/50)}\big)^{\log_2 N}=o(1).
$$
The base raised to 150 is $3^3\theta^{98}<3^3(14/15)^{49}<1$. This proves the uniform upper bound $NW_D+o(N)$ for parameters with an extra competitor. It suffices to bound $W_D<0.329$ uniformly.

## 3. Removing the dependence on the length of the odd run

Through the first $L$ inverse returns use a reference state $-1$. At depth $j$ let the negative reference be $-v$ and total excess be $e$. Direct substitution gives the two recursions

$$
v\mapsto(2^{1+b}v+1)/3,\qquad
\text{actual state at depth }j=2^e(3/2)^{L-j}(Z+1)-v. \tag{2}
$$

The second expression differs from $-v$ by an integer divisible by three whenever $j<L$. Thus the allowed excesses before depth $L$ agree. We have $v\le2^e$ by induction, so actual states are positive. No gain through depth $L$ reaches $H$, since $G>1$.

At $v=1$ the zero-excess move stays at 1. Remove all such initial moves. After leaving 1 the reference magnitude is at least 3 and never returns to 1. For any fixed $L$ the resulting histories inject into the set consisting of the empty word and **all** finite reference words starting with positive excess. The omitted leading zeros, if any, are uniquely determined by $L$. We upper bound by this larger set, keeping endpoints at every depth.

At the end of the first $L$ returns, start a positive inverse calculation from
$$
y=2^e(z+1)-v.
$$
Its difference from the actual state is $2^{e+1}3^K n$ in magnitude. The next $K$ inverse returns therefore have identical legality. At $i$ such returns and total excess $E$ including the reference part, gain divided by $H$ equals

$$
\frac{3^i}{2^{i+E}G}. \tag{3}
$$

At the cut $i=K$, the squared ratio is $4^{-E}$ multiplied by $C=(9/4)^K/G^2$.

## 4. Bounding the unsearched reference words

Keep total excess at most $B=33$ in the enumeration. This makes the reference search finite. After leaving 1, a run of legal zero-excess steps strictly decreases $v$ until no such step is available, and positive excess uses at least one unit of the budget. At either stage, if total excess exceeds $B$, (3) can never reach one for $0\le i\le K$ since $(3/2)^K/2^{B+1}<G$. We must still bound the contribution of omitted words to $W_D$.

For a negative reference of magnitude $v\ge3$, let $U_t(v)$ be the sum of $4^{-f}$ over continuations of length $t$ in odd returns with additional excess $f$. A legal next excess, when available, runs in steps of two starting at 0 or 1. Thus $U_t(v)\le(16/15)^t$. A second bound holds because a move of excess $b$ gives

$$
v'-1=\tfrac23(2^b v-1)
\le\tfrac23(5/2)^b(v-1).
$$

For the inequality, $(2^b v-1)/(v-1)\le 2^b+(2^b-1)/2\le(5/2)^b$ for $v\ge3$, with the last comparison following by induction. Distinct paths of the same depth end at distinct magnitudes, since the forward function sending $w$ to the odd part of $3w-1$ uniquely recovers each preceding magnitude and the exponent. For fixed $t,f$ the number of possible odd endpoints at least three is at most

$$
\tfrac12(v-1)(2/3)^t(5/2)^f.
$$

Summing with weights $4^{-f}$ gives $U_t(v)\le(4/3)(v-1)(2/3)^t$. Taking the first bound to power $3/4$ and the second to power $1/4$ yields

$$
\sum_{t\ge0}U_t(v)\le
\frac{(4/3)^{1/4}v^{1/4}}{1-[(16/15)^3(2/3)]^{1/4}}
<22v^{1/4}. \tag{4}
$$

At each retained reference node with legal children, let $E$ be the first child excess **in total** that exceeds $B$. Then $E=B+1$ or $B+2$. For the omitted siblings of total excess $E+2j$ we have $v'\le2^{E+2j}$. Summing (4) over them bounds all their descendants, including themselves, by

$$
22\sum_{j\ge0}4^{-E-2j}2^{(E+2j)/4}
\le 32\cdot 2^{\lceil(B+2)/4\rceil}4^{-E}.
$$

Each can then contribute at most $(16/15)^K$ in further positive weights. Thus the bound includes every depth of the reference search, with no cap on the number of odd letters appended in §1.

## 5. What the finite certificate checks

The positive part starts at each retained reference node. For $r$ returns left and remaining budget $m'$ it computes an upper bound on the sum of weights for the remaining returns, scaled by $15^r4^{m'}$. When $r=0$ the return value is $4^{m'}$. If $r>0$ and the state is divisible by three there is no child. Otherwise sum the scaled child results for legal $b\le m'$ and multiply by 15. If $b_0$ is the first legal excess above $m'$, add $4^{m'-b_0+2r}$. Indeed the omitted terms before scaling contribute at most $4^{-b_0}(16/15)^r$ by geometric summation. This accounts for every first omission in the positive part.

Run **python -B collatz/checks/extensions.py**. It visits 324,900 reference nodes and 7,024,517 positive nodes. Every node meeting or beating the threshold in (3) is recorded. The only ones occur at the empty reference word, depth $i=24$, excess $E=14$, with the two base starts in (1). Both have equality. The empty reference word can be padded to every length $L$, so both paths always occur.

The sum of the positive root returns is $P=269975532264060448329472206169574485611756$. The sum of $4^{B+2-E}$ over first omitted reference children, one per node with legal children, is $Q=540919$. The two contributions to the cut bound are therefore

$$
W_D\le
\frac{CP}{15^K4^B}
+C(16/15)^K\,32\cdot2^{\lceil(B+2)/4\rceil}\frac{Q}{4^{B+2}}
<0.197+0.132=0.329.
$$

The program checks both strict inequalities by integer arithmetic and tests sample progressions through $L=128$. Section 2 now proves the claim for every indicated $L$.

## 6. The earliest possible tie in odd depth

For odd targets, two distinct maximum-gain paths cannot tie below 22 odd returns. This lower exclusion is consistent with the shortest-source threshold in [Plasma L15342](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_index.md), which motivated the examples. We verify the needed case directly.

Equal gain forces equal depth $p$ and duration $d$. Each nonempty prefix of a maximizing path has gain greater than one, since its deletion would otherwise improve gain. A nonempty tied path must have at least two steps, as the one-step odd rule is injective. Both first steps are odd because $OE$ loses gain. Hence the two starts are $3\bmod4$ and differ by at least four.

Number the odd positions $a_i$ starting at index $i=0$. Prefix expansion implies $i\le a_i\le h_i=\lfloor i\log_2 3\rfloor$. At the common target the difference in
$$
B=\sum_{i=0}^{p-1}2^{a_i}3^{p-1-i}
$$
must be at least $4\cdot3^p$ by the affine formula. The lower and upper extremes allowed by the position bounds use $a_i=i$ and $a_i=h_i$ respectively. The difference is too small for $p\le20$. At $p=21$ the slack beyond $4\cdot3^p$ is below $3^p/6$. Reducing any upper position by one costs more than $3^p/12$ by the floor bound. So at most one position can be reduced and only by one, since consecutive upper positions differ by at most two and the positions must increase strictly. The starting difference must be exactly four.

This leaves 12 candidate larger numerators. For each, subtract $4\cdot3^{21}$ and recover the prospective smaller numerator's positions successively. The lowest remaining power of two gives the next position since all later terms have strictly larger positions. None decodes to an allowed word. [ties.py](../checks/ties.py) checks the extreme differences, slack and 12 exclusions.

The threshold **is attainable**. Apply §2 with fixed cut $D=34$ and targets $7787003855612645+2\cdot3^{34}m$. Use $H=3^{22}/2^{34}$, budget 33 and the positive recursion from §5 alone. The two winning base starts are 4263071714008059 and 4263071714008063, translated by $2^{35}3^{12}m$. The computation visits 2,931,538 nodes and gives $W_D<0.007$. Hence more than $99.3\%$ of parameters up to $N$ have exactly this pair as maximizers for all sufficiently large $N$. A second fixed example in the same script gives a rank-13 first-hit tie with cut 43 and $W_D<0.0425$.

## 7. Why this matters for escape

A minimizing escape as in [Note 029](029-ceiling.md) would maximize gain to every one of its own endpoints, by transport of the limiting potential. The examples show why a proof cannot simply impose uniqueness of such a history after a fixed number of consecutive tied first hits.

The starts in (1) can grow with the length, and the percentage in §1 is a lower bound along a chosen arithmetic progression for each length separately. Nothing here forces a single pair of integers to maximize gain forever. The next question is whether an unbounded sequence of common first hits can occur at a **bounded initial cost**. This distinction is exactly where the finite constructions leave room for an exclusion.
