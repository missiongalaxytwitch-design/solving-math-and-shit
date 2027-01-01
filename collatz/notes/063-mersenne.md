# Delayed meetings for more than 99% of a family of exponents

1 January 2027 · Quantitative working proof · [Exact bound](../checks/mersenne.js) · [Log](../LOG.md)

[Note 062](062-anchor.md) used a single residue class of exponents for each budget. We now allow a much larger set of exponents for the **no smaller visitor** part. The sharper $9u+2$ threshold of that note is a different conclusion.

## 1. A finite-period statement

Use the shortcut map $T$ with odd step $(3x+1)/2$ and even step $x/2$. Fix $R\ge2$. Among the $3^{R-2}$ classes
$$
                 \{ K\bmod (2\cdot3^{R-1}): K\equiv4\pmod6\},
$$
**more than 99.07%** have the following property for **every** representative $K\ge3R+1$. Set $n=2^K-1$. For all $0\le t\le K$, if $m$ is a positive integer smaller than $n$ and
$$
                            T^j(m)=T^t(n),
$$
then the first $j$ steps from $m$ contain **more than $t+R$ odd inputs**. The number of even inputs is unrestricted.

Thus, for example, in any complete such period taken above the cutoff, this proportion of exponents forces more than $K+R$ odd inputs for a smaller visitor to $3^K-1$. The same classes work for every earlier site. A visitor may still arrive later. This is a statement about exponents, with no density conclusion about all starting integers.

The corresponding $u=n/3$ are $5\bmod6$ and reach $2^{K-1}$ in one step. The delay concerns their triples. The elementary order formula for two in [Note 060 §5](060-tripling.md) shows that $n$ ranges bijectively over the residues $6\bmod9$ modulo $3^R$ as these exponent classes vary. Indeed $2^K$ runs over exactly the units equal to 7 modulo 9.

## 2. Cutting a visit at the last $t$ odd steps

Use the signed comparison of [Note 005 §4](005-patterns.md). Write $a$ for the visitor's odd count. A shortcut multiplies the shifted value $x+1$ by exactly $3/2$ at an odd input and by at most 1 otherwise. Since $m<n$, we need $a>t$. Assume $a\le t+R$.

Reverse from $(3/2)^t(n+1)-1$ until exactly $t$ odd inverses have been used, stopping immediately at the last such inverse. For $t=0$ take the empty word. The same reverse operations are legal starting at $-1$ because the initial difference is a multiple of $3^t$, and each odd inverse spends one factor of three. Write the signed result as $-s$ and the number of doublings as $\ell$. The positive cut site equals
$$
                   Z=A(n+1)-s,\qquad A=2^\ell .
$$
In fact the difference is multiplied by $2^{t+\ell}/3^t$.

The integer $s$ is positive and odd. Under the map $f$ halving evens and sending odd $x$ to $(3x-1)/2$, it reaches 1. Since 1 is fixed under $f$, the number of even steps before the first hit is exactly $\ell$. It depends only on $s$. For $s=1$ the cut is $n$, divisible by three, so only doublings are possible in reverse. These cannot give a smaller start. Otherwise the first odd step grows $s$ by a factor at least $4/3$, and later odd steps up to the first hit cannot decrease the value. Hence
$$
                  A\ge4s/3,\qquad Z\ge An.
$$

There remain $b$ reverse steps with $r=a-t\le R$ odd inverses. Define their gain $g=3^r/2^b$. We claim $g>A$. Indeed
$$
                  An\le Z=T^b(m)\le g m+(3/2)^r-1.
$$
The additive contribution is largest when the $r$ odd operations are last, by swapping any odd operation followed by a halving in the affine expression. If $g\le A$, equality is impossible because $r>0$. Hence
$$
          g/A\le3^r/(3^r+1),\qquad An-gn\ge n/(3^R+1)>(3/2)^R .
$$
The final inequality follows from $n\ge2^{3R+1}-1$ and $R\ge2$. This contradicts the upper bound on $Z$. This finite-size step is needed because the arithmetic input and the permitted visit lengths vary together.

It therefore suffices to discard the ternary residues for which **some** such $s$ permits a reverse prefix with gain strictly above $A$ using at most $R$ odd inverses. This event is defined modulo $3^R$. It has no $t$ parameter, so the count covers all $t$ at once.

## 3. Charging a reverse word

The two letters are $D(y)=2y$ and $I(y)=(2y-1)/3$ when integral. For a uniform ternary residue, a fixed word of length $b$ with $r$ occurrences of $I$ is legal on a fraction $3^{-r}$, since doubling is invertible modulo powers of three and each $I$ fixes one digit. More uniform digits may be appended to bound a larger event, including when $R$ is smaller than the computational cutoff below.

For gain $g=3^r/2^b$, the weight $3^{-r}g^2$ is the product weight giving $I$ probability $3/4$ and $D$ probability $1/4$. The words first exceeding gain $A$ are prefix-free. Thus their total legality probability, counted with overlaps, is at most $1/A^2$. The same argument after a prefix of gain $g\le A$ bounds the remaining crossing probability by $(g/A)^2$ when the current residue is uniform.

For each $s$, $Z$ is uniform subject to $Z\equiv7A-s\bmod9$. Conditioning on two ternary digits loses at most a factor of nine. All odd $s>2048$ together cost at most
$$
       \frac{81}{16}\sum_{\substack{s>2048\\s\text{ odd}}}\frac1{s^2-1}
       =\frac{81}{32\cdot2048}.
$$
Here the denominator change increases the bound, and the sum telescopes. No independence between different $s$ is used.

## 4. Finite bound for the remaining terms

The [script](../checks/mersenne.js) follows $f$ for each odd $3\le s\le2048$. If the current value is $x$ after $e$ even steps, $2^e x$ can only increase or stay fixed. The script stops in one of three cases.

* A value repeats before hitting 1. The term is zero (448 cases).
* The product reaches at least $2^{20}$. If there is a first hit at all, $A\ge2^{20}$. Charge $9/4^{20}$ (320 cases).
* The value reaches 1 below the cutoff. This determines $\ell=e$ (255 cases).

For the final group start with $7A-s\bmod9$. Count reverse prefixes to depth 36, stopping a branch at any strict crossing. A compatible prefix with $r$ odd inverses has conditional probability $p=3^{-\max(r-2,0)}$. Its current value has $d=\max(2-r,0)$ fixed digits and is otherwise uniform. The script tracks the residue modulo $3^d$, the odd count and the number of words in each state. Doubling updates the residue. An odd inverse checks the low digit when available, then consumes it.

Charge $p$ for a crossing and $p\cdot3^d(g/A)^2$ for a surviving prefix at depth 36, by §3. This last factor of $3^d$ pays for any remaining conditioning. All comparisons use integer numerators over a common denominator. The total before the tail is below $0.008$. Adding the tail leaves the bound below $0.0093$, which proves §1. Run **node collatz/checks/mersenne.js** to verify it.

**Limitation.** A fixed exponent has only a finite delay guaranteed by this argument. Taking $R$ to infinity changes which exponents the estimate covers. Nothing here excludes a later meeting, proves convergence for all Mersenne numbers or shows that any particular orbit diverges.
