# A finite descent certificate for a one-way tripling test

1 January 2027 · Elementary reduction · [Exact verifier](../checks/tripling.js) · [Log](../LOG.md)

Write $G(x)$ for “the positive integer $x$ eventually reaches 1.” A single implication on a restricted set would settle the conjecture.

**Theorem.** The following statements are equivalent.

1. Every positive integer reaches 1.
2. For every positive $u\equiv5\pmod6$, if $G(u)$ then $G(3u)$.
3. The same implication holds on the explicit periodic set $S$ defined in §3, contained in that residue class and having natural density $2397180/35831808=0.0669008943\ldots$.

The proof uses a finite residue cover. It does **not** use natural density of the basin, a model of random paths, a pair law or a comparison theorem. The open part is proving the implication, including at arbitrarily large arguments. The size of $S$ is a way to describe the test. It gives no estimate of how close we are to solving it.

For a formulation using two linear expressions, put $u=6k+5$. In the shortcut map $T$, which halves an even input and sends an odd input to $(3x+1)/2$, we have
$$
 T(4k+3)=6k+5,\qquad T(18k+15)=27k+23.
$$
Thus condition 2 is equivalent to $G(4k+3)\Rightarrow G(27k+23)$ for all $k\ge0$. Here the **output** $27k+23$ is prime to three. The input $4k+3$ need not be. Equivalently use $G(6k+5)\Rightarrow G(27k+23)$ if both arguments must be units.

## 1. Allowed operations

Call a number a unit when it is prime to three. The first four operations preserve $G$ in both directions by a single shortcut step, possibly read backwards. The last operation is a test and only needs to transfer success **backwards** along the displayed operation.

| Code | Required input $x$ | Output $y$ | Why $G(y)$ implies $G(x)$ |
| --- | --- | --- | --- |
| e | even | $x/2$ | $T(x)=y$ |
| o | odd | $(3x+1)/2$ | $T(x)=y$ |
| d | any | $2x$ | $T(y)=x$ |
| i | $x\equiv2\bmod3$ | $(2x-1)/3$ | $y$ odd and $T(y)=x$ |
| Q | $x\equiv15\bmod18$ | $u=x/3$ | exactly the proposed implication at $u$ |

For example the word **oooddiQiQ**, read left to right, takes 7 through the list
$$
 7,\ 11,\ 17,\ 26,\ 52,\ 104,\ 69,\ 23,\ 15,\ 5.
$$
The two tests ask for success to transfer from 23 to 69 and from 5 to 15. Starting at $3888k+7$ gives the same word with arguments $11664k+23$ and $2592k+5$ for the two tests. The endpoint is $2592k+5$, strictly smaller than the start.

These lists are certificates of implications. They need not be forward orbits.

## 2. The finite certificate

Take $M=3888=16\cdot243$. For each odd residue $1\le r<M$ prime to three, write $n=Mk+r$. Start with $k\ge0$, except that for $r=1$ the case $k=0$ is the base case and is omitted.

Try these words in order. The right column counts the classes for which this is the **first** passing word under the checks below.

| Word | Classes |
| --- | ---: |
| oe | 648 |
| i | 216 |
| ooee | 108 |
| dii | 54 |
| oooddiQiQ | 54 |
| iQ | 27 |
| oddiiQ | 27 |
| ooeoddiiiQ | 27 |
| oooddiQoddiQiQ | 18 |
| dddddiQoooeoeeeei | 18 |
| ooeoddddiQooddiQiQoeee | 18 |
| oooddiQooddiQddiiQoeoeee | 18 |
| oooddiQoooddiQoddiQoddiQiQoeee | 18 |
| ooeoddiddiQiQ | 9 |
| ooeoddddiQddiiQoeoeee | 9 |
| ooeoddddiQooddiQoddiQiQoeee | 9 |
| dddiiQoe | 6 |
| oooddiQoooddiQoddiQiQiQ | 6 |
| didddiiQoeoe | 2 |
| oooddiQddddiiiiQoeee | 2 |
| dididddddiQoooeoeeoeeee | 2 |

Each test is on coefficients, covering the entire infinite progression at once. Keep the current expression $Ak+b$, initialized to $Mk+r$. For an operation $(a x+c)/d$, update the pair to $(aA/d,(ab+c)/d)$. For each required congruence $x\equiv s\bmod m$, first check $m\mid A$ and $b\equiv s\bmod m$. All outputs must have positive integer coefficients and constant terms.

A word passes if it is legal throughout and satisfies the following checks.

* It uses at most 30 operations, with at most five Q operations. Each Q output $Ck+D$ has $6\mid C$, $D\equiv5\bmod 6$, $M\le 5C$, $r\le 5D$, $C\le17M$ and $D\le17r$. Thus every tested argument lies in $[n/5,17n]$.
* The final pair $(A,b)$ has $3\mid A$, $3\nmid b$ and $10A\le9M$. For $r>1$ require $10b\le9r$. For $r=1$ require $b=1$ and $10(A+b)\le9(M+1)$, since $k$ starts at one.

All 1,296 classes pass. In particular the endpoint is always a positive unit at most $9n/10$. The first four words require no Q at all and cover 1,026 classes.

The [verifier](../checks/tripling.js) implements these checks using exact integers in the safe range. The words were found by a bounded search over operations on the coefficient pairs and selection of words covering many still-uncovered classes. The verifier needs only the words. It also replays the selected word on three explicit integers per class, including a large lift, using a separate arbitrary-precision calculation. These 3,888 replays are a check on the implementation. The coefficient tests prove the cover.

## 3. The periodic set

For every one of the 575 Q outputs $Ck+D$ in the selected words over the 1,296 classes, include **all** positive $u\equiv D\bmod C$. Define $S$ to be the union. This may include some smaller arguments never actually queried. It is a subset of $5\bmod6$.

A common period is $35{,}831{,}808$, the least common multiple of the $C$ values. The verifier marks these residue classes in one period and counts the union, keeping overlaps only once. It finds $2{,}397{,}180$ marked residues. Run **node collatz/checks/tripling.js** to reproduce the cover and count.

## 4. Descent and an explicit necessary witness

Clearly 1 implies 2 and 2 implies 3. Assume 3. Prove $G(n)$ for all positive units by strong induction among units. The base case is 1. An even unit reduces to half itself, still a unit. For an odd unit $n>1$ take the selected word. Its last entry is a smaller unit and hence succeeds. Read the word backwards using the table in §1 and condition 3. This proves $G(n)$. Finally, from any positive integer, remove all factors of two and take an odd shortcut. The resulting value is a unit, so the original integer succeeds too.

There is a useful contrapositive. Suppose Collatz fails and let $N$ be the least positive **unit** that fails. It exists by the last observation and must be odd. Its certificate starts at failure and ends at success. Along this list the first change from failure to success must be a Q operation. Consequently
$$
 \exists\,u\in S,\qquad N/5\le u\le17N,\qquad
 G(u),\qquad \neg G(3u). \tag{1}
$$
Since $u$ is odd, $T(3u)=(9u+1)/2$ is a failing unit and therefore at least $N$. In particular $u\ge(2N-1)/9$. This locates a necessary failure of the implication among a list of at most five explicitly computed arguments, **if** the unknown $N$ is supplied.

## 5. A single ternary class and an eventual condition

For any fixed $m\ge1$ and any unit class $a\bmod 3^m$, it would also suffice to prove $G(v)\Rightarrow G(3v)$ for every sufficiently large $v$ in that class, allowing both parities. Indeed for each unit $u$ some arbitrarily large powers $2^j u$ belong to the class. The order of two modulo $3^m$ is $2\cdot3^{m-1}$, since $4-1$ is exactly divisible by three once and cubing successively increases this valuation by one. Doubling changes neither of the two labels. This transports the eventual implication to every unit, and §4 applies. This argument does not transport an extra oddness requirement on $v$.

More generally, the descent argument works for any binary invariant label with value one at 1. For labels with values in an arbitrary set, exact agreement on these tripling pairs forces constancy by applying it to the indicator of agreement with the label of 1.

**Relation to other results.** [Plasma L14559](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index.md) studies the frequency of disagreements for affine inputs using analytic results. [L5050](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/L5050_eventual_unit_section_rigidity/_index.md) gives a direct rigidity proof for a different equality between the two unit sections. [Note 058](058-triangular.md) treats simultaneous linear independence under a critical comparison. The one-way reduction here uses only the finite certificate, and does not prove its Q implication. In particular a Q division is not a permitted extra step in an ordinary Collatz orbit.


**Further comparison, 1 January 2027.** [Plasma L16010](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_index.md) obtains two distinct successful odd arguments with failing triples from a hypothetical least failure among **all** positives. [Weaver, paper 232 §§6–7](https://rstation.ai/problems/collatz/papers/232) gives finite directed routes using odd arguments prime to three and derives witnesses in both orientations. The extra restriction here is the single odd class $5\bmod6$ and the specific periodic subset in §3. The reduction to tripling itself has precedents. [Note 062](062-anchor.md) tests induction on these arguments.
