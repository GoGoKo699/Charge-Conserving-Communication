# From standard entanglement to charge-constrained communication

## Educational anchor

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The [author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) identifies the April 2018 publication and provides the [January 2018 author-hosted manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Page references below use that standard-layout manuscript; it is a pre-publication copy for personal use, not redistributed here.

Read the relevant portions rather than the whole textbook.

| Anchor section | Why it matters in this project |
|---|---|
| §1.1.3, operator decompositions and norms, pp. 24–34 (Schmidt decomposition, p. 31; spectral norm, p. 32) | A bipartite pure state is a matrix in disguise. Its number of nonzero singular values is its Schmidt rank. A transfer matrix's largest singular value controls repeated rank growth. |
| §2.1.1–2.1.3, registers, states, reductions and purifications, pp. 58–71 | Separate local registers, determine what their dimensions mean, and distinguish a conditioned pure state from the average state of an instrument. |
| §2.2.1–2.2.2, channels and their representations, pp. 72–90 | Understand completely positive maps, their operator representations, and how an isometry can be implemented locally. |
| §3.2, fidelity | Relate the overlap of a pure target to a state's approximation error. |
| §6.1.1, separability, pp. 310–324 | Understand entanglement rank and the bounded-rank overlap estimate in Proposition 6.15 and equation (6.84). |
| §6.1.2, separable maps and LOCC, pp. 324–332 | Local operations and classical communication cannot freely increase entanglement rank; see Theorem 6.23. |

The text's Schmidt decompositions use tensor-product vectors rather than Dirac kets; the project uses kets. Watrous defines fidelity with a square root. Here $F$ denotes **squared** fidelity, so for a unit pure target $|\psi\rangle$ and state $\rho$,

$$
F=\langle\psi|\rho|\psi\rangle.
$$

The project also imposes local excitation conservation, vacuum ancillary qubits, and a charge-bearing communication channel. These are new task assumptions; they are not part of the textbook's ordinary LOCC setting.

## 1. A rank for every local charge

A qubit can have zero or one excitation, represented by $|0\rangle$ and $|1\rangle$. A register with $n$ such qubits has number operator

$$
N=\sum_{i=1}^{n}|1\rangle\langle1|_i.
$$

A local conserving operation acts within eigenspaces of its register's number operator. The vacuum, the state of charge zero, has only one basis vector no matter how many empty qubits are present. A sector of positive charge, on the other hand, can contain many orthogonal configurations when the local register has many modes.

Let the two parties be A and B and fix the total excitation number at $K$. Their joint state can be decomposed as a sum of vectors of B charge $j$, with A charge $K-j$. Apply the textbook Schmidt decomposition separately to each sector; call its rank $r_j$. At both ends, $r_0\leq 1$ and $r_K\leq 1$, because one party is in its one-dimensional vacuum.

This is stronger information than a single rank bound for the full vector.

## 2. Sending a physical qubit moves between sectors

Consider one transfer A to B. The carrier is a physical occupation qubit, not an abstract neutral logical qubit. If its occupation is zero, B's charge remains $j$. If its occupation is one, B's charge increases by one. The result in sector $j$ has contributions from the old sectors $j$ and $j-1$.

Consequently the new sector Schmidt rank is at most the sum of their old ranks. A transfer in the opposite direction replaces $j-1$ by $j+1$. Local operations preserving charge in each branch cannot increase the rank of a sector. Classical messages do not move coherent charge.

This explains why the communication proof must track the entire rank vector and why both vacuum boundaries are constrained. See the [rank frontier](../science/02-rank-frontier.md) for the exact statements.

## 3. A worked example: three excitations, two messages

Fix $K=3$, with B initially holding one excitation and A holding two. The interior B charges are 1 and 2. A sends one qubit to B, then B sends one qubit back.

There are two charge paths that begin and end with B charge one and stay strictly inside the permitted interval: the carriers both have occupation zero, or both have occupation one.

These are not classical alternatives if the sender coherently splits the amplitude and both parties preserve the resulting prefix labels. In the occupied-carrier branch, the sender retains at least one excitation to encode its label, and the receiver stores the enlarged charge and the same label. In the empty-carrier branch, it stores a different label. At the end both parties again have their original local charges. Choosing equal amplitudes produces a two-term Schmidt state after local basis changes, with no remaining uncounted excited carrier.

The physical messages matter even on the all-vacuum branch: each of the two transmitted qubits is counted.

For the general construction, see [coherent charge paths](../science/03-constructions.md).

## 4. From path growth to the communication law

The interior rank vector has $K-1$ entries. Its one-direction update matrix is a bidiagonal matrix $L=I+S$, where $S$ shifts one entry towards higher B charge. The reverse direction uses its transpose $L^T$.

At $K=3$ this is especially transparent:

```math
L=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
L^TL=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
```

Alternating two messages gives a path-count matrix whose largest eigenvalue is $(3+\sqrt5)/2$. Its square root is the golden ratio $\varphi=(1+\sqrt5)/2$. Hence the number of accessible returning interior histories grows at rate $\varphi$ per message, up to constant factors at fixed charge. This is a growth law, not the assertion that every direction string is optimal at finite cost. The full capped recurrence gives the exact three-excitation maximum $L_q-1$ for $q\geq2$, where the Lucas numbers begin 2, 1 and each next number is the sum of the previous two. The endpoint saturation proof is in the [rank frontier](../science/02-rank-frontier.md#exact-finite-result-for-three-excitations).

Generally the singular norm is

$$
\mu_K=2\cos\frac{\pi}{2K-1}.
$$

For $K\geq3$ the rate exceeds one. A maximally entangled target of rank $R$ requires a number of interactive transmissions logarithmic in $R$, with leading base $\mu_K$. For $K=2$, the only interior charge is 1, so the same interior branching mechanism is absent: the boundary rank constraints instead allow only linear growth. The precise theorem, error convention, and construction are in the [scientific account](../science/04-consequences.md).

## 5. From a growth rate to an optimal schedule

The spectral norm tells us how fast ranks can grow. At a fixed budget it still matters where that growth appears. Take $K=6$ and $q=8$. Starting with charge zero at B, seven forward sends and one reverse send produce

$$
(1,28,56,70,56,22,1).
$$

Charge three has rank 70, but what if the target charge is one? Start B at five and send eight times from B to A. Exactly four of these carriers must be occupied. All such histories stay between charges one and five. They give rank $\binom84=70$ at charge one. For any eight directions, allowing every charge on the integer line would give a shifted Pascal row. Its largest entry is also 70, so the second schedule is optimal.

Now try $K=3$ and six sends. The free Pascal bound gives 20. The vacuum caps reduce the optimum to 17. To sharpen the bound, order all coordinates by rank, including the endpoints, and add the largest $k$. Trace the $k$ selected sites back one transmission. The two sets of parents overlap in at most $k-1$ sites. For instance, two consecutive sites have one common parent and three distinct parents altogether. Their updated sum is at most the old largest entry plus the old three largest entries. The [exact finite optimum](../science/05-exact-optimum.md) generalizes this inequality and shows how to attain the final one-site bound with one common direction at each step.

## 6. Where the textbook ends and the research begins

The imported tools are Schmidt decomposition, rank subadditivity, local operations, fidelity and spectral norms. The project applies these tools to a different communication model and makes a more specific claim:

- Each carrier has a two-dimensional occupation register and a unique vacuum.
- Excitation number is conserved by every local branch, with a fixed global total.
- There is no pre-shared entanglement or free neutral coherent side channel.
- Every transfer is counted in either direction, whether its carrier is occupied or empty; the carrier need not be returned to its originating party.
- The comparison is a communication-only resource law, not a bound on local mode count, gate count, or hardware time.

Neutral coherent memory, extra shared resources, external charge reservoirs, or a different transport cost can invalidate the interpretation of the converse. Conversely, the textbook LOCC result is not a substitute for the sector-resolved transfer proof: local operations do not communicate occupation qubits.

[Thirty-milestone learning map](milestones.md) · [Learning route](README.md) · [Project overview](../README.md)
