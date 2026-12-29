# Related work

[Return to scientific entrypoint](../science/README.md) · [Bibliography (BibTeX)](bibliography.bib)

The question here is not whether entanglement can be created under particle-number conservation. It is the exact communication cost of creating a specified state when the total number of excitations is fixed throughout the protocol, every quantum carrier is one occupation qubit, and all coherent memory is built from the same charged modes. In particular, no entangled seed, charged reservoir, or extra neutral quantum register is provided.

## 1. State-generation complexity without charge constraints

- A. Ambainis, L. J. Schulman, A. Ta-Shma, U. Vazirani and A. Wigderson, *The Quantum Communication Complexity of Sampling*, SIAM J. Comput. **32**, 1570–1585 (2003). [DOI](https://doi.org/10.1137/S009753979935476) · [Author-hosted full text](https://people.eecs.berkeley.edu/~vazirani/pubs/qcom.pdf).
- R. Jain, Y. Shi, Z. Wei and S. Zhang, *Efficient Protocols for Generating Bipartite Classical Distributions and Quantum States*, IEEE Trans. Inf. Theory **59**, 5171–5178 (2013). [DOI](https://doi.org/10.1109/TIT.2013.2258372) · [Preprint arXiv:1203.1153](https://arxiv.org/abs/1203.1153).

Ambainis *et al.* distinguish sampling classical values from creating a coherent superposition with prescribed amplitudes. Jain *et al.* give the unrestricted approximate-rank characterization for bipartite pure-state generation (preprint Theorem 1 and Sections 2–3). These establish the relevant communication benchmark: for a maximally entangled state of rank $R$, unrestricted exact preparation needs and admits $\lceil\log_2 R\rceil$ transmitted qubits. For a general pure target, approximation is governed by the weight retained in an optimal Schmidt-rank truncation.

Our sector-rank overlap argument uses the same low-rank approximation principle. The change is dynamical: the rank cannot generally be doubled per transmitted qubit when charge conservation is imposed. One occupation carrier has two charge grades, and the receiving laboratory can increase its particle number only in the occupied branch. The one-dimensional vacuum space at either laboratory caps the Schmidt ranks of the two endpoint charge sectors at one, producing the boundary conditions for the rank recursion. The resulting sharp growth rate $\mu_K$ depends on fixed total charge $K$, and the one-way communication frontier is different from the interactive frontier. The unconstrained approximate-rank theorem alone does not yield these charge-resolved rules.

## 2. Particle-number superselection and charge-resolved entanglement

- N. Schuch, F. Verstraete and J. I. Cirac, *Nonlocal Resources in the Presence of Superselection Rules*, Phys. Rev. Lett. **92**, 087904 (2004). [DOI](https://doi.org/10.1103/PhysRevLett.92.087904) · [Preprint arXiv:quant-ph/0310124](https://arxiv.org/abs/quant-ph/0310124).
- N. Schuch, F. Verstraete and J. I. Cirac, *Quantum Entanglement Theory in the Presence of Superselection Rules*, Phys. Rev. A **70**, 042310 (2004). [DOI](https://doi.org/10.1103/PhysRevA.70.042310) · [Preprint arXiv:quant-ph/0404079](https://arxiv.org/abs/quant-ph/0404079).
- L. Heaney and V. Vedral, *Natural Mode Entanglement as a Resource for Quantum Communication*, Phys. Rev. Lett. **103**, 200502 (2009). [DOI](https://doi.org/10.1103/PhysRevLett.103.200502) · [Preprint arXiv:0907.5404](https://arxiv.org/abs/0907.5404).

In the detailed Schuch–Verstraete–Cirac account, Section II formulates local number-preserving operations as direct sums of operations within fixed local-charge spaces; Section III.A uses sector-ordered Schmidt vectors for pure-state conversion. The distinction between entanglement within a number sector and coherence between local-number sectors is essential. Our rank-vector bookkeeping explicitly inherits this decomposition. Their asymptotic conversion theory introduces entropy of entanglement and superselection-induced local-number variance as two resources. It uses LOCC and studies conversion of already distributed states, not the number of physical carriers needed to generate such a state from a product input. Also, their discussion of ancillas permits charge-shifting effective system operators; here the complete inventory must keep exactly $K$ excitations and vacuum ancillas cannot supply additional charge.

Heaney–Vedral show how pre-existing single-particle mode entanglement can be useful for dense coding and teleportation under a particle-number superselection rule. Their task consumes or uses an entangled resource and may employ a shared reservoir. In our task, initial shared entanglement and external coherent number reservoirs are absent, and every sent occupation qubit counts whether it is empty or occupied.

The target with definite local charges used for the sharp communication law is entanglement *within* the chosen local-number sector. In particular, it does not rely on access to a coherent phase reference between different charge sectors.

## 3. Distributed Dicke preparation

- Z. Chen, J. Nie, X. Sun, J. Zhang and J. Zhu, *Scalable Multi-QPU Circuit Design for Dicke State Preparation: Optimizing Communication Complexity and Local Circuit Costs*, preprint (2026). [arXiv:2601.20393v1](https://arxiv.org/abs/2601.20393v1).

This preprint is a nearby algorithmic comparison: it derives logarithmic communication in the two-QPU Dicke preparation setting (Theorem 4) and gives multi-QPU circuits with polynomial local size and depth. Its general lower-bound method (Theorem 3) tracks tensor rank, which specializes to matrix rank for two processors.

The model in Section 2.1 uses arbitrary single-qubit gates and CNOT, and the two-QPU construction in Section 3 copies a binary excitation-allocation label with nonlocal CNOT gates. An occupation-qubit CNOT generally changes the total occupation of its two operands. Thus a final fixed-Hamming-weight state does not imply that every intermediate operation preserves the physical total excitation count. Furthermore, for a two-bank Dicke state, each feasible local-charge sector itself has Schmidt rank one; its large *total* Schmidt rank comes from superposing different charge allocations. The targets with large $R$ in our sharp fixed-sector law instead have high rank inside one local-charge sector, with $K$ fixed.

Accordingly these works answer complementary questions. We do not claim a better unrestricted Dicke-state circuit, or transfer its local-depth bounds to our model; we characterize a different communication resource when exact excitation conservation and carrier type are imposed.

## 4. Coherent modes, single-particle signaling, and energy-constrained capacities

- F. Del Santo and B. Dakić, *Two-Way Communication with a Single Quantum Particle*, Phys. Rev. Lett. **120**, 060503 (2018). [DOI](https://doi.org/10.1103/PhysRevLett.120.060503) · [Preprint arXiv:1706.08144v3](https://arxiv.org/abs/1706.08144v3).
- M. M. Wilde and H. Qi, *Energy-Constrained Private and Quantum Capacities of Quantum Channels*, IEEE Trans. Inf. Theory **64**, 7802–7827 (2018). [DOI](https://doi.org/10.1109/TIT.2018.2854766).

The single-particle protocol of Del Santo–Dakić starts with one particle coherently shared between the laboratories, uses a spatial-superposition communication task and analyzes success subject to a propagation-time constraint. This is not a generation task with no shared entangled state, branchwise specified directions and a count of occupation-qubit transfers. Our statement that the one-particle sector offers no rank larger than one *at any fixed local charge* does not rule out their two-way signaling result; a particle superposed across different local charges can have total Schmidt rank two.

Energy-constrained channel coding studies reliable information rates when signal energy is bounded, e.g. the energy-constrained capacities characterized by Wilde–Qi. The present resource law is instead a fixed-inventory, finite-dimensional carrier generation problem. An expectation-value energy constraint does not fix a global charge sector at every step. Neither a many-particle coherent reservoir nor a high-dimensional neutral carrier is free in our model.

## Scope of the comparison

The relevant ingredients inherited from prior literature are Schmidt-rank preparation bounds, low-rank fidelity optimization and charge-sector decomposition. The distinct claims established here concern the coupled directional rank update with one-dimensional vacuum endpoints, its attainable fixed-charge frontiers, the transition from two to three total excitations, the sharp exponential growth base for larger fixed inventories, and the [exact finite optimization](../science/05-exact-optimum.md) for an individually requested interior charge. The latter proof uses the elementary intersection and union identity for a set and its translate. Attainment requires a feasible word with the same direction across all sectors at each step. The schedule and sorted rank recurrence are derived here.

The literature comparison was refreshed on 18 December 2026 using the cited papers and searches for fixed-particle-number, charge-conserving and energy-constrained communication, bipartite state generation, distributed Dicke preparation, and two-way single-particle communication. These targeted searches did not identify the same finite directional rank characterization or fixed-inventory growth rate. This is not an exhaustive priority certification or an independent peer review.
