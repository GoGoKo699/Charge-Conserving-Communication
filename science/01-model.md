# Model and exact claims

[Home](../README.md) · [Rank frontier](02-rank-frontier.md) · [Constructions](03-constructions.md) · [Consequences](04-consequences.md) · [Exact finite optimum](05-exact-optimum.md)

## Physical task and resources

Two processors A and B start with a product state of definite total charge $K$. Every coherent local degree of freedom is an occupancy qubit with number operator $N=|1\rangle\langle1|$; register charge is the sum of the qubit number operators. Initial B charge $b$ can be chosen, leaving A charge $K-b$. Additional occupancy modes are initially vacant. The vacuum of each entire local register is unique, however many modes it contains.

Local unitaries commute with local charge. Classical randomness, coordination and instruments with charge-preserving individual Kraus operators are allowed, without pre-shared entanglement, a supply of charge coherence, or an extra neutral quantum register. Joint operations across the processors must be implemented by counted transmissions. A transmission moves one physical occupancy qubit from its current owner to the other processor, whether it is occupied or empty. A blank carrier can remain with the receiver, or be sent back at the cost of another transmission; returning hardware to its original processor is not required.

The task is to prepare a known pure target on the output registers, containing all $K$ excitations. Auxiliary modes are returned to vacuum. Squared fidelity is

```math
F(\rho,\Psi)=\langle\Psi|\rho|\Psi\rangle.
```

All classical trials count, without postselection. Budget $q$ is a hard cap on total transmissions in every branch. It is not an expected count, a count of occupied carriers, or a gate count. Sufficient local vacant modes are available; local width, circuit size, topology and execution time are separate costs.

## Charge-resolved target

Choose the Schmidt decomposition sector by sector:

```math
|\Psi\rangle=\sum_{j=0}^{K}\sum_i\sqrt{\lambda_{j,i}}|A_{j,i}\rangle|B_{j,i}\rangle,
\qquad \sum_{j,i}\lambda_{j,i}=1.
```

Here B and A have charges $j$ and $K-j$, respectively; squared Schmidt coefficients are sorted within each sector. Distinct local vectors in a sector are orthogonal. The two extreme sectors have rank at most one because one side is vacuum.

## Claims

Initialize the rank-capacity vector $C^{(0)}=e_b$. On a physical qubit transmission update

```math
C'_j=\min\{c_j,C_j+C_{j-1}\}\quad(A\to B),\qquad
C'_j=\min\{c_j,C_j+C_{j+1}\}\quad(B\to A)
```

where $c_0=c_K=1$, interior caps are infinite, and out-of-range entries are zero. Optimal squared fidelity for a fixed initial allocation and schedule is the sum of the largest $C_j$ target Schmidt weights in each sector. Optimize over initial allocations and schedules to obtain the hard-cap optimum even with classical adaptation.

For $K\ge3$ and any one prescribed interior sector $j$, the [exact finite optimum](05-exact-optimum.md) computes $M_{K,j}(q)=\max_{b,s} C_j(b,s)$ using $O(Kq)$ additions, where $s$ ranges over direction schedules of length $q$. This maximum is independent of $j$. Its attaining allocation and schedule can depend on $j$, so a target spanning multiple sectors still requires the joint fidelity optimization.

An interior fixed-charge maximally entangled state of rank $R$ has weights $1/R$ in sector $j$. Required rank for fidelity at least $1-\varepsilon$ is $\lceil(1-\varepsilon)R\rceil$. With two excitations the maximum interior rank is $\max(1,q)$; exact nontrivial rank $R\geq2$ requires $q=R$. With fixed $K\geq3$ and fixed interior $j$, rank grows within constant factors of $\mu_K^q$, where

```math
\mu_K=2\cos\left(\frac{\pi}{2K-1}\right).
```

For three excitations the exact optimized rank at $q\geq2$ is $L_q-1$ with Lucas numbers $L_0=2,L_1=1$. At fixed error less than one, optimal communication for $K\geq3$ is $\log_{\mu_K}R+O_{K,\varepsilon}(1)$ as rank increases.

The [rank frontier](02-rank-frontier.md) derives the converse; [constructions](03-constructions.md) attain it. The model inherits Schmidt-rank truncation from unrestricted preparation, but a binary Schmidt index generally cannot be encoded in few physical occupancy qubits under fixed charge. The [related work](../references/README.md) identifies the precise difference.
