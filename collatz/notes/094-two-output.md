# How small a change can manufacture a cycle?

1 January 2027 · Obstruction to local tests · [Exact examples](../checks/two-output.js) · [Log](../LOG.md)

**All the new cycles below are for altered maps.** Every site used in the construction reaches 1 under the original rule. This is a test of proposed proofs of [Note 093's run inequality](093-run-profile.md), including arguments using the exact cycle $1,2$ as a boundary condition.

Write $T(2x)=x$, $T(2x+1)=3x+2$. Swap the outputs at just two large odd inputs. How little can we change the outputs while introducing a cycle of limited length? The sharp leading cost is the distance between two powers, measured on a logarithmic scale. One can attain this cost while retaining long forward parity words and long inverse tests at **every** integer.

For example take
$$
 b=353422856911673,\qquad a=358244698524473 .
$$
Under $T$, $b$ reaches $a$ after 19 shortcuts and reaches 1 via 5 after 310. Under the swap, $a$ lies on a cycle of length 19. The start $b$ still reaches 1, now in 291 steps. Every starting number retains its first 12 departure parities. Every target admits the same inverse parity words through length 8. The script checks this example and produces larger ones.

## 1. Cost and precision

Use integral $m\to\infty$, $X=2^m$, $\theta=\log_2 3$, and constants
$$
 \alpha,\beta,\kappa>0,\qquad \alpha+\beta+\kappa<1,\qquad
 u=\lfloor\alpha m\rfloor,\quad v=\lfloor\beta m/\theta\rfloor,
 \quad h=\lfloor\kappa m\rfloor .
$$
The ternary digit budget $v$ costs about $\beta m$ **binary** digits. Put
$$
            \Delta_h=\min_{1\le k\le h,\ 0\le j\le k}
                                  |k\ln 2-j\ln3|.
$$
Measure a swap $S$ by $\rho(S)=\max_n|\ln(S(n)/T(n))|$. We require both odd inputs in $[X,2X)$ to reach 1 under $T$ and require $S$ to produce a new cycle of least period at most $h$.

**Claim, conditional for existence at each scale.** Every such swap satisfies
$$
                         \rho(S)\ge \Delta_h-O(2^{h-m}).
$$
For each sufficiently large $m$ and either choice $y=5,16$, there are swaps satisfying
$$
                 |\rho(S)-\Delta_h|=O(m/X),                             \tag{1}
$$
with both inputs reaching 1 through $y$ under $T$. For a minimizing pair $k,j$ they have least new period $k$ and there are at least a constant times
$$
                    X/(2^{k+u}3^v)                                      \tag{2}
$$
different choices. Each swap has these properties.

* All even steps, all incoming edge counts by parity, and the waiting time from each odd site to its next odd site are unchanged. Every odd step still increases the input.
* Starting at **any** positive integer, the first $u$ departure parities agree with those under $T$.
* At **any** positive target, the admissible strings of inverse even and odd steps through length $v+1$ are identical. The actual integers on those paths can change.
* The original cycle and any prescribed finite neighborhood of it are untouched for large $m$. Under the stated density inputs, the swap removes a set of natural density at least $c k/X$ from the basin of 1. The other branch through 8 remains successful.

The lower bound on cost is elementary. For (1)–(2) at every scale we use the full growing-modulus version of [Plasma's T4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L71-L100). Its general threshold is ineffective. Section 6 gives a separate elementary construction without a prescribed octave. The density and run assertions use the cited inputs separately. We have not checked every dependency of those manuscripts.

**Prior work.** [L14415](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_index.md) uses swaps at every odd lift of selected pairs, preserving forward and inverse words. [L16043](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/_index.md) uses many bounded swaps to study escape and convergence of truncated modifications. Our question is the minimum size of a **single transposition** creating a bounded-period cycle between previously successful sites. We make no priority claim.

## 2. Lower bound for any successful pair

A new cycle must use a changed edge. It cannot contain both changed sites. In that case undoing the swap on the cycle would close two separate native cycles, one through each large successful site. Thus exactly one edge of the new cycle is changed.

Let the period be $q\le h$ with $l$ odd departures. Rotate to begin at the changed site. Its new successor is the original image of another odd site at least $X$, hence exceeds $X$. Every later step at worst halves. If $z_i$ are the cycle sites, then $\sum_i1/z_i=O(2^h/X)$. Multiplying the ratios of successive sites around the cycle gives, with $z_0$ the changed site,
$$
  \ln\frac{S(z_0)}{T(z_0)}
       =q\ln2-l\ln3-\sum_{i:\ z_i\ {\rm odd}}\ln(1+1/(3z_i)).
$$
The absolute value of the left side is $\rho(S)$ because the two relative changes are reciprocal. This proves the lower bound.

Dirichlet approximation of $1/\theta$ gives $\Delta_h=O(1/h)$ by considering $h+1$ fractional parts. Also $\Delta_h\gg h^{-4.117}$ by [Fan, Queffélec and Queffélec, Theorem 2.1](https://ems.press/content/serial-article-files/47663?nt=1#page=11), since $\Delta_h=(\ln3)\min_{1\le k\le h}\|k/\theta\|$. Thus both error terms in §1 are $o(\Delta_h)$ and the minimum cost is asymptotic to $\Delta_h$. For $\kappa<1/2$ the elementary bound $\Delta_h\gg 2^{-h}$ from distinct integer powers already suffices. The arithmetic estimate is used only to compare errors with the leading term.

## 3. Force a long return with two congruences

Choose a minimizing $k,j$. Then $k\to\infty$ by irrationality, $j/k\to1/\theta$, and $|k-\theta j|=O(1/m)$. Take the periodic binary word
$$
           w_i=\lfloor(i+1)j/k\rfloor-\lfloor ij/k\rfloor .
$$
Rotate so it ends and begins with 1, possible since $j>k/2$. Any consecutive $l$ letters have sum within one of $lj/k$, by telescoping even across the seam. There are no consecutive zeros. In particular any segment of length $l\le k+u$ and sum $q$ satisfies
$$
                  |\theta q-l|\le\theta+O(l/(km))=O(1).
$$
All products of the corresponding step slopes along these segments are bounded above and below by positive constants.

For one period write the affine formula
$$
              T^k b=(3^j b+C)/2^k
$$
on its parity class. The integer $C$ starts at zero and at letter $i$ is replaced by $3^{w_i}C+w_i2^i$ for $0\le i<k$. The formal fixed point is
$$
                    r=\frac{C}{2^k-3^j}.
$$
Its denominator is a unit modulo 2 and 3. The final letter gives $C\equiv2^{k-1}\pmod3$, so $r\equiv2\bmod3$. The fixed point may be negative or nonintegral. It is used only to specify a class.

Set $K=k+u$. Choose $b$ in the single class
$$
                        b\equiv r\pmod{2^K3^v}.                         \tag{3}
$$
The first $K$ parities are the corresponding letters of the periodic word. Indeed the formal branch composition for repeated whole periods returns $r$ to itself. For any prescribed length $d$, the branch numerator is $3^c b+C_d$ with $c$ ones, and divisibility by $2^d$ determines one residue. Reading the numerator one step at a time, the parity of the first step is forced modulo two, after which dividing by two gives the same test on the remaining letters. This applies to rationals of odd denominator too. Repeat enough periods and truncate to $K$ letters.

Write $x_i=T^i b$ and $a=x_k$. Then
$$
               a-r=3^j 2^{-k}(b-r),\qquad
               a\equiv b\pmod{2^u3^v}.
$$
Both sites are odd and prime to three. Each $x_i$, $0\le i\le K$, equals its linear part plus $O(K)$, since each additive half is multiplied by a bounded remaining slope. For $5X/4<b<7X/4$ all these sites have size comparable to $X$. In particular
$$
       a=(3^j/2^k)b+O(k),\qquad a/b=1+O(1/m).
$$
So $a$ too belongs to $[X,2X)$ eventually.

## 4. Populate the class and swap the outputs

Let $i$ count ones in the first $K$ letters and put $R=3^i/2^K$. As $b$ varies in (3) its site at time $K$ moves in a single class of odd modulus $Q=3^{i+v}$. Indeed the affine increment for a step $2^K3^v$ is exactly $Q$. We have $R\asymp1$ and
$$
              \log_2 Q=K+\theta v+O(1)
                         \le(\kappa+\alpha+\beta)m+O(1).
$$
The output interval for $5X/4<b<7X/4$ contains $(1.30RX,1.70RX)$ for large $m$, by the $O(K)$ additive bound. Every integer in the output class in this smaller interval therefore lifts to a unique positive $b$ as required.

Fix $y=5$ or $16$. Take all integer pairs $H,N$ with $|N-m/(2-\theta)|\le\sqrt m$ and
$$
       \frac{1.30RX}{y-1/4}< P=\frac{2^H}{3^N}<\frac{1.70RX}{y}.
$$
The interval for $\log_2 P$ has fixed positive width less than one. There are $\asymp\sqrt m$ pairs by uniform distribution of $\theta N$ modulo one on long consecutive intervals. This holds uniformly in the translate by bounding each nonconstant exponential average by the geometric sum and approximating interval indicators from above and below. We have $H=2N+O(\sqrt N)$ and $P\asymp X$.

Use T4 with **no binary restriction** after the prefix, the single prime 3, width $1/4$ and some $0<\epsilon<1-\kappa-\alpha-\beta$. Then $Q\le P^{1-\epsilon}$ eventually. For each pair at least a constant times $P/(Q\sqrt N)$ sites in the output class in $((y-1/4)P,yP)$ first visit $y$ at date $H$ with odd count $N$. These lists are disjoint across pairs because a first visit has unique time and count. This yields $\gg X/Q\asymp X/(2^K3^v)$ choices. They reach 1 since $5,16$ both take four shortcuts to 1, each through 8. Neither visits the other.

Fix one choice. No site through $K$ repeats, since the path reaches 1 later and the initial segment stays far above 2. Swap $T(a)$ and $T(b)$. The new cycle in order is
$$
                  x_1,x_2,\ldots,x_k=a,\quad\text{then }x_1 .
$$
It has least period $k$. Its odd count is $j$ because $b$ and $a$ are both odd. The new trajectory from **$b$ itself** skips the whole cycle and goes directly to $T(a)$, from which it follows the original successful path. No unordered pair is counted twice because on the original successful path only one of the two sites can be upstream of the other. Finally
$$
 \rho(S)=|\ln(T(a)/T(b))|
        =\big|\ln(3^j/2^k)+O(k/X)\big|,
$$
proving (1). The first equality uses the two reciprocal changes. Both altered odd steps still go upwards since $a/b\to1$.

## 5. What the change preserves and what it loses

**Forward words.** At any site $S$ and $T$ give the same answer modulo $2^{u-1}$ since $2^u\mid a-b$. Two same-parity inputs congruent modulo $2^l$ have native images congruent modulo $2^{l-1}$. Starting at an arbitrary common input and inducting, after $i\le u$ steps the two sites agree modulo $2^{u-i}$. The first $u$ departure bits agree. At the two changed sites the gap to the next odd site is at most two by the repeated word, and $u\ge3$ eventually. Every other odd start uses an unchanged first step followed only by even steps before the next odd site.

**Inverse words.** Every site $z$ has even predecessor $2z$ and admits one odd predecessor exactly for $z\equiv2\bmod3$. In the original map it is $(2z-1)/3$. The swap interchanges two odd predecessors congruent modulo $3^v$, preserving all incoming counts. With the same target on both sides the first inverse choice succeeds on both or neither, leaving predecessors congruent modulo $3^v$. At each further step the even choice preserves the current precision. The odd choice, if legal, loses at most one trit. It is legal simultaneously whenever at least one trit remains. This proves the word assertion through depth $v+1$ even if an inverse path uses changed edges repeatedly.

**Basin.** Let $P_T(z)$ include all starts ever visiting $z$ under $T$, including $z$ itself. The set removed from the basin of 1 is exactly
$$
                          P_T(a)\setminus P_T(b).
$$
Indeed starts encountering $b$ first take the bypass, those encountering $a$ first enter the new cycle, and other paths are unchanged. No failing start can visit either site under $T$. The removed set has natural density by the [fixed-label results](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index.md). For every odd departure $x_{i-1}$, $1\le i\le k$, the unused even predecessor $2x_i$ is prime to three. It cannot lie anywhere on the original path from $b$ since $x_i$ has a unique occurrence there with odd predecessor. The $j$ sets $P_T(2x_i)$ are pairwise disjoint, because after the first step each such side site follows the remaining original path. They all lie in the removed set. The [uniform predecessor lower bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/geometric_progressions.tex#L85-L104) gives total density $\gg j/X\gg k/X$. The other branch reaching 8 has positive density and is unchanged.

**Consequence for the run test.** Hold this modified map fixed and take the observation height in Note 093 to infinity. Its limiting excess in [equation (3) of that note](093-run-profile.md) is strictly positive under the same inputs. To see this using only the native neighbor theorem, take the fixed label of reaching 1 under $S$. It is invariant under $T$ off $a,b$. On a modified success, first-hit time under $S$ equals the native time or that time minus $k$. This bounded change disappears in the normalized clock. On pairs joining by the early cutoff, the high-prefix bound of Note 093 excludes visits to $\{1,a,b\}$ before joining except with negligible probability. Thus that proof goes through with the modified success density, strictly between zero and one. The single alteration is held fixed in this limit. There is no uniform lower bound on the excess as the alteration recedes.

## 6. Elementary version with no prescribed size

For any fixed forward and inverse depths, any fixed congruence modulus $M$, any lower bound on the inputs, and any positive tolerance on $\rho$, a swap with the cycle and preservation properties exists on either branch. This part needs no statistical or density input. The sizes may be much larger than in §4.

Choose a balanced word as in §3 with $|k\ln2-j\ln3|$ as small as needed. If $M_0$ is the part of $M$ prime to 6, the affine word acts as a permutation modulo $M_0$ since 2 and 3 are units there. Repeat the word $M_0!$ times to make that action the identity. Choose the initial logarithmic error smaller than the tolerance divided by twice this fixed repetition count. Denote the new length and odd count again by $k,j$.

Take $u\ge3$ and $v\ge1$ large enough for the requested depths and so $2^{u-1}3^v$ contains the full 2 and 3 parts of $M$. As in (3), choose the class modulo $2^{k+u}3^v$. The action modulo $M_0$ is automatic on this word. Therefore $a\equiv b$ modulo $2^{u}3^v M_0$, so even the **outputs** agree modulo $M$.

It remains to choose a successful member. At $K=k+u$ the image of the progression is, from some point on, an entire class modulo $3^{i+v}$ with $i=J_K$. It is a unit class since an odd step has occurred, and neither shortcut takes a unit to a multiple of three. The powers of 2 run through all units modulo $3^s$ for $s\ge1$. Indeed $\nu_3(4^{3^l}-1)=l+1$ by cubing inductively, giving order $2\cdot3^{s-1}$ for 2. Hence the class contains $2^n y$ for arbitrarily large integers $n$, for either $y=5$ or $16$.

Lift such a site back to the progression. As $n$ increases, the entire fixed prefix tends to infinity, the remainder halves to $y$, and the logarithmic cost tends to $|k\ln2-j\ln3|$. Distinctness, closure and word preservation follow as before. This argument also leaves the cycle through 1 and any finite list of its original inverse levels unchanged by taking the two inputs sufficiently large.

## 7. Reproduction

Run **node collatz/checks/two-output.js**. Append **--full** to print the two changed integers in each example. The computation uses exact integer comparisons of the larger to smaller power ratio for the minimum. It uses $\alpha=\beta=1/4$ and $\kappa=2/5$. At each height it finds one pair on each branch, replays the native path to 1 and checks the cycle and the bypass separately. It checks congruences, odd gaps and the changed reverse edges on which the general word argument depends.

| $m$ | Forward bits $u$ | Inverse depth $v+1$ | Period | Odd steps | Native steps from $b$ via 5 | Native steps from $b$ via 16 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 48 | 12 | 8 | 19 | 12 | 310 | 226 |
| 96 | 24 | 16 | 19 | 12 | 469 | 426 |
| 192 | 48 | 31 | 65 | 41 | 1,142 | 839 |
| 384 | 96 | 61 | 84 | 53 | 1,738 | 1,768 |
| 768 | 192 | 122 | 84 | 53 | 3,509 | 3,523 |
| 2,048 | 512 | 324 | 485 | 306 | 11,067 | 12,349 |

**Limitation.** For each individual swap the odd outputs are no longer strictly increasing in the input. The exact affine identity fails at the two chosen sites. A proof using these intact features of the original map could distinguish it immediately. The examples rule out inferring the needed balance from cycle closure, local word tests and parent counts alone. They do not exhibit a failed orbit of the original map. A next question is whether the order of the odd images forces a cancellation between the two routes into 8.
