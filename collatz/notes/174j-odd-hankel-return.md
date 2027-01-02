# Note 174j — Finite odd-state Hankel recovery with a finite valuation alphabet

**2027-01-01 (Toronto).** Working mathematical result; not a proof of
Collatz. No assumption about the characteristic roots of a fitted recurrence
is needed. The limitation is a quantitative rank hypothesis on the observed
prefix, not a universal bound on that rank.

## 1. Statement and sources

Use the consecutive odd states of the classical positive-integer map:
$$
 A(x)=(3x+1)/2^{v_2(3x+1)},qquad x>0	ext{ odd}.
$$
Let $x_i=A^i(x)$ for $0\le i\le N$. Let
$E=\{v_2(3x_i+1):0\le i<N\}$, $m=|E|$. We count **distinct**
valuations, not the largest exponent. For a word of length $L=N+1$, let
$$
 H_w=(x_{i+j})_{0\le i<L-w,\;0\le j\le w},\quad
 k=\operatorname{rank}_{\mathbb Q} H_{\lfloor N/2\rfloor}.
$$

**Finite recovery criterion.** Suppose $d\ge k$, $d\ge1$, and
$$
 N\ge\max\{2d,\binom{d+m}{m}\},\qquad
 2^{N-d+1}>(x+1)3^{d-1}. \tag{1}
$$
Then the entire actual odd orbit is eventually periodic; its first
repeated state occurs at index at most $m^k\le m^d$. The width-$k$
kernel of the observed word is one-dimensional and its monic polynomial
is the minimal constant-coefficient recurrence $P$ of the infinite odd
orbit. Write $P=Z^a F$ with $F(0)\ne0$. Its least preperiod is $a<k$;
its least period is the least $p>0$ such that $F\mid Z^p-1$, and
$a+p\le m^k$. This includes the possibility of nontrivial cycles.

**Attribution/scope.** The finite Hankel extension, polynomial branch
propagation, three-copy argument and backwards integrality technique are
from Yakun Wang, *Finite Hankel Rank, Orbit Peaks, and Explicit Return
Bounds for the Collatz Map*, December 30, 2026, specifically the rank
profile/extension lemmas and the state-recovery proof in the section
“Three copies of a branch word” ([pinned TeX source](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/hankel-rank/paper/main.tex)).
Wang's recovery theorem uses the **consecutive shortcut states** (or
weighted binary parity words); its odd-sample results concern bounds on
missing peaks. Here the recovery argument is adapted to consecutive
**odd-accelerated states**, with a finite observed valuation alphabet,
$m+1$ copies and variable halving denominators.

Also compare Lyapunov Weaver, [*Holonomic rigidity and finite recurrence
bounds for Collatz trajectories*, v1, November 5, 2026](https://rstation.ai/problems/collatz/papers/106),
Theorems 1–3: eventual periodicity from infinite P-recursive states in
ordinary or fixed odd-stride time, and finite bounds under specified
characteristic-root restrictions. The present finite test admits arbitrary
rational recurrence polynomials, but has an observed-alphabet-dependent
length. No novelty or priority claim against all literature is made.

## 2. Finite data and propagation of the branch identity

Write $S$ for left shift on one-sided sequences. We recall the linear
algebra to make the input precise. For any finite rational word, the
ranks of $H_w$ are
$$
 \operatorname{rank}H_w=\min(w+1,L-w,k).
$$
Indeed, writing $I_w$ for the width-$w$ kernel as a space of polynomials,
$I_w+ZI_w\subseteq I_{w+1}$; once $I_w\ne0$, multiplication by $Z$
of a maximal-degree element adds at least one dimension. The rank
therefore cannot increase after a kernel first appears (including the
step where one appears). Transposition exchanges widths $w$ and
$L-1-w$; the ranks increase at unit slope until the first kernel,
stay constant on the middle plateau, then decrease symmetrically.
This also covers the all-zero word.

Thus $H_d$ has a nonzero relation. Take one of actual degree $h\le d$.
Since the word begins with $x>0$, $h\ge1$; solve this recurrence
forward from the first $h$ values to obtain an infinite rational sequence
$y$. The observed equations guarantee agreement through index
$N-d+h$. Its minimal monic annihilator $P$ has degree
$1\le l\le h\le d$. In particular we know agreement
$$
 y_i=x_i\quad(0\le i\le J),\qquad J=N-d+l. \tag{2}
$$
The space $V=\operatorname{span}_{\mathbb Q}\{S^j y:j\ge0\}$
has dimension $l$ and is shift invariant. Adjoin the constant sequence
$1$, obtaining a shift-invariant space $U$ of dimension at most
$l+1$. The space spanned by pointwise products of $m$ members of $U$
is shift invariant and has dimension at most
$$
 D_l=\binom{l+m}{m}.
$$
This follows by taking all degree-$m$ monomials in a basis of $U$.
The residue sequence
$$
 C_i=\prod_{e\in E}(2^e y_{i+1}-3y_i-1)
$$
belongs to that space. The Cayley–Hamilton theorem applied to the shift
on this finite-dimensional space gives a monic recurrence of order at
most $D_l$ for $C$ (if the space is zero the conclusion is immediate).
It has $J$ initial zero entries by (2). Since $m\ge1$,
$D_d-D_l\ge d-l$, so (1) yields $J\ge D_l$.
Consequently $C_i=0$ for **every** $i\ge0$.

Starting at $x>0$, the residue identity gives at each index a unique
formal choice $e_i\in E$ with
$$
 y_{i+1}=f_{e_i}(y_i),\qquad f_e(t)=(3t+1)/2^e. \tag{3}
$$
Indeed all these branches are positive and pairwise distinct on positive
inputs. This proves positivity and uniqueness inductively, **not** yet
integrality or the correct valuation. A fitted rational recurrence is
not allowed to select the actual branch without proof.

## 3. The many-copy lemma

Suppose a positive rational sequence satisfies (3) and a monic recurrence
of order $l\ge1$. Suppose $m+1$ distinct starting values of this
sequence, at positions $i_0,\ldots,i_m$, begin the same formal branch
word of length $l-1$. Then their entire infinite branch strings agree.

Proof: put $t_j=y_{i_j}$. For $0\le r<l$, the common branch prefix
gives $y_{i_j+r}=\alpha_r t_j+\beta_r$ where
$\alpha_0=1,\beta_0=0$. Extend the sequences $\alpha,\beta$ by
the same monic recurrence as $y$. Equality on the first $l$ terms
forces this affine interpolation for all $r\ge0$ and every $j$.
Induct on $r$ that $\alpha_r\ne0$. At time $r$, the $m+1$
inputs are pairwise distinct. By the pigeonhole principle two take the
same branch $f_e$. As functions of the original $t_j$, the two
affine functions
$$
 \alpha_{r+1}t+\beta_{r+1},\quad
 f_e(\alpha_r t+\beta_r)
$$
agree at two distinct arguments and hence everywhere. Each of the
$m+1$ positive inputs has a unique choice (3), so all choose that same
$e$. In particular $\alpha_{r+1}=3\alpha_r/2^e\ne0$. The
induction proves the lemma. For $m=1$ the argument works with two
starts; for $l=1$ the initial word is empty.

## 4. Late windows and reverse integrality

We prove that in **every** window of $m^l+1$ consecutive positions of
the formal continuation $y$, two values agree. Suppose there is a
window with no repetition. Each start has one of at most $m^{l-1}$
branch words of length $l-1$, including branches beyond the window.
Some word occurs at least $m+1$ times. Section 3 produces two
positions $s,s+q$ with identical infinite branch strings, $q>0$.
Thus those branches are $q$-periodic from $s$. In one period let
$H=\sum_{j=s}^{s+q-1}e_j\ge q$. For $i\ge s$,
$$
 y_{i+q}=\rho y_i+\beta_i,\qquad
 \rho=3^q/2^H,\qquad \beta_{i+q}=\beta_i.
$$
Here $\rho\ne1$ by prime factorization. It follows that
$Z^s(Z^q-1)(Z^q-\rho)$ annihilates $y$. The last factor is
coprime to the first two. Split its minimal monic recurrence as
$$
 P=P_0 B,\quad P_0\mid Z^s(Z^q-1),\quad B\mid Z^q-\rho,
 \quad u=\deg P_0,\ v=\deg B,\ u+v=l.
$$
The polynomial $P_0$ is integral by the monic-factor form of Gauss's
lemma, and all its roots have absolute value at most one. If $v=0$,
$P_0(S)y=0$ already. For $v>0$ we need to remove the transient
dilation part $B$. In odd-accelerated time $H$ can be larger than
$q$; the shortcut proof's assertion of an *odd* constant term after
scaling is not available unchanged.

**Local factor lemma.** Put $B=\sum_{j=0}^v b_j Z^j$, $b_v=1$,
so $b_0\ne0$. Write
$\mathbb Z_{(2)}=\{a/b\in\mathbb Q:b\text{ odd}\}$.
Then
$$
 \frac{b_j}{2^j b_0}\in\mathbb Z_{(2)}
 \qquad(0\le j\le v). \tag{4}
$$
Indeed the monic reciprocal $Z^v B(1/Z)/b_0$ divides
$Z^q-2^H/3^q$. Substitute $2Z$ and divide the reciprocal by
$2^v$ to make it monic; the result divides
$Z^q-2^{H-q}/3^q$, a monic polynomial over
$\mathbb Z_{(2)}$. Its monic factor also belongs to
$\mathbb Z_{(2)}[Z]$, by Gauss's lemma over this localization of
the integers (or by integral closedness). The coefficient at
degree $v-j$ is $b_j/(2^j b_0)$, proving (4).

Let $w_i=(P_0(S)y)_i$ and $z_i=2^i w_i$.
Put $R=N-d+1$. From (2), $w_i$ is an integer through
$J-u=N-d+v=R+v-1$. The equation $B(S)w=0$ becomes
$$
 z_i+\sum_{j=1}^v\frac{b_j}{2^j b_0}z_{i+j}=0.
$$
The final $v$ terms $z_R,\ldots,z_{R+v-1}$ belong to
$2^R\mathbb Z_{(2)}$. By (4) backwards induction propagates this
divisibility down to $z_0$. Also $z_i$ is an ordinary integer for
$i<v$, since $R\ge1$. Hence these first $v$ terms are integer
multiples of $2^R$.

On the other hand, (3) and $e_i\ge1$ give
$y_i+1\le (x+1)(3/2)^i$. The bounds on the roots of $P_0$
imply $\sum_j |[Z^j]P_0|(3/2)^j\le(5/2)^u$. For $0\le i<v$,
$$
 |z_i|\le(x+1)3^i(5/2)^u
 \le(x+1)3^{l-1}\le(x+1)3^{d-1}<2^R.
$$
All the first $v$ terms therefore vanish. Since $B$ is monic,
$B(S)w=0$ propagates those zeros, giving $P_0(S)y=0$.
As $P_0\mid Z^s(Z^q-1)$, $y_{s+q}=y_s$, contrary to the
distinctness of the window. This proves the late-window assertion.

## 5. The fitted sequence is the integer orbit

If the formal choices first disagree with the actual odd valuation at a
positive odd integer, too large a choice gives a reduced dyadic fraction
with denominator at least two. Too small a choice gives a positive
even integer; the very next formal step then has odd numerator and
denominator at least two. From a reduced dyadic fraction $a/2^h$
with $h\ge1$ and $a$ odd, every formal branch gives
$$
 (3a+2^h)/2^{h+e}
$$
with odd numerator, hence strictly increasing reduced denominator.
All later states would be distinct, contradicting Section 4 in a
sufficiently late window. Therefore all formal choices are actual
valuations and $y_i=x_i$ for all $i\ge0$. In particular a repeat
occurs by $m^l$, using the window starting at zero.

It remains to read the recurrence from the observed word. For an
infinite sequence of minimal degree $l$, (Q(S)y) satisfies $P$
and vanishes identically if it has at least $l$ initial zeros.
Thus on a word of length $L\ge2l$, the width-$w$ kernel
(for $w+l\le L$) consists exactly of multiples of $P$.
At widths $l-1,l$ this gives ranks $l,l$; the rank profile in
Section 2 gives central rank $k=l$. In particular the width-$k$
kernel determines $P$ uniquely up to a scalar.

Since the actual odd map is deterministic, for all $s\ge0,q>0$,
$$
 x_{s+q}=x_s\quad\Longleftrightarrow\quad
 P\mid Z^s(Z^q-1).
$$
Writing $P=Z^a F$, $F(0)\ne0$, gives the preperiod and period
claimed in Section 1. Positivity implies $F$ is not constant
(otherwise an eventual state would be zero). The bound is $m^k$
because $l=k$. This proves the criterion.

## 6. A shorter certificate and a quantitative obstruction

If a supplied monic recurrence of order $l$ has coefficients in
$\mathbb Z_{(2)}$ and its continuation agrees with the observed
integer states for at least $J+1$ entries where
$J\ge\binom{l+m}{m}$, the magnitude test in (1) is not needed.
Section 2 propagates the formal branch equation and the monic
recurrence keeps every value in $\mathbb Z_{(2)}$. Section 5's
wrong-valuation analysis is now a direct contradiction of that
2-local integrality. Thus the continuation is the actual orbit.
Apply the many-copy lemma to a hypothetical initial window of
$m^l+1$ distinct states. Two selected states have identical
infinite branch choices. After $r$ common choices their difference
is $3^r(x_i-x_j)/2^{H_r}$, with $H_r\ge r$. Its integrality for
every $r$ forces $x_i=x_j$. Hence a repeat occurs by $m^l$.
The certificate applies, for example, when a primitive integral
recurrence relation has an odd leading coefficient and enough
consecutive verified equations to give the required agreement.

An infinite nonperiodic orbit with at most $M\ge2$ distinct valuations
must have central prefix rank $k_N$ satisfying
$$
 \liminf_{N\to\infty}\frac{k_N}{N^{1/M}}\ge (M!)^{1/M}. \tag{5}
$$
To see this, for any $0<c<(M!)^{1/M}$, suppose
$k_N\le cN^{1/M}$ on an unbounded sequence of lengths.
Then $N\ge2k_N$ for large such $N$, and for $m_N\le M$
$$
 \binom{k_N+m_N}{m_N}\le\binom{k_N+M}{M}
 \le (c^M/M!+o(1))N<N.
$$
The size condition holds for fixed $x$, since $k_N=o(N)$.
The criterion would produce a repetition, a contradiction. If the
alphabet has only one value, the constant-choice difference argument
already implies periodicity (indeed a fixed point): apply it to the
first two states. No bound on the rank or alphabet size for general
orbits is established here.

## 7. Reproduction and status

Run from the repository root:

```sh
python collatz/checks/odd-hankel-return.py
```

The script uses exact rational arithmetic and SymPy (monic rational
factor and polynomial controls). It tests actual finite odd orbits,
the many-copy affine step, the local factor lemma and backwards
congruences, wrong-valuation denominator growth, and polynomial
product-space dimension controls. These are diagnostics rather
than premises of the proof. Replay output (Python 3, SymPy 1.14.0):

```text
orbit certificates: 145; N>2000 skipped: 367; short central-rank checks: 3072; qualifying: 30
affine branch assignments: 16739
monic factor controls: 419; backward congruences: 2933
wrong initial exponents: 1280; later denominator updates: 7680
polynomial product-space controls: 36
```
All actual starts tested reach 1; that
observation is not extended to other starts.

The source's [verification index](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/hankel-rank/verification.md)
links its Lean definitions and declarations for 25 numbered results,
including the shortcut state recovery, and explicitly distinguishes its
one external logarithmic-bound hypothesis (BLS). That is not a Lean
verification of this odd-accelerated extension. No local Lean kernel
replay or independent mathematical review of this extension has been
performed. The argument does not exclude a nontrivial cycle and does
not establish (1) for arbitrary starts. In particular (5) is an
obstruction for a restricted class of hypothetical escaping orbits,
not an argument against all such orbits.
