# Simultaneous meetings across scales, short intervals and landing times

1 January 2027 · Working deductions using a synchronization manuscript · [Checks](../checks/meetings.js) · [Reading notes](../SOURCES.md) · [Log](../LOG.md)

The previous few notes studied a restricted class of possible escaping paths. Here we return to **all** positive starting numbers, including the possibility of other cycles.

A result on pairs of paths leads to a simultaneous statement about large families of starts. It has two applications. If there is even one counterexample to Collatz, then in every interval and residue class specified below, a positive fraction of starting numbers must belong to whole families that miss 1 together. Also, for a downward crossing of a level, knowing the exact landing state still leaves a great deal of uncertainty about the time of the crossing.

Neither conclusion excludes a counterexample. In particular, proving that many starts meet each other says nothing by itself about whether their common path reaches 1.

## 1. Statements

Use the shortcut map $T$, which halves an even input and sends an odd input to $(3x+1)/2$. Write $P_t(x)$ for the number of odd steps in the first $t$ shortcuts. The corresponding ordinary step count is $t+P_t(x)$. Throughout put
$$
U=\log_2 X,\qquad t=\lfloor U/3\rfloor,\qquad B=\lfloor U^{49/100}\rfloor .
$$
Take large integer $X$ and an interval $I$ of $H$ consecutive integers in $[X,2X)$. In the main applications assume
$$
H\ge X U^{-1/40},\qquad 1\le r\le 2^B,\qquad
I_c=\{x\in I:x\equiv c\bmod r\}.
$$
All estimates are uniform in these intervals, moduli and classes.

**Families.** Say $x$ passes the test at size $L$ if, simultaneously for every integer triple
$$
|a|,|b|\le L,\qquad |h|\le 2^L,
\qquad y=\lfloor 2^a3^b x\rfloor+h,
$$
we have
$$
T^{t+a}(y)=T^t(x),\qquad P_{t+a}(y)=P_t(x)-b. \tag{1}
$$
For $L=B$ the proportion failing (1) in $I_c$ is $O(U^{-1/100})$.

**Local averages.** Suppose $0\le f\le1$ on positive integers and $f(z)=f(Tz)$ for $z>\sqrt X$. Then
$$
\frac1{|I_c|}\sum_{x\in I_c} f(x)
=\frac1X\sum_{X\le x<2X} f(x)+O(U^{-1/100}). \tag{2}
$$
The function can depend on $X$. This includes every event determined by the first state at or below a chosen level $1\le M\le\sqrt X$, allowing a distinct outcome for never arriving. In particular (2) gives a total variation bound on the two landing distributions.

**Lists of landing times.** For each possible first state $z\le M$, prescribe a set of at most $K\ge1$ ordinary times, with no restriction on how the sets depend on $z$ or $X$. Write $p$ for the fraction of $I_c$ that arrive and whose first arrival time belongs to the prescribed list for their landing state. For any integer $1\le L\le\sqrt U$,
$$
p\ll \frac{L+B}{\sqrt U}+\frac{KX}{HL}. \tag{3}
$$
Thus $p=o(1)$ if $K=o((H/X)\sqrt U)$, even for lists chosen after inspecting the data. This is an unconditional fraction of the whole sample. It need not hold after conditioning on one particular rare landing. Ordinary and shortcut first landings agree on the state, since the extra intermediate value at an odd step above the level is larger than its input.

**External inputs.** We use Lemma 3 of [rStation paper 374, *Sharp synchronization tails for growing blocks of Collatz trajectories*](https://rstation.ai/problems/collatz/papers/374). Its §7 supplies an argument for the pair estimate. Sections 2–3 below adapt the counting method of that manuscript to a different family, using integer initial clock offsets as in the [Mersenne setting of paper 248](https://rstation.ai/problems/collatz/papers/248). For (2) we use a published bound for a linear form in two logarithms. The consequence for counterexamples uses a separate predecessor-density theorem. We have not formally verified those dependencies or the deductions here.

## 2. Getting a common uniform variable

Here is the estimate we need on ordinary intervals. For any $1\le L\le 5\sqrt U$ and any subinterval of $[X,2X)$ of length $D$, the number failing (1) is
$$
O\!\left(D L/\sqrt U+2^t3^L\right). \tag{4}
$$
All starts in (1) are positive for large $X$. Every trajectory through its respective deadline stays above $\sqrt X$, since its starting point is at least $X/6^L-2^L-1$ and a step loses at most a factor of two. Thus on success all these inputs have the same $f$ in (2). If $x$ reaches a level $M\le\sqrt X$ in ordinary time $\tau(x)$, then the first landing from $y$ is identical and
$$
\tau(y)=\tau(x)+a-b. \tag{5}
$$

Condition on $x=6^L u+s$ for fixed $0\le s<6^L$. For each arm let
$$
k=L+a,\qquad c'=\lfloor 2^a3^b s\rfloor+h,\qquad
g=L+b+P_k(c'),\qquad v=T^k(c').
$$
The shortcut rule extends to every integer for the purpose of calculating $v$, which may be negative. We have
$$
y=2^k3^{L+b}u+c',\qquad
T^k(y)=3^g u+v,\qquad P_k(y)=P_k(c'). \tag{6}
$$
This follows from agreement modulo $2^k$ and propagation of the difference by the affine branches. We have $0\le g\le4L$ and $|v|+1\le100^L$, using $|c'|+1\le39^L$ and $|Tz|+1\le(3/2)(|z|+1)$. The number of arms is at most $45^L$.

Start each affine arm $3^g u+v$ with clock $g$ and add one to the clock at each odd shortcut. Run all arms for $t-L$ more steps. The final clocks are $L+b+P_{t+a}(y)$. Since the family contains $x$ itself, equality of all clocks and states is exactly (1).

## 3. Why the number of arms does not appear in (4)

Take $u$ uniform in the two-adic integers, meaning uniform modulo every power of two. After $j$ steps from (6), write an arm as
$$
X_i=3^{z_i}u/2^j+R_i
$$
with current clock $z_i$ and dyadic rational $R_i$. At $j=0$ we have $R_i=v_i$. All clocks and intercepts are known from $u\bmod 2^j$. Conditional on this prefix each current state is uniform in the two-adic integers, because the unused part enters with odd coefficient. The different states need not be independent.

Count distinct pairs of clock and state, retaining a single representative for each. Let $N_j$ be their number, $W_j$ the clock range, and $D_j=\sum_i\sqrt{|R_i|}$ on the retained list. For a pair with $z_i\ge z_h$, write
$$
a=z_i-z_h,\qquad X_i=3^a X_h+b,\qquad b=R_i-3^aR_h\in\mathbb Z.
$$
The last difference is both dyadic rational and two-adically integral. Thus at an equal clock, distinct intercepts are at least one apart and equality is determined by the prefix. For $K_0=4096$ this gives
$$
N_j\le(2K_0+1)(W_j+1)+D_j/\sqrt{K_0}.
$$
Indeed at each clock there are at most $2K_0+1$ representatives in $[-K_0,K_0]$. All others contribute at least $\sqrt{K_0}$ each.

Each next intercept is $R_i/2$ or $(3R_i+1)/2$ with equal conditional probabilities. Merging can only decrease the sum. With $\rho=(1+\sqrt3)/2^{3/2}$ this yields
$$
\mathbb E(D_{j+1}\mid u\bmod 2^j)\le\rho D_j+2^{-3/2}N_j.
$$
Since $\rho+2^{-3/2}/64<0.98$, $W_j\le4L+j$ and $D_0\le450^L$, iteration gives
$$
\mathbb E(D_j+N_j)\ll 0.98^j 450^L+L+j.
$$
At $j=512L$ this is $O(L)$.

Order these representatives by clock. By the pair estimate in paper 374, Lemma 3 with exponent $1/2$, conditional on the prefix the probability of failure to synchronize a neighboring pair within $n$ further steps is at most
$$
C(1+a+\sqrt{|b|/3^a})/\sqrt{n+1}.
$$
The hypotheses hold by the displayed pair identity and conditional uniformity of $X_h$. Also $\sqrt{|b|/3^a}\le\sqrt{|R_i|}+\sqrt{|R_h|}$. Adjacent clock differences sum to $W_j$ and each representative occurs in at most two adjacent pairs. By the union bound the conditional probability of any failure is at most
$$
C'(N_j+W_j+D_j)/\sqrt{n+1}.
$$
Take $n=t-L-512L$, comparable to $U$ for all sufficiently large $X$. Averaging proves a bound $O(L/\sqrt U)$ for each fixed $s$.

The event is determined by $u\bmod 2^{t-L}$. On returning to integer samples, each class of $s$ has at most one incomplete period of that length. Summing the errors over $6^L$ choices gives $2^t3^L$, proving (4). On the whole interval $[X,2X)$, the order $L/\sqrt U$ for $1\le L\le\sqrt U$ is sharp by Theorem 1 of paper 374 applied just to $a=b=0$, $0\le h<2^L$, with counting error $O(2^t/X)$.

## 4. Progressions without a factor of the modulus

Partition $I$ into complete blocks of $r$ consecutive starts and a possible shorter remainder. If one start in a complete block passes (1) for $L=5B$, the whole block agrees in both state and odd count at time $t$ by taking translations alone. This implies agreement of $f$ and of the finite landing state and time, including agreement on nonarrival.

In fact every member $x'$ of that block passes (1) at size $B$. An arm from $x'$ is an arm from the good member $x$ with the same exponents and a changed translation bounded by
$$
6^B r+1+2^B\le 2^{5B}.
$$
The anchor states and counts at time $t$ are equal. Blocks without a good member occupy a fraction $O(B/\sqrt U+2^t3^{5B}/H)$ by (4). Each complete block contributes one sample per residue, and the remainder costs $O(r/H)$ after normalization. This proves the family assertion. It also shows that we can prove (2) and (3) on $I$ itself and then add $O(U^{-1/100})$ to transfer either estimate to $I_c$.

## 5. Rotation on one octave

Let $\alpha=\log_2 3$ and $R=\lfloor B/3\rfloor$. Choose coprime $p,q$ with $1\le q\le R$ and $|q\alpha-p|\le 1/R$ by pigeonholing fractional parts and reducing the fraction. We use
$$
|q\ln 3-p\ln 2|\gg q^{-13.3}
$$
as quoted from Simons and de Weger in [Lagarias, *Ternary expansions of powers of 2*, proof of (2.4), p. 11](https://arxiv.org/pdf/math/0512006#page=11). Thus $q\gg B^{1/13.3}$. The $q$ points $\theta_j=\{j\alpha\}$, $0\le j<q$, each differ by at most $1/R$ on the circle from the corresponding grid points $\{jp/q\}$. In any arc of length $l$ their count is $ql+O(1)$, uniformly also after reflecting or translating the points.

Use $F(u)=f(\lfloor X2^u\rfloor)$ for $0\le u<1$, with addition of arguments taken modulo one. If $x=\lfloor X2^u\rfloor$ passes (1) at size $B$, then
$$
F(u+\theta_j)=F(u)\qquad(0\le j<q).
$$
Indeed the new real argument before rounding is the old one multiplied by $2^a3^j$ with $a=-\lfloor j\alpha\rfloor-\lfloor u+\theta_j\rfloor$. This has $|a|\le B$ and ratio between $1/2$ and $2$. Rounding the original argument first costs an additional integer translation in $\{0,1,2\}$, which (1) allows.

For any arc $J$ of length $l$, the measure inside $J$ where this comparison could fail is $O(l B/\sqrt U+2^t3^B/X)$. Indeed its integer anchors lie in at most two intervals of total length $O(Xl+1)$, and each integer has weight $O(1/X)$, so use (4). Averaging $\int_J F(u+\theta_j)\,du$ over $j$ and using the grid count gives, with $\mu=\int_0^1 F$,
$$
\left|\int_J(F(u)-\mu)\,du\right|
\ll l B/\sqrt U+2^t3^B/X+1/q .
$$
There is no factor of $q$ on the error, since all rotations work on the same good set.

For $I=[A,A+H)$ take the arc with endpoints $\log_2(A/X)$ and $\log_2((A+H)/X)$. Its length is comparable to $H/X$. Integrating by parts against $X(\ln2)2^u$ and using the last estimate on every initial subarc gives
$$
\left|\frac1H\sum_{x\in I}f(x)-\mu\right|
\ll \frac B{\sqrt U}+\frac{2^t3^B}{H}+\frac X{qH}.
$$
The weighted integral is the ordinary sum exactly, by the definition with the floor. The right side is $O(U^{-1/100})$ because $0.49/13.3-1/40>1/100$. Apply this also with $H=X$, then use §4. This proves (2).

## 6. How much can the landing state tell us about the time?

For $0\le j\le\lfloor L/2\rfloor$, put
$$
a_j=-\lfloor j\alpha\rfloor,\qquad y_j=\lfloor 2^{a_j}3^j x\rfloor .
$$
Each of these maps is injective in $x$ because its slope is at least one. Each $y_j$ is below $4X$. On success in (1) the landing states agree and the ordinary times differ by $a_j-j$, which decreases strictly with $j$.

Count the pairs $(x,j)$ for which $x$ passes (1), lands and has its time on the list for its landing state. For a particular destination $y$, its own time and landing state are fixed. There are at most $K$ possible $j$ by the distinct time shifts and at most one $x$ for each. Thus at most $4KX$ pairs occur. Divide by the number of choices of $j$ and by $H$, add (4) for failed anchors and transfer by §4. This proves (3). If $KX/H=o(\sqrt U)$, take $L=\lceil\sqrt{KX\sqrt U/H}\rceil$ for all sufficiently large $X$.

## 7. What a single counterexample would imply

Use the [Mazur predecessor theorem as recorded by ProofAtlas](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/). Both the set reaching 1 and, if nonempty, the set missing 1 have positive lower natural density. For the latter implication see also [the reduction in the reading notes](../SOURCES.md#checking-the-reduction-to-density-one).

Either set with positive lower density has positive lower proportion on every sufficiently large $[X,2X)$. Indeed if at least $\delta X$ starts below $X$ belong to the set, at least $\delta X/2-O(1)$ lie above $\delta X/2$. Double each until it first reaches $[X,2X)$. Membership is preserved, and each image has at most $1+\lceil\log_2(2/\delta)\rceil$ preimages in that range.

By (2) and §4, if there is any counterexample, **each** $I_c$ above must contain a positive proportion of anchors whose entire size-$B$ family misses 1, as well as a positive proportion whose entire family reaches 1. The constants may depend on the hypothetical exception. Consequently it would suffice to find even one sequence of such intervals and classes going to infinity on which the proportion reaching 1 tends to one.

This still requires evidence about which common futures actually reach 1. There is no independence between the members of a family. Counting them as separate chances of success would invalidate the inference.

## 8. Reproduction and related work

Run **node collatz/checks/meetings.js**. It verifies 753,192 instances of (6), including signed intercepts, and compares ordinary landing times directly with (5) on all 4,005 synchronized pairs among 14,400 deterministic tests. These finite checks concern the identities only. They do not estimate the asymptotic probabilities.

For fixed shifts and transfer of invariant sets to thin samples see [Petojević and Tamura, arXiv:2611.39424](https://arxiv.org/abs/2611.39424). For a different question about the frequency of permanent disagreements of two arms see [rStation paper 355](https://rstation.ai/problems/collatz/papers/355). A failure to meet by the specified deadline is not evidence that the two eventual outcomes differ.
