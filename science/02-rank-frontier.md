# Rank frontier and optimal fidelity

## 1. Charge-resolved Schmidt ranks

Write $j$ for the excitation number in processor B, so processor A has $K-j$ excitations. Because the total number $K$ is fixed, any pure joint state has a Schmidt decomposition arranged by local charge,

```math
|\Psi\rangle=\sum_{j=0}^{K}\sum_{i=1}^{r_j}
\sqrt{p_{j,i}}\,|a_{K-j,i}\rangle|b_{j,i}\rangle.
```

The $p_{j,i}$ are squared Schmidt coefficients and sum to one. In each local sector the vectors are orthonormal. We call $r_j$ the charge-resolved Schmidt rank, with $r_j=0$ for an absent sector. The total Schmidt rank is the sum of the sector ranks. Vacuum is one-dimensional on each processor, even if the processor has arbitrarily many occupancy-qubit modes. Consequently,

$$
r_0\leq 1,\qquad r_K\leq 1.
$$

The one-dimensional vacuum premise does real work: it does not hold if an unused coherent register can store information with no charge.

Fix a complete classical transcript, including any refining Kraus outcomes. The remaining state can be treated as pure, with charge-resolved ranks as above. A local charge-preserving operation acts separately on each local charge sector. In a fixed branch it is a linear map on its own side of the bipartition, so cannot increase any $r_j$. Final classical mixing is handled by averaging the squared fidelity of the branches.

## 2. One transmitted occupancy qubit

Consider a carrier sent from A to B, with its occupation basis labelled $0,1$. An old sector of B charge $j$ contributes to the new sector $j$ if the received carrier is vacuum; an old sector of charge $j-1$ contributes if it is occupied.

In the sender's vectors, decompose the carrier into its two occupation components. For a specified component the remaining sender vectors are obtained by a local linear map. Thus each contributing old Schmidt term supplies at most one product term to the specified new charge sector. Combining both contributions and using the unique vacuum gives

```math
r'_j\leq \min\{c_j,r_j+r_{j-1}\},
```

where $c_0=c_K=1$ and no cap is applied to interior $c_j$; unavailable ranks are zero. The reverse transfer has the analogous bound

```math
r'_j\leq \min\{c_j,r_j+r_{j+1}\}.
```

Equivalently the interior recurrence is addition with the adjacent sector, and the two extremes are truncated to one. These inequalities count the transfer itself, even when the carrier is always vacuum. The carrier is included in the recipient's charge when crossing the bipartition.

Local clocks, classical messages and conditional local gates are not exceptions to this argument. Condition on their actual outcomes and use the direction of each actual transmission in that branch. An additional neutral quantum channel, an initially entangled supply, or an uncharged mode with internal degeneracy would instead alter the rank bound.

## 3. Exact finite frontier

Let $b$ be the initial charge of B, so the definite-charge product input has rank vector $e_b$, with just one entry equal to one. For a direction word $s=(s_1,\ldots,s_q)$, set $s_t=+1$ for A to B and $s_t=-1$ for B to A. Define a capacity vector $C(b,s)$ by starting at $C_j^{(0)}=\delta_{j,b}$ and iterating

```math
C_j^{(t+1)}=
\min\{c_j,C_j^{(t)}+C_{j-s_{t+1}}^{(t)}\}.
```

The convention outside $0,\ldots,K$ is zero. This update is monotone in each input rank. Therefore the actual final ranks are bounded componentwise by $C(b,s)$, including in any live classical branch. Unlike the rank inequality alone, $C$ is entirely classical and can be evaluated for a given word without simulating quantum states.

For a pure target of total charge $K$, write its squared Schmidt coefficients in each sector as $\lambda_{j,1}\geq\lambda_{j,2}\geq\cdots$, padded by zeros. They sum to one across all sectors. Define

$$
W_j(m)=\sum_{i=1}^{m}\lambda_{j,i},\qquad W_j(0)=0.
$$

The maximum squared fidelity $F$ to this target for a fixed initial charge allocation and direction word is exactly

$$
F_{b,s}=\sum_{j=0}^{K}W_j(C_j(b,s)).
$$

**Converse.** In a pure branch, the reduced support of A in sector $K-j$ has dimension at most $C_j$. Projecting the target onto these supports gives an upper bound on its squared overlap with the branch. The target's reduced density operator in that sector has eigenvalues $\lambda_{j,i}$. The weight on any subspace of rank at most $C_j$ is at most the sum of its largest $C_j$ eigenvalues: this follows by expanding the projection in the eigenbasis and maximizing its diagonal weights in $[0,1]$ at fixed sum. Summing over $j$ yields the claimed bound.

**Attainment.** The capacity entries are the counts of charge-valid carrier histories, with all interior histories retained and at most one history retained at either boundary at each step. They admit a coherent implementation with arbitrary leaf amplitudes; see [the construction](03-constructions.md#1-coherent-history-tree). Select exactly the available largest Schmidt coefficients in each sector and assign amplitudes proportional to their square roots. Local charge-preserving isometries identify the resulting prefix labels with the actual target Schmidt vectors. The resulting state is the normalized projection onto the selected Schmidt terms, with squared fidelity equal to their total weight. If this total is zero, every protocol for the specified schedule has zero overlap; the zero optimum is automatic.

Suppose we may choose initial allocation and send directions, with a hard cap of $q$ transfers, and have sufficient local occupancy modes. The exact optimum, including adaptive classical protocols, is

```math
F^*(q)=\max_{0\leq b\leq K,\,s\in\{+1,-1\}^q}
\sum_{j=0}^{K}W_j(C_j(b,s)).
```

The upper bound holds in every transcript for the particular initial allocation and direction word. An adaptive protocol is a mixture of those branches, and pure-target squared fidelity is linear in the output density operator. It cannot outperform the maximum. Words shorter than $q$ can be padded with vacuum transfers; equivalently, the capacity update never decreases an entry. A deterministic direction word attaining the maximum has a coherent construction. If the initial allocation is prescribed, omit the maximum over $b$.

The model allows a sufficient number of local initially vacant occupancy modes, but does not allow a reservoir of extra excitations. If the target uses all $K$ excitations while unobserved local occupancy modes are present, projection onto the target total-charge sector forces the remaining modes to be vacuum. Thus the squared overlap bound applies also to the reduced target-register state in that case. The attaining constructions actually return unwanted auxiliary modes to vacuum. It is not a theorem about arbitrary discarded charged reservoirs, coherent communication through classical records, or a bound on *expected* transmission count.

## 4. Fixed-charge maximally entangled target

For a maximally entangled pure target of Schmidt rank $R$ with B charge $j$ fixed in the interior, each of its $R$ squared Schmidt coefficients is $1/R$. The exact finite frontier simplifies to

$$
F^*(q)=\min(1,\frac{M_{K,j}(q)}{R}),
$$

where

$$
M_{K,j}(q)=\max_{b,s}C_j(b,s).
$$

This characterizes the minimum hard cap required for *any* prescribed squared fidelity $1-\epsilon$, for $0\leq\epsilon\lt1$: it is the smallest $q$ with $M_{K,j}(q)\geq\lceil(1-\epsilon)R\rceil$. For $K\ge3$ the [exact finite optimum](05-exact-optimum.md) equals the same number $U_1(q)$ for each interior $j$. The sorted sums recurrence computes it in $O(Kq)$ additions and the construction supplies an optimal schedule. The following spectral argument determines its asymptotic growth.

## 5. Interaction law for three or more excitations

Let $m=K-1$, define the interior rank vector $x=(r_1,\ldots,r_m)^T$, and let $L=I+S$, where $S$ is the lower shift on $m$ components. The reverse direction uses $L^T$. Each step satisfies either $x'\leq Lx+e_1$ or $x'\leq L^Tx+e_m$ componentwise. The extra unit vector bounds the contribution from a vacuum endpoint. Since the entries are nonnegative, the Euclidean norm satisfies

```math
\|x'\|_2\leq \mu_K\|x\|_2+1,
\qquad
\mu_K=\|L\|_2=2\cos\frac{\pi}{2K-1}.
```

For completeness, $L^TL$ is tridiagonal with off-diagonal entries one and diagonal entries two except the last, which is one. The eigenvector components may be chosen as $v_\ell=\sin(\ell\theta)$, $1\leq\ell\leq m$. The boundary conditions are $v_0=0$ and $v_{m+1}=-v_m$. The resulting $m$ angles are $\theta=2\pi a/(2m+1)$, for $a=1,\ldots,m$. The corresponding eigenvalues are $2+2\cos\theta$. The largest singular value of $L$ is therefore $2\cos(\pi/(2m+1))$, as used above.

For $K\geq3$, $\mu_K>1$, and iteration from a product input gives

```math
\|x^{(q)}\|_2\leq
\mu_K^q+\frac{\mu_K^q-1}{\mu_K-1}.
```

At fixed $K$, the right hand side is bounded by a constant times $\mu_K^q$. This upper bound covers every direction word and does not require directions to alternate.

For attainment, alternate A to B and B to A, and keep only histories strictly inside the charge interval, starting and ending at the desired $j$. On the interior, a forward step gives $L$, and a reverse step gives $L^T$. For $q=2t$, the number of returning histories is

$$
H_j(2t)=[(L^TL)^t]_{jj}.
$$

The largest-eigenvalue eigenvector of the positive irreducible tridiagonal matrix $L^TL$ can be taken with all entries positive. Normalize this vector to unit norm and call it $v$. All eigenvalues are nonnegative, so the spectral decomposition of the diagonal entry gives

$$
v_j^2\mu_K^{2t}\leq H_j(2t)\leq \mu_K^{2t}.
$$

Selecting any desired number up to this count and implementing the history construction proves attainability. In particular any $R$ can be attained exactly using even $q$ at most two greater than $\log_{\mu_K}(R/v_j^2)$. Together with the converse this gives a matching leading communication cost, for fixed $K,j,\epsilon$ and growing $R$:

$$
q^*(R,\epsilon)=\log_{\mu_K}R+O_{K,j,\epsilon}(1),
\qquad K\geq3.
$$

The result also holds for exact preparation, $\epsilon=0$. At $K=3$, the base is $\mu_3=2\cos(\pi/5)=(1+\sqrt5)/2$, the golden ratio. Alternating directions are sufficient for the leading rate; the exact finite optimum can use other direction words. The result is not uniform in a simultaneously growing $K$ or vanishing target fidelity.


### Exact finite result for three excitations

The full capped recurrence makes the golden-ratio asymptotic concrete. In fact, for either fixed interior charge, optimizing the initial local allocation and the direction word gives

$$
M_{3,1}(q)=M_{3,2}(q)=L_q-1\quad(q\geq2),
$$

where the Lucas numbers satisfy $L_0=2$, $L_1=1$, and $L_{q+1}=L_q+L_{q-1}$. For zero or one transfer the maximum is one.

To prove the formula, sort the pair of interior ranks after each step, calling the larger $M$ and the smaller $S$. Starting from a single populated sector, after one transmission either both interior entries are at most one and the endpoints have rank zero, or at most one interior entry is nonzero. In either case after two transmissions the sorted pair is bounded by $(2,1)$. After three it is bounded by $(3,3)$; this pair is attained by initial B charge zero and three forward transfers, giving the full vector $(1,3,3,1)$.

Once both endpoints are saturated, they remain saturated under either direction. For all reachable interior pairs with $M\geq S\geq1$, either direction can produce at most the sorted pair $(M+S,M+1)$. Indeed the two update entries consist of a sum of the two old interior values and one old interior value plus at most one; if the old smaller value is zero the same conclusion with the bound pair applies once compared to a dominating pair with $S\geq1$. Choosing the direction so that the old smaller component receives the sum and the old larger component receives the endpoint addition attains exactly $(M+S,M+1)$ at the saturated endpoints. This update is componentwise monotone on ordered pairs, and hence iteration from the dominating attained pair $(3,3)$ gives the exact maximum for every $q\geq3$. In particular $M_{q+1}=M_q+M_{q-1}+1$, with $M_2=2$ and $M_3=3$. Thus $M_q+1=L_q$. Reflecting all charges and directions places the maximal component at either desired interior index.

A few exact ranks are:

| Transfers | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Maximum rank at either interior charge | 1 | 1 | 2 | 3 | 6 | 10 | 17 | 28 | 46 |

This refinement holds for the optimized initial allocation and hard transmission count of the stated model. It need not hold for a prescribed initial B charge or a prescribed direction word.

## 6. Two excitations: linear cost

When $K=2$, the only interior charge is $j=1$. The two endpoints have rank at most one, so every transfer increases $r_1$ by at most one. After the first transfer from a definite-charge product input, $r_1\leq1$: at most one original sector is populated. Therefore

$$
M_{2,1}(0)=1,\qquad M_{2,1}(q)=q\quad(q\geq1).
$$

Equality at positive $q$ follows from a one-way construction: start with both excitations on A, use one excitation as a local label and the other as a single occupied carrier rail in a train of $q$ qubits. A makes a coherent correlated one-hot state, retains its label and sends all $q$ carrier rails to B. The final two one-excitation systems have rank $q$, with no extra excitation. At any fixed $\epsilon\lt1$ the exact transmission count is zero if $\lceil(1-\epsilon)R\rceil\leq1$, and otherwise it is $\lceil(1-\epsilon)R\rceil$. In particular exact preparation of rank $R\geq2$ takes $R$ transmissions.

For $K\lt2$, a pure target of fixed local charge cannot have Schmidt rank greater than one. The qualitative transition at three excitations is that both sides can retain a local label excitation while a further excitation travels in superposition of occupation histories.

## 7. One-way communication

If every transfer is A to B, B charge can only increase. For a fixed interior target charge $j$ and initial B charge $b\leq j$, exactly $w=j-b$ of the $q$ sent occupation bits must be one. There are $\binom{q}{w}$ such bit strings (zero if $w>q$). The capped recurrence gives this value exactly for the interior entry: on a monotone path ending in the interior no intermediate visit to charge $K$ can occur; an initial stay at charge zero has only one history.

Optimizing initial allocation in the stated model,

$$
M_{K,j}^{A\to B}(q)=\max_{0\leq w\leq j}\binom{q}{w}.
$$

For the reverse direction replace $j$ by $K-j$. These are also achievable by coherently sending a fixed-weight carrier string with the desired rank, or directly by the finite history construction. For $q$ sufficiently large the maximum is at $w=j$ in the A-to-B case. Thus for fixed $j\geq1$ and fixed error, as $R$ grows,

$$
q_{A\to B}(R,\epsilon)=
\big[j!(1-\epsilon)R\big]^{1/j}+O_j(1).
$$

The corresponding optimum in the opposite direction has power $1/(K-j)$; at fixed $K,j$ the best one-way direction has power $1/\max(j,K-j)$. These formulae are for free selection of the initial *local* allocation of the fixed total charge. For a prescribed initial allocation, use the single binomial coefficient determined by its net transmitted weight; that distinction can change feasibility.

The interaction law is therefore an exponential communication separation in $\log_2R$ at every fixed $K\geq3$ and interior target charge. It relies on repeated transfers of individual charge-bearing occupancy qubits, not general qudits with arbitrary internal degeneracy or free charge-neutral carriers. Local control size, routing and latency remain separate resources.
