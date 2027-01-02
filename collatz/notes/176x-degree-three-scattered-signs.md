# Strict signs linear in scattered binary counts through degree three

2027-01-02. Complements [176v](176v-abelian-orbit-padding.md),
whose third-degree counterexample met only two padding identities.
Two further exact affine suffix equivalences now force a strong
restriction on actual Collatz-invariant labels in the same
linear-score class.

## Statement and external input

For a canonical binary word w of a positive integer, let N_p(w)
be the number of scattered (not necessarily consecutive) occurrences
of a binary pattern p. N_empty=1. Suppose a strictly nonzero real
score has the form
\[
                  S(w)=\sum_{|p|\le3}\alpha_p N_p(w),
      \qquad f(n)=\operatorname{sgn}S([n]),\quad f(Tn)=f(n).
\]
All coefficients are fixed reals; no uniform score margin is
assumed. The shortcut map T halves evens and sends odd n to
(3n+1)/2. Then **f has one color of natural density one**.
Using the fixed-target positive-lower-density predecessor theorem,
f is constant. The density-one restriction itself uses only
the exact affine identities and an elementary binomial bound.

The retained external input is Lech Mazur,
[Positive Lower Density of Collatz Predecessors, Sept 6 2026](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/).
Rechecked the exact public theorem
[predecessors_positive_lower_density](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html)
and the [source supplement record](https://www.proofatlas.ai/sources/positive-lower-density-collatz-predecessors/).
For each positive a not divisible by 3 the starts reaching a
under ordinary Collatz have positive lower natural density.
A published formal verification is reported; we did not rerun
the supporting library, whose import closure is not supplied
in full by the new companion supplement alone. No peer-review
or independent cold-build claim. Each nonempty invariant
color then has positive lower density: choose a representative,
halve until odd, and take an odd shortcut (giving a unit mod 3).
Shortcut and ordinary invariance of f are equivalent since
doubling/halving preserves color. All ordinary predecessors
of the chosen target have its color. Thus a density-zero
nonempty color is excluded by this input alone.

The conclusion applies in particular to matrix scores with
\(A_i=\lambda_i(I+N_i)\), real nonzero lambda_i, and every
ordered product of four of the N_i zero. Expanding the word
product gives the above counts times the product of lambda_i.
Negative lambda_0 is impossible: for any fixed prefix,
the count score along appended zeros is a polynomial in the
number of zeros, whose eventually constant nonzero sign
could not cancel an alternating scalar sign. Then lambda_1
must also be positive, by the same argument appending
(01)^k to any odd prefix. Hence both scalars can be ignored.
This includes the degree-three truncated free algebra model
from 176v. It does NOT claim arbitrary class-three matrix
groups are of this particular linear-score type.

## 1. Suffix bridges and two statistics

For an odd canonical word, write b for its number of ones,
a for its number of zeros (no trailing zeros), and t_i for
the zeros before its i-th one, i=1,...,b. Define
\[
 \begin{split}
 d&=\sum_i t_i=N_{01},\quad D_i=t_i-i+1,\quad h=D_b=a-b+1,\\
 \mathcal U&=\sum_i(D_i-h),\quad \mathcal V=\sum_i(D_i-h)^2,
 \quad\mathcal W=\sum_i(i-1)(D_i-h).
 \end{split}
\]
Appending 01 to an odd word preserves its color, as
T²(4n+1)=2T(n), and increments b by one, extending D_i with h.
It leaves h,U,V,W unchanged. Every integer h is realizable
by an odd word: choose all ones for h<=0, or a word with two
ones and sufficiently many zeros between for h>0.

For a suffix X of length l, integer value r, the exact shortcut
lift is \(T^l(2^l n+r)=3^{J_l(r)}n+T^l(r)\). The following
two pairs have identical affine endpoints, independent of n:
\[
\begin{array}{c|cc|c|c}
 & X&Y &(J,T^{l}r)&
 (\#0-\#1)(X),(\#0-\#1)(Y)\\ \hline
 I&0001&00011&(2,1)&2,1\\
 II&010001&01001011&(3,8)&2,0
\end{array}
\]
Each entry uses its own word length l including initial zeros.
Invariance gives f([n]X)=f([n]Y) for all n>=1, even when
the lengths differ. For odd appended words, h changes by the
suffix zero-minus-one count delta, whether the original prefix
is odd or even (we will use odd prefixes). Thus if there were
a nonzero affine function of h whose sign determined f for
all odd words except at its zero, one of these pairs could
choose two h values of opposite sign: if the zero is nonintegral,
use distance one, and if integral use distance two. The
original h can be any integer. This is a contradiction.
More generally a nonzero real polynomial in h of degree<=2
taking both positive and negative values on the integers
always has strictly opposite signs at two integers distance
one or two. Take consecutive nonzero integer values at a
change of sign; at most two intermediate zeros exist, and
if there are two consecutive zeros of a quadratic, the signs
on either side are equal, not opposite. The two suffix pairs
therefore exclude opposite integer signs of such a polynomial
when its nonzero evaluations determine f.

## 2. Eliminate all coefficients of patterns ending in zero

Assume f is nonconstant. For any canonical word w append k
zeros. Its score is a polynomial
\[
 S(w0^k)=\sum_{r=0}^3 {k\choose r}
      \sum_{|u|\le3-r}\alpha_{u0^r}N_u(w),
\]
where r=0 denotes the original score. This is exact by
splitting an occurrence according to its letters in the
appended block. The sign of every such score equals f(w),
so any nonzero highest coefficient determines its sign.

The cubic coefficient is alpha_000. If nonzero, all labels
are equal. Hence it is zero. Now the coefficient of binom(k,2)
is alpha_00+alpha_100 b. If not identically zero, append
(01)^m to an arbitrary odd word first and let m tend to
infinity. This coefficient has one eventual nonzero sign
independent of the prefix, forcing constancy on odd words
and therefore through halving on all words. Consequently
both coefficients vanish.

The coefficient of k is now
\[
 L=\alpha_0+\alpha_{10} b+\alpha_{010}d+
                              \alpha_{110}{b\choose2}.
\]
Since \(d={b\choose2}+bh+\mathcal U\), along alternating
padding this becomes
\[
 (\alpha_{010}+\alpha_{110}){b\choose2}
  +(\alpha_{10}+\alpha_{010}h)b
  +\alpha_0+\alpha_{010}\mathcal U.
\]
A nonzero quadratic coefficient again implies constancy.
If the affine coefficient of b is not identically zero,
it determines f at every h where nonzero, by letting the
number of alternating blocks tend to infinity and then
using the highest trailing-zero coefficient. If it is
nonconstant in h, Section 1 contradicts the sign change.
If it is a nonzero constant, all labels are equal. Thus
alpha_010=alpha_110=alpha_10=0. The remaining constant
alpha_0 must vanish by the same trailing-zero argument.
Every coefficient whose pattern ends in zero is zero.
No score equality has been inferred from equality of signs;
only nonzero leading coefficients have been used.

## 3. Terminal-one score normal form

The remaining score has eight coefficients:
\[
 S=\alpha+\beta b+\gamma{b\choose2}+\delta{b\choose3}
                     +\eta d+\theta N_{001}+\xi N_{011}
                     +\zeta N_{101}.
\]
For odd words put \(S_1=\sum D_i,\ E=\sum D_i^2,\ 
H=\sum(i-1)D_i\). Direct occurrence counts give
\[
 \begin{aligned}
 d&={b\choose2}+S_1,\\
 N_{001}&={b\choose3}+H+(E-S_1)/2,\\
 N_{011}&={b\choose3}+(b-1)S_1-H,\\
 N_{101}&={b\choose3}+{b\choose2}+2H-(b-1)S_1.
 \end{aligned}
\]
For example N001=sum binom(t_i,2), N011=sum (b-i)t_i,
and N101+N011=sum (i-1)t_i. Thus the score has the form
\[
 S=P(b)+A S_1+B(b-1)S_1+C H+D E
\]
where P is a polynomial of degree <=3, and
A=eta-theta/2, B=xi-zeta, C=theta-xi+2zeta, D=theta/2.
Write \(P=P_0+P_1 b+P_2{b\choose2}+P_3{b\choose3}\).
The exact substitution
\(S_1=bh+\mathcal U,\ H=h{b\choose2}+\mathcal W,\
 E=bh^2+2h\mathcal U+\mathcal V\) gives
\[
\begin{aligned}
S={}&P_3{b\choose3}
 +[P_2+(2B+C)h]{b\choose2}\\
 &+[P_1+Ah+Dh^2+B\mathcal U]b\\
 &+P_0+(A-B+2Dh)\mathcal U+C\mathcal W+D\mathcal V .
\end{aligned}                                                    \tag{1}
\]
All quantities except b stay fixed under appending 01.
By constancy of the labels and the highest-coefficient
sign test as b tends to infinity, P3 must vanish. The
quadratic coefficient is affine in h, so the Section 1
suffix bridges force it to vanish identically as well:
P2=0 and C=-2B. Otherwise it is a nonzero constant
or takes opposite integer signs, both impossible for
a nonconstant invariant label.

## 4. Eliminate the mixed coefficient and derive density one

The remaining coefficient of b is
\[
                      L(h,\mathcal U)=P_1+Ah+Dh^2+B\mathcal U.
\]
At every odd prefix where this is nonzero, its sign is f.
For a suffix with k ones, let z_j count suffix zeros before
its jth one; set delta_j=z_j-j, delta=delta_k, and
\(e=\sum_{j=1}^k(\delta_j-\delta)\).
When appended to an odd word the new h is \(h+\delta\),
and the new U is \(\mathcal U-b\delta+e\): all old
deviations relative to h lose delta, and new ones contribute
delta_j-delta. For pair II in Section 1, the two (delta,e)
values are (2,-2) and (0,2).

Consider the odd prefixes \(P_m=1001(01)^m1\), m>=0.
They have b=m+3, h=0, U=m+1: the first deviation and
last deviation are zero, the intervening m+1 deviations
are one. After appending pair II, the two (h,U) values
are (2,-m-7) and (0,m+3). If B is nonzero, the two
leading linear-in-b coefficients in (1) have strictly
opposite signs for sufficiently large m, contradiction
to the exact suffix equivalence. Thus B=0 and C=0.

Only \(L(h)=P_1+Ah+Dh^2\) remains. If identically zero,
P1=A=D=0 and (1) reduces to constant P0; strictness forces
a constant sign. Otherwise Section 1 excludes opposite
signs on the integers. Hence there is a sign e such that
every odd word with h outside the at most two integer
roots of L has label e. Since the coefficients ending in
zero were eliminated, and f invariant under doubling
in any case, the same is true of every integer whose
odd part has imbalance outside that finite set.

For all integers in octave [2^t,2^(t+1)), the proportion
whose odd part has any specified h is O((t+1)^(-1/2)),
uniformly in h. Indeed for valuation v of 2, the odd part
has binary length ell=t+1-v. If ell>=2, its first and final
bits are one, and the middle ell-2 bits range uniformly.
The maximum atom of their one count is O(ell^(-1/2)) by
the central binomial coefficient bound, hence so is any h
atom. For v<=t/2, average this estimate over valuations;
the remainder v>t/2 has exponentially small total proportion.
The exceptional ell=1 is included there for large t.
There are finitely many roots, so the exceptional set is
density zero on octaves and therefore on initial segments
(sum the geometric octave sizes, using the next full octave
for a last partial one). Thus f has natural density one in
one color. The retained Mazur input implies that any nonempty
opposite color instead has positive lower natural density,
contradiction. This completes the stated conditional
classifier exclusion. Notice that the density-one property
was deduced, not assumed for actual Collatz convergence.

## 5. Reproducibility and limits

Run python3 collatz/checks/degree-three-sign-check.py.
4096 literal affine suffix-pair identities, 20460 exact
trailing-zero polynomial cells, 2048 alternating-invariant
checks, 2560 terminal-one polynomial checks, and 101
mixed-coefficient separating prefixes pass. Exact binomial
octave masses at four sample scales test the counting
identity; the asymptotic bound is proved separately above.
Read 165/174q/176m/176u–w. The two suffix patterns and the
leading-coefficient argument replace the failed loop approach.
No independent replication or Lean verification of the new
proof, nor independent rebuild of the external lower-density
statement. Arbitrary nonlinear functions of scattered counts,
general class-three groups, and all larger degree models
remain unresolved. No construction of a correct classifier,
and no resolution of classical Collatz.
