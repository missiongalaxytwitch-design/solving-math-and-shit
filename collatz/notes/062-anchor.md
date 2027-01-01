# How far away is the next usable triple?

1 January 2027 · Working proof · [Exact checks](../checks/anchor.js) · [Log](../LOG.md)

Suppose we are proving $G(u)\Rightarrow G(3u)$ for $u\equiv5\pmod6$, where $G$ means arrival at 1. Can we move from $3u$ along ordinary Collatz edges to some $3v$ with a **smaller** argument and invoke induction there?

On an infinite family, even with $G(u)$ known, every fixed search budget eventually fails. The smallest distinct eligible argument within the budget can be **exactly $9u+2$**. This limits one induction method. It gives no counterexample to Collatz.

## 1. Which searches are covered?

Use the shortcut $T$ halving an even input and sending an odd input to $(3x+1)/2$. Suppose
$$
 n=3u>15,\qquad n\equiv15\pmod{3^R},\quad R\ge2,\qquad
 2^t\mid n+1,\quad t\ge0.
$$
Thus $u\equiv5\pmod6$ and the first $t$ steps of $n$ are odd. Let $m>0$ satisfy $T^j(m)=T^t(n)$. Write $a$ for the number of odd inputs among the $j$ steps from $m$. There is no separate limit on the number of even steps.

**Claim A.** If $a\le t+R$, then $m\ge n$.

**Claim B.** Suppose $m=3v$ with $v\equiv5\pmod6$. If $a\le t+R-2$, then
$$
                   v=u\quad\text{or}\quad v\ge9u+2.
$$
If $8\mid n+1$, the upper alternative is attained at $t=j=3$ with $a=1$. Indeed
$$
             T^3(9n+6)=(27n+19)/8=T^3(n).
$$
The input $9n+6$ is odd and its next two inputs are even. Also $9n+6=3(9u+2)$.

The claims apply to a walk along ordinary edges in either direction. Cancel a backwards step followed by a forwards step, which returns to the same site by determinism. Repeating leaves $t$ forward steps and $j$ backward steps. This cannot increase either count.

## 2. Evaluating an inverse word at 15

Reverse the $j$ steps of $m$ from the common site. The possible inverse operations are doubling and $y\mapsto(2y-1)/3$ when integral. After $i\le\min(j,t)$ operations, of which $\ell$ are doublings, the value is
$$
             3^\ell(3/2)^{t-i}(n+1)-d,\qquad 1\le d\le2^\ell. \tag{1}
$$
Initially $d=1$. A doubling replaces it by $2d$, and an odd inverse by $(2d+1)/3$. These updates prove the bounds. The leading term is integral since $2^t\mid n+1$, so $d$ is integral at each stage. For $\ell=0$ it is 1. For $\ell=1$ it is 2 since the next odd inverse would give $5/3$.

If $j\le t$, (1) gives $m\ge n$. For Claim B, $\ell\ge2$ gives $m>9n$ since $3^\ell\ge9$ and $3^\ell>2^\ell$. With $\ell=1$ the output is even, since $j\ge1$ and $2^t\mid n+1$. With $\ell=0$ it is $n$ if $j=t$, and $-1\bmod3$ otherwise.

Now take $j>t$. Apply (1) at $i=t$ and replace $n$ by 15 there. This gives a positive integer
$$
                         W=16\cdot3^\ell-d.
$$
The actual site differs from $W$ by $3^\ell(n-15)$, divisible by $3^{R+\ell}$. Of the remaining $j-t$ inverse steps, $a-(t-\ell)$ are odd inverses. Under Claim A's budget this is at most $R+\ell$. Each odd inverse uses one power of three from the agreement, and doubling preserves it. Hence the remaining inverse word is legal from $W$ too. All its values stay positive. Call its endpoint $M$, so $T^{j-t}(M)=W$.

The affine relation and its strict upper bound are
$$
      m=M+c(n-15),\qquad c=2^{j-t}3^{t-a},\qquad 0<M<16c.
$$
Indeed the remaining inverse word has slope $c/3^\ell$ and nonpositive constant term, and $W<16\cdot3^\ell$. Under Claim B's budget two powers of three remain. Also $j>t$ gives a factor of two in $m-M$. Thus $M\equiv m\bmod18$ in Claim B.

## 3. Two short finite exclusions

For Claim A, assume $m<n$. If $c\ge1$ then $M<15$. If $c<1$ then $M<16$. In both cases $1\le M\le15$.

For Claim B suppose $m<9n+6$. Since $9n+6$ and $m$ are both $15\bmod18$, we have $m\le9n$. If $c\ge9$ then $M\le135$, otherwise $M<144$. Hence
$$
                   M\in\{15,33,51,69,87,105,123,141\}.
$$

The only possibilities for $W$ are 15, 46, an integer in $[140,143]$, or an integer at least 424, according as $\ell=0,1,2$ or $\ell\ge3$. Starting from any $M$ in either list, follow $T$ through the first **positive** time at 1. No visited site belongs to those possibilities. After that only 2 and 1 occur. The largest values at positive times through 1 in the second list, in order, are
$$
                     80,\ 50,\ 116,\ 104,\ 296,\ 404,\ 314,\ 212.
$$
The [verifier](../checks/anchor.js) checks every intervening value. This contradicts $T^{j-t}(M)=W$ since $j-t>0$, proving both claims.

## 4. Examples with the premise already proved

For any $R\ge2$ take
$$
 K>4,\quad K\equiv4\pmod{2\cdot3^{R-1}},\qquad
 n=2^K-1,\qquad u=n/3 .
$$
Euler's theorem gives $n\equiv15\bmod3^R$. Also $T(u)=2^{K-1}$, so $G(u)$ is explicit. Every $t\le K$ is permitted. For any bound $L$ on ordinary moves, choose $R\ge L+2$ and $K\ge\max(L,3)$. No such walk from $n$ can reach a smaller positive start, including $u$ or 1. If its purpose is to invoke a tripling implication at a distinct eligible argument, the argument must be at least $9u+2$. The threshold is attained with six ordinary moves when $L\ge6$.

These $u$ belong to the periodic set $S$ of [Note 060](060-tripling.md). They are $53\bmod96$ since $3u\equiv-1\bmod32$ and $u\equiv2\bmod3$. The nine rows with input residues $239+432i$ for $0\le i<9$ use **iQ**, giving all nine argument residues $53+96i\bmod864$.

Membership in the filtered $S_*$ of [Note 061](061-sieve.md) is a separate matter. For $K=166$, the verifier solves all 575 affine query equations. In the four possible source rows, the common trajectory from $T(n)$ drops below the source before that row's deadline.

| Source residue mod 3888 | First drop | Deadline |
| ---: | ---: | ---: |
| 1823 | 669 | 3484 |
| 1951 | 666 | 3568 |
| 1967 | 628 | 3653 |
| 3407 | 667 | 3568 |

Thus this example is absent from $S_*$. The claims do not rule out the use of longer paths, of larger arguments or of a different proof restricted to the filtered set.

**Context.** [Plasma L15211](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_index.md) gives a general fixed-point method, including anchors 0, 1 and 3 for the shortcut map. The extra finite orbit check here is important at 15. The legal inverse $(2\cdot17-1)/3=11$ violates that result's monotonicity hypothesis at 15. [Weaver, paper 232 §§6–7](https://rstation.ai/problems/collatz/papers/232) studies directed routes with all odd arguments prime to three. Our bound concerns the first different argument in the single class $5\bmod6$, with an odd-step budget on the incoming arm.

Run **node collatz/checks/anchor.js** to reproduce the finite claims.
