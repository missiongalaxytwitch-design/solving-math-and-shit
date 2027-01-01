# The nearest clock to a multiple of a power of two

1 January 2027 · Finite proof · [Exact checks](../checks/crossings.js) · [Log](../LOG.md)

Suppose the center of a window is divisible by $2^m$. Its first $m$ steps are all halvings. How much of that head start can **any other** integer in the window erase? Looking at each neighbor separately wastes a factor as large as the window itself. Here the number of distinct paths that first catch up to a particular threshold at any given step is at most **two**, independent of the radius.

This estimate for odd-step counts makes no assumption about convergence to 1. Its application to the actual eventual outcomes needs extra input.

## 1. A finite bound

Use the shortcut $T(n)=n/2$ for even inputs and $(3n+1)/2$ for odd inputs. Write $P_s(n)$ for the number of odd inputs among the first $s$ steps. Let
$$
1\le R<2^m,\qquad k=\lfloor\log_2 R\rfloor,\qquad a=m-k,\qquad b=a/2.
$$
Take the center $n=2^m u$. For a fixed integer horizon $v\ge1$, let $u$ be uniform over any complete residue system modulo $2^v$, using positive representatives. This is the only randomness in the proof.

For $0\le t\le v$ put
$$
Z_j(t)=P_{m+t}(n+j)-t/2,\qquad M_t=\min_{1\le |j|\le R} Z_j(t).
$$
We subtract the expected number of odd steps over the last $t$ bits. Exclude the center from the minimum. For every $w>0$,
$$
\begin{aligned}
\Pr\{\min_{0\le t\le v}M_t\le b-w\}
  &\le 2(v+1)e^{-2w^2/v},\\
\Pr\{\max_{0\le t\le v}M_t\ge\lceil b\rceil+w\}
  &\le e^{-2w^2/v}.
\end{aligned} \tag{1}
$$
In particular
$$
 \mathbb E\max_{t\le v}|M_t-b|=O(\sqrt{v\log(2v)}).
$$
The constants are independent of $m$ and $R$. The center has $Z_0(0)=0$ and $\mathbb E\max_{t\le v}|Z_0(t)|=O(\sqrt v)$. Thus if $v$ is a fixed multiple of $m$ and $R$ has size $2^{\delta m+o(m)}$ for fixed $0\le\delta<1$, the smallest neighbor count exceeds the center count by $((1-\delta)/2+o(1))m$ throughout this observation period, with probability tending to one.

## 2. Before revealing any bits of the quotient

For calculations with the offset alone, extend the shortcut to signed integers. A nonzero integer never becomes zero. On odd steps its magnitude grows by a factor of at most two and on even steps it halves. Hence for $0<|j|\le R$,
$$
1\le |T^i(j)|\le 2^{2P_i(j)-i}|j|,
\qquad 2P_i(j)-i\ge-k.
$$
The last inequality uses integrality. The inputs $n+j$ and $j$ have the same first $m$ parities. Thus $Z_j(0)\ge b$. The offset $j=2^k$ halves to 1 in $k$ steps and then alternates between 1 and 2 in the signed calculation, so $Z_{2^k}(0)=\lceil b\rceil$.

After $t$ further bits of $u$ have been revealed from the low end, each state has the form
$$
 T^{m+t}(2^m u+j)=3^z u/2^t+V,\qquad z=P_{m+t}(n+j).
$$
Here $V$ and $z$ are determined by the prefix. Writing $u=r+2^t U$ with $0\le r<2^t$, the coefficient of $U$ is odd. Consequently the next bit makes each arm's next parity fair, even conditionally on the entire prefix. No independence between arms is asserted.

## 3. At most two states at first contact

For each neighbor take its first $t\ge0$ with $Z_j(t)\le b$, if any. Include equality at time zero. The steps have size $1/2$ and all values lie on the half-integer grid, so at contact
$$
 Z_j(t)=b,\qquad z=(a+t)/2\ge1.
$$
Set $s=m+t$. The centered count $P_i(n+j)-i/2$ over **all** $0\le i\le s$ has a minimum at $s$, equal to $-k/2$. For $i\le m$ this is the signed bound, and after that it follows from first contact.

Every terminal segment of $l$ steps therefore contains at most $l/2$ odd steps. Number the odd steps from the end. The segment starting at odd step number $q$ from the end has length $l_q\ge2q$. Expanding the affine formula gives
$$
 V=\frac{3^z j}{2^s}+\sum_{q=1}^{z}\frac{3^{q-1}}{2^{l_q}}.
$$
The sum is at most $1-(3/4)^z$. The magnitude of the first term is strictly less than $2(3/4)^z$, since $s=k+2z$ and $R<2^{k+1}$. With $p=(3/4)^z$ this gives
$$
                  -2p<V<1+p. \tag{2}
$$

Fix the prefix and time. Every contact has the same $z$, so the intercepts differ by integers. For $z\ge2$ the interval in (2) has length $1+3p<3$. For $z=1$ we have $t\le1$ since $a\ge1$. Then $V$ is a multiple of $1/2$ lying strictly between $-1.5$ and $1.75$, so two such values still differ by less than three.

Consequently three distinct states at this time would have to be consecutive integers. Each path has already taken an odd step. From that odd step on it is coprime to three, since the odd branch produces a unit and halving preserves units. Three consecutive integers cannot all be units. This leaves at most **two** states. With equal intercept and count they remain identical for every continuation of the prefix.

Two really can occur. At $m=2$, $R=3$, $u=1$ we have $b=1/2$. The neighbors 2 and 5 each have one odd step after two steps and also after three steps. Their first contacts are both at $t=1$, with states 1 and 2.

## 4. From contacts to the probability bound

For a single arm, on any fixed prefix, the future centered count is a walk with increments $\pm1/2$ of equal conditional probability. The chance of moving down by at least $w$ at some point in the next at most $v$ steps is at most $\exp(-2w^2/v)$. Indeed if $S_i$ is the sum of the centered increments, the exponential
$$
\exp(-\lambda S_i-i\lambda^2/8)
$$
is a nonnegative supermartingale by $\cosh(\lambda/2)\le\exp(\lambda^2/8)$. Stop on first reaching $-w$ or below, or at the deadline, and choose $\lambda=4w/v$. The same bound holds for moving up.

A drop below the threshold by $w$ must pass through a first contact. At a given date, condition on the revealed bits and choose one arm per contact state. The choice uses only those bits. There are at most two such arms, irrespective of how many neighbors were initially present. Apply the preceding walk bound, average over the prefix and sum over dates. The upper tail follows just from the arm at $2^k$. This proves (1). Integrating the tails, truncated at probability one, gives the expectation estimates.

## 5. Context and checks

[Plasma's singleton-column argument, §§1–2](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof.md) uses the signed bound and a union bound over the original rows, with a sufficiently long initial string of halvings compared with the logarithm of the number of rows. [Skryl's critical-set argument, §4](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCriticalSets.md) groups states at a stopping time based on the slope. Here we stop on a minimum of the centered odd count. The suffix constraint at that minimum gives a constant bound on the number of states per date, even when the window is nearly as wide as the spacing of the centers.

The [script](../checks/crossings.js) uses $1\le m\le9$, all $0\le k<m$, the maximal radius $2^{k+1}-1$ in each group, and all 256 quotient residues through eight more steps. It checks the signed bound, the affine expansion, (2), the cardinality bound and finite tail inequalities. Smaller radii with the same $k$ only remove contacts and still contain the upper witness.

Of 1,014,272 offset histories, 135,711 have a contact. Grouping by $(m,k,t,u\bmod 2^t)$ gives 4,221 nonempty groups. Exactly 319 contain two states. Integer comparisons are exact in this range. The separate tail checks use floating-point exponentials. These tests exercise the finite formulas and make no claims about an infinite orbit.
