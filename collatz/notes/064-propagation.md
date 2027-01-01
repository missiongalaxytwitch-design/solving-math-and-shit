# A failed tripling test forces another one nearby

1 January 2027 · Finite certificate · [87 paths and verifier](../checks/propagate.js) · [Log](../LOG.md)

Use the shortcut $T$ halving an even input and sending an odd input to $(3x+1)/2$. Write $G(x)$ if $x$ eventually reaches 1. Define a witness to be a positive integer $u$ satisfying
$$
             u\equiv5\pmod6,\qquad G(u),\qquad \neg G(3u).
$$

**Theorem.** For every witness $u$ there is a witness $v$ with
$$
                              \frac76 u\le v\le203u. \tag{1}
$$
The proof produces at most 14 candidates for $v$ from $u$, each given by an explicit formula on a progression. It does not tell us which candidate would be a witness.

[Note 060](060-tripling.md) gives the existence of a witness if Collatz fails. Consequently, if even one positive integer fails to converge, the witness set must be infinite. Given one witness $u_0$, for every real $B\ge u_0$ there must be a witness in $(B,203B]$. In particular for $X\ge u_0$ the count through $X$ is at least
$$
                   1+\left\lfloor\log_{203}(X/u_0)\right\rfloor.
$$
Indeed iterate (1), taking the first crossing of $B$ for the interval claim. The lower factor $7/6$ ensures escape to infinity, and the upper factor controls overshoot.

## 1. Turning the condition into a directed step

Put $x=3u$. Since $x+1=2T(u)$, the witness condition becomes
$$
            x\equiv15\pmod{18},\qquad \neg G(x),\qquad G(x+1).
$$
We construct a path from $x$ to $x+1$. Most moves preserve $G$ in both directions. The only exceptional move is a directed step $y\to y+1$ taken at
$$
              y\equiv15\pmod{18},\qquad 7x\le6y,\qquad y\le203x.
$$
This step has **no assumed implication**. On a path that begins at failure and ends at success, the first transition from failure to success must be such a step. Taking $v=y/3$ proves (1) since $y+1=2T(v)$. In particular the original step at $x$ is forbidden.

## 2. The path certificate

A row in [the verifier](../checks/propagate.js) gives a modulus $M$, a residue $r$ and a word. Start at $x=Mk+r$ for any integer $k\ge0$. Track the current value as $ak+b$, starting at $(M,r)$. After each move, halve both coefficients as long as they are both even, which preserves the label. Normalize the target $(M,r+1)$ the same way.

| Letter | Operation before normalization | Condition |
| --- | --- | --- |
| **o** | $z\mapsto3z+1$ | $a$ even and $b$ odd |
| **A** through **X** | $z\mapsto(2^jz-1)/3$ for letter position $1\le j\le24$ | $3\mid a$ and $2^jb\equiv1\bmod3$ |
| **q** | $z\mapsto z+1$ | $18\mid a$, $b\equiv15\bmod18$ and the two size bounds |

The inverse move gives a positive odd integer reaching $z$ after $j$ shortcuts. For **q**, check $6a\ge7M$, $6b\ge7r$, $a\le203M$ and $b\le203r$. This proves both bounds for every $k\ge0$. The final normalized coefficients must equal the normalized target pair.

For example, at $x=216k+15$ the word **oooCqooCqCqACAqo** ends at $27k+2=(x+1)/8$. The four candidate arguments $v$ are
$$
                   648k+47,\quad1944k+143,\quad2592k+191,\quad1536k+113 .
$$
Thus if $72k+5$ is a witness, one of those four must be a witness too.

The certificate uses 87 words, partitioning all 7,776 residues equal to 15 modulo 18 within a period of 139,968. There are 1,927 letters, including 307 directed steps. A word uses at most 58 letters, with at most 14 directed steps. Letters have different costs in ordinary shortcut steps.

Run **node collatz/checks/propagate.js**. The verifier checks the partition, all guards, both bounds, positivity and the endpoint identities with integer arithmetic. Separately it evaluates adjacent pairs of integer lifts, starting at $k=0,1,2^{121}+11$, replaying every inverse by forward iteration. Two adjacent lifts share precisely the powers of two dividing both affine coefficients. The full coefficient identities prove universality. The replays check implementation.

For discovery we used breadth-first search on normalized pairs, starting with modulus 216. Classes still uncovered were split by factors $2,3,2,3,3,2,3$ in succession. The admissible moves and the 87 words suffice to check the result independently of that search. We do not claim that 203 is optimal.

## 3. Scope and precedents

The certificate works with any binary label invariant under $T$, defining a witness by label 1 at $u$ and 0 at $3u$. It preserves the single class $5\bmod6$. It need not preserve the smaller periodic set of Note 060 or the filter of [Note 061](061-sieve.md).

[Weaver, paper 232 §7](https://rstation.ai/problems/collatz/papers/232) gives a closely related finite replacement of each unit tripling arrow using larger unit arguments, allowing both odd classes prime to three. That construction gives a tighter upper bound with this extra freedom. [Paper 227](https://rstation.ai/problems/collatz/papers/227) studies sparse sufficient tripling sets. [Plasma L16010](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_index.md) gives witnesses with other restrictions starting from a least failure. The feature here is a finite, same-class bound from **any given** directed witness. No analytic estimate on invariant sets is needed.

This proves a consequence of a hypothetical counterexample. A growing sequence of witnesses is compatible with the bound. The unresolved question is how to exclude such a sequence.
