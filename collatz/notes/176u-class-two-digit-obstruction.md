# Class-two digit groups and two binary statistics

2027-01-02. Continuation of [176t](176t-central-padding-obstruction.md)
by a different counting argument. It uses only two elementary
Collatz identities, not the prefix/suffix component-mixing argument,
density, random matrices, or a bound on score margins.

## Statement

Use shortcut T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
Let f on positive integers take signs -1,+1 with f(Tn)=f(n).
Use canonical most-significant-first binary words.

For a binary word w, let b(w) be its number of ones, a(w) its
number of zeros, and d(w) its number of ordered pairs of positions
consisting of a zero before a one. Suppose f on canonical words
depends only on b and d:
\[
                     f([n])=G(b([n]),d([n])).
\]
Then f is constant. In fact it suffices that labels be identified
by the triples (a,b,d): appending trailing zeros preserves f and
does not change b or d, and lets two words with equal b,d attain
equal a.

As a consequence, suppose strict nonzero signs are given by
\[
            f(n)=\operatorname{sgn}(u A_{[n]}v),\qquad
            u A_{[n]}v\ne0 .
\]
If the invertible digits generate a nilpotent group of class at
most two, f is constant. This covers nonabelian Heisenberg-type
matrix groups, not just the virtually abelian groups of 176t.
More generally the conclusion holds whenever products for equal
(a,b,d) are equal up to positive scalars, including noninvertible
matrices satisfying the central commutation relation in Section 2.

The proof is fully elementary. This is an exclusion of a
representation class; it does not assert that the reach-1 labels
are expressible in the hypothesized form.

## 1. The adjacent-statistic bridge

The two identities used, from [165 §1](165-two-coordinates.md), are
\[
 f(2n)=f(n),\qquad f(4n+1)=f(n)\quad(n\text{ odd}).
\]
The second follows since T²(4n+1)=3n+1=2T(n) for odd n.
Thus appending a zero always preserves color, and appending 01
preserves color for every odd prefix. The latter move increases
b by 1 and d by a+1, since each of the a old zeros and the new
zero is paired with the appended one:
\[
                 (a,b,d)\xrightarrow{01}(a+1,b+1,d+a+1).
\]

Every pair b>=2,d>=0 is realized by the odd word consisting of
b-1 ones, d zeros, and then one final one. Its a=d. For b=1 the
only possible d is zero.

Fix b>=3 and d>=3. Consider the two odd canonical words
\[
   P=1^{b-1}0^d1,\qquad Q=1^{b-2}00\,1\,0^{d-3}1 .
\]
The first has statistics (d,b,d). In the second, each of the two
zeros before the last two ones contributes twice and each of the
remaining d-3 zeros once. It has statistics (d-1,b,d+1).
Consequently appending 01 to each gives
\[
\begin{array}{c|ccc}
 &a&b&d\\ \hline
 P01 &d+1&b+1&2d+1\\
 Q01 &d&b+1&2d+1\\
 Q010&d+1&b+1&2d+1 .
\end{array}
\]
The two appending identities and equality of the final triples
give
\[
                        G(b,d)=G(b,d+1).
\]
This is exact for every b>=3,d>=3. The words are canonical, odd
before the move, and all exponents of word powers are nonnegative
(including d=3). No limit is used.

It follows that for each b>=3 there is one tail color L_b on
all d>=3. The first word alone gives
\(G(b,d)=G(b+1,2d+1)\). In particular \(L_b=L_{b+1}\)
for every b>=3; call this common sign L.

There are no remaining exceptional small statistic classes.
For b>=3 and d>=1 use the word with a=d above and append 01,
giving d'=2d+1>=3 in layer b+1. Its sign is L. For d=0 append 01
to the all-ones word, giving d'=1, already handled.
For b=2 every d>=0 maps to b=3 via 01. Finally b=1,d=0 maps to
b=2,d=1 from the word 1. Hence all G(b,d) equal L, and trailing
zeros add no cases. Notice the argument proves full constancy
directly, not just a single-color cylinder.

Equivalently, the only invariant equivalence-class function on
the statistic pairs under these two arithmetic relations is constant.
The same proof works for labels in any set, not only binary signs,
if identical statistic triples imply identical labels.

## 2. Application to class-two and central-commutation pairs

Suppose there is a matrix C such that
\[
               A_1A_0=A_0A_1 C,\qquad CA_i=A_i C\quad(i=0,1).
\]
For a word with counts a,b let c=ab-d, the number of one-before-zero
pairs. Bubble sorting every adjacent 10 into 01 introduces one
copy of C; by centrality the copies can be moved to the end.
Each such swap reduces c by exactly one, and after c swaps the
word has sorted form all zeros followed by all ones. Therefore
\[
                       A_w=A_0^a A_1^b C^{ab-d}.
\]
No inverse or cancellation is required for this identity, so it
also holds for singular A_i or C if the central relation holds.
Positive scalar factors at each commutation would likewise be
harmless for strict signs.

If A0,A1 are invertible and their generated group has nilpotency
class at most two, every group commutator is central. In particular
\(C=(A_0A_1)^{-1}A_1A_0\) is central and satisfies the displayed
relation. Thus actual matrix products are fully determined by
(a,b,d), and Section 1 applies. The same reasoning works when
the images of A0,A1 generate a class-two group in GL modulo the
central subgroup of positive scalar matrices, by using the
reordering identity in that quotient. Negative projective factors
are not silently discarded.

A nonabelian example is \(A_0=I+E_{12}\), \(A_1=I+E_{23}\) in
dimension three. Their commutator C above equals \(I-E_{13}\),
which is central in the group they generate and has infinite
order. They generate a genuinely non-virtually-abelian group:
any finite-index subgroup contains positive powers of both
generators, but their commutator is a nontrivial corresponding
power of C. This illustrates a new case not handled by 176t.
Adjoining an all-zero direct summand gives a singular example
of the central relation. These are examples of permitted algebraic
data, not nonconstant invariant classifiers.

## 3. An independent negative check on a proposed suffix-collision shortcut

A preliminary alternative was to seek two distinct suffix words
of length l that have the same (a,b,d), same shortcut odd count
j, and endpoint constants differing by a nonzero multiple of 3^j.
The parity lift would then give an exact nonzero translation
period on one arithmetic progression. An exhaustive integer
search through length 23 found none. There is actually an elementary
reason, independent of the matrix products: for a suffix value
0<=r<2^l and j_i=J_i(r), at every date i<=l,
\[
                       0\le T^i r<3^{j_i}2^{l-i}.
\]
Start at i=0, taking T(0)=0. Before the next step the bound M on
the right is an even positive integer. An even input is at most
M-2, so its image is at most M/2-1. An odd input is at most M-1,
so its image is at most (3M-2)/2=3M/2-1. This proves the
strict bound by induction. Thus at date l the endpoint lies
in the single complete residue interval 0,...,3^j-1. Congruence
modulo 3^j for equal j already implies exact equality. This
rules out the proposed direct period certificate, not other
ways of using product collisions. The proof of Section 1 avoids
this dead end entirely. The finite exhaustive search was a
diagnostic (build and run collatz/checks/nilpotent-collision.cpp with a C++17 compiler); the short exact controls below exercise the bound
and are not claimed to reproduce the full search.

## 4. Reproduction, limitations

Run python3 collatz/checks/class-two-label-check.py (SymPy).
It checks 4092 exact ordered products (the nonabelian Heisenberg
pair and its singular enlargement, every word through length 10),
1404 adjacent-statistic bridges (b=3..20,d=3..80), 2808 literal
01 identities on the constructed odd inputs, 1135 abstract
statistic states linked by the explicit identities, and 196610
suffix endpoint bound path cells through length 13. All pass.
The group and statistic proofs above are separate from the finite
checks.

Read 163/165/174q/176s/176t before the increment. The proof uses
only the already elementary arithmetic identities from 165, not
the external lower-density or pair asymptotics; no literature
priority claim. No independently replicated proof or Lean check
is available. This does not yet cover arbitrary higher nilpotency
class, finite extensions of nonabelian class-two groups, or
general noncommuting matrix pairs. It does not construct the
hypothesized classifier. Classical Collatz remains unresolved.
