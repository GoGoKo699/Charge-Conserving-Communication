# The exact finite optimum in every interior sector

[Home](../README.md) · [Model](01-model.md) · [Checks](../verification/README.md)

For a fixed budget, which way should the next carrier travel? [The rank frontier](02-rank-frontier.md) reduces every branch to a word of signs. Taking the best word separately for each input coordinate at each step could combine incompatible schedules. Instead, bound the sum of the largest ranks and track contiguous intervals on a single witness word.

## Result and algorithm

Let $`K\ge 3`$, $`m=K-1`$, $`q\ge 0`$. The initial split can be chosen. For **each** requested final charge $`1\le j\le m`$ the largest reachable Schmidt rank is the same number $`M_{K,j}(q)=U_1(q)`$. Compute it from

```math
\begin{aligned}
 U_0(a)&=0,\qquad U_k(0)=1 &&(1\le k\le m),\\
 U_{m+1}(a)&=\min\{2^a,U_m(a)+1\},\\
 U_k(a+1)&=U_{k-1}(a)+U_{k+1}(a) &&(1\le k\le m).
\end{aligned}
```

Keep two rows. This costs $`O(Kq)`$ additions after initialization and $`O(K)`$ integers of at most $`q+2`$ bits. An empty budget gives rank one. To test squared fidelity $`1-\varepsilon`$ against a rank $`R`$ maximally entangled target, stop at the first row with $`U_1\ge \lceil(1-\varepsilon)R\rceil`$. A spare transfer can always carry vacuum.

At $`K=3`$ the first seven values of $`U_1`$ are 1, 1, 2, 3, 6, 10 and 17. Ignoring the endpoints gives the incorrect value 20 at six transmissions.

## A bound that survives every direction

Write $`x`$ for the vector of capacities including the two vacuum coordinates. Extend it by zeros on the integers. The increments of $`Q_k`$, the sum of its $`k`$ largest entries with $`Q_0=0`$, are decreasing in the weak sense. A sign $`s=\pm1`$ replaces each entry by $`x_i+x_{i-s}`$ before truncation, then caps both endpoints at one.

For any $`k`$ output positions $`A`$, their sum is at most the old sums on $`A`$ and $`A-s`$ taken together. These equal the sums on their intersection and union. The intersection size $`h`$ is at most $`k-1`$ because no nonempty finite set equals its unit translate. Therefore

```math
Q'_k\le Q_h+Q_{2k-h}\le Q_{k-1}+Q_{k+1}.
```

The last inequality transfers units of length from the longer prefix to the shorter one. There are only $`m`$ uncapped coordinates and total mass at most $`2^a`$, so $`Q_{m+1}\le\min(2^a,Q_m+1)`$. Starting from one nonzero entry proves $`Q_k\le U_k`$ by induction. This handles a branch chosen by classical feedback as well as a predetermined schedule.

## Reaching the bound

Put $`C=K/2`$. A plus denotes a transfer from A to B. Solve for $`j\le C`$ first and set $`t=K-2j`$. For $`j>C`$, construct the schedule for $`K-j`$, then replace $`b`$ by $`K-b`$ and reverse every sign. The vector update commutes with this reflection.

**Short schedules.** If $`q\lt K+t`$, start at $`b=j+\lfloor q/2\rfloor\le K-1`$ and send only minus. Every history reaching $`j`$ stays between $`j`$ and $`b`$, hence the rank there is the central binomial coefficient. This is also an upper bound for any initial split and word. Dropping the caps and spatial cutoffs gives the coefficients of $`(1+z)^q`$ shifted by the initial charge minus the number of minus signs.

To identify this value with $`U_1`$, first note that up to time $`K`$ $`U_k`$ equals the sum of the largest $`k`$ coefficients of the Pascal row, padded by zeros, for $`1\le k\le m`$. The largest coefficients form a central interval. On moving back one row the parents of this interval have a central union of length $`k+1`$ and a central intersection of length $`k-1`$, allowing either tie. Thus the sorted sums obey the same interior update as $`U`$ and have the same initialization. For $`a\lt K`$ the row has at most $`m+1`$ entries and its outer entries are one, giving the stated boundary exactly. After time $`K`$ the Pascal prefix sums still dominate the recurrence, since the $`(m+1)`$st largest coefficient is at least one, so the Pascal sums satisfy the boundary inequality in the opposite direction. Thus whenever a central coefficient is attained the bounds coincide.

**Fill, then alternate.** Otherwise start at zero, take $`K`$ plus steps, alternate in either orientation for $`q-K-t`$ steps, then take $`t`$ minus steps. The first part produces the entire Pascal row on $`0,\ldots,K`$ because its only occupied endpoint entries are ones. During alternation both endpoints stay one. We prove the following invariant for $`1\le k\le m`$ at time $`a\ge K`$ before the final run. The sum on the indicated interval of $`k`$ consecutive sites equals $`U_k(a)`$.

| Length | Center |
|---|---|
| Same parity as $`m`$ | $`C`$ |
| Opposite parity | $`C+s/2`$, where $`s`$ is the last alternating sign |

At time $`K`$ either choice of $`s`$ works by symmetry. All these intervals lie in the interior. For an update of sign $`s`$, the union and intersection of the parent intervals have center shifted back by $`s/2`$. Thus they have exactly the previous required centers, since the previous alternating sign was $`-s`$. The empty interval contributes zero. For length $`m+1`$ the union covers every interior coordinate and one endpoint, contributing $`U_m+1`$. This fits below the total mass ceiling since that sum occurs on the actual vector. The recurrence proves the invariant.

**Steer to the desired output.** Expand the final singleton backwards through the last $`t`$ minus signs. After $`d`$ expansions all surviving intervals have center $`j+d/2`$ and lengths among $`d+1,d-1,\ldots`$ down to one or two. This follows by the same union and intersection identity with empty intervals omitted. Every interval is inside $`[j,j+d]\subseteq[1,K-1]`$, so no cap is used in these identities. At depth $`t`$ every center is $`C`$ and all lengths have the parity of $`m`$. Their sums are exactly the corresponding $`U_k(q-t)`$. Recombining gives $`U_1(q)`$, as claimed.

[Coherent histories](03-constructions.md) realize these capacities by conserving local operations. The word can depend on the desired sector. The theorem neither maximizes all sectors on one word nor removes the joint optimization for a target spread over several charges. For example, at $`q=0`$ a single initial split cannot simultaneously fill two sectors. The complexity here counts computation of the optimum, separately from the local width needed to build the state.

## How many excitations remove the communication penalty?

With q transfers and K excitations, the optimal interior rank recovers the unrestricted central binomial benchmark precisely when K grows faster than √q, with an explicit limiting fraction at K proportional to √q. See the [derivation and assumptions](charge-window.md).
