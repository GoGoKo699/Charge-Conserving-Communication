# Thirty scientific milestones

The map has 12 preliminaries and 18 research-narrative milestones. It is a single dependency-ordered route from the physical communication model to the conservation-induced interaction law. Each entry specifies a question, an understanding target, dependencies and its connection to the project.

The educational anchor is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) (2018, author-hosted manuscript). Section numbers are given below; the [bridge](bridge.md) explains exactly how the textbook's results enter this project.

## Phase I — Preliminaries (1–12)

### 1. A physical occupation qubit

- **Question:** What is the difference between a two-dimensional state space and a two-state occupation carrier?
- **Understanding target:** Identify the vacuum and occupied states, their excitation numbers, and the possibility of superposing them.
- **Dependencies and connection:** Starting point; gives every subsequently counted message its physical meaning.
- **Sources:** Anchor §2.1.1–2.1.2; [model](../science/01-model.md).

### 2. Tensor products of local registers

- **Question:** How do two parties' local state spaces form one joint system?
- **Understanding target:** Distinguish a product vector from a sum of product vectors, and explain how local dimensions combine.
- **Dependencies and connection:** 1; prepares the bipartition used in Schmidt decomposition.
- **Sources:** Anchor §2.1.1–2.1.3; [model](../science/01-model.md).

### 3. Local number and fixed total charge

- **Question:** What can the two parties change independently when their total excitation number is fixed?
- **Understanding target:** Construct local number operators and identify the allowed pairs of local charges with total $K$.
- **Dependencies and connection:** 1–2; gives the sector coordinate $j$ for B and $K-j$ for A.
- **Sources:** [Bridge, section 1](bridge.md); [model](../science/01-model.md).

### 4. The dimensions of charge sectors

- **Question:** Why do many empty physical qubits still have only one vacuum configuration?
- **Understanding target:** Count occupancy configurations in a fixed-charge sector and distinguish the one-dimensional vacuum from a positive-charge sector with many configurations.
- **Dependencies and connection:** 3; identifies the boundary rank constraints and the interior memory resource.
- **Sources:** [Model](../science/01-model.md); [bridge, section 1](bridge.md).

### 5. Charge-conserving local operations

- **Question:** What does it mean for a local unitary to preserve excitation number?
- **Understanding target:** Explain its block-diagonal action on number eigenspaces, including arbitrary unitaries within a sector.
- **Dependencies and connection:** 3–4; establishes the local transformations allowed in the proof and construction.
- **Sources:** Anchor §2.2.1–2.2.3; [model](../science/01-model.md).

### 6. Isometries and vacuum ancillas

- **Question:** When can an orthogonal input-output correspondence be extended to an allowed local unitary?
- **Understanding target:** Explain why a map preserving inner products on a sector can be completed to a sector unitary when sufficient modes are provided.
- **Dependencies and connection:** 4–5; supplies the implementation principle for coherent prefix labels.
- **Sources:** Anchor §2.2.2; [constructions](../science/03-constructions.md).

### 7. Schmidt decomposition and rank

- **Question:** How many orthogonal correlated terms does a pure bipartite state really need?
- **Understanding target:** Read a Schmidt decomposition, relate its nonzero coefficients to matrix singular values, and distinguish Schmidt rank from individual local dimensions.
- **Dependencies and connection:** 2; establishes the core quantity that communication must grow.
- **Sources:** Anchor §1.1.3 (p. 31); [rank frontier](../science/02-rank-frontier.md).

### 8. Schmidt rank under local maps

- **Question:** Why cannot a local linear operator turn one product term into many Schmidt terms?
- **Understanding target:** Derive nonincrease of pure-state Schmidt rank under a product of local linear maps, including a fixed measurement branch.
- **Dependencies and connection:** 5, 7; anchors the branchwise converse before any qubit crosses the bipartition.
- **Sources:** Anchor §6.1.2 (Theorem 6.23 for the related mixed-state rank statement); [rank frontier](../science/02-rank-frontier.md).

### 9. Conditioning and averaging

- **Question:** Why does a conditional measurement outcome not automatically characterize the protocol's overall output?
- **Understanding target:** Distinguish a Kraus branch from the state averaged over all classical records and explain why a branch probability cannot be discarded.
- **Dependencies and connection:** 5, 8; makes the no-postselection communication guarantee precise.
- **Sources:** Anchor §2.1.2 and §2.2.2; [model](../science/01-model.md).

### 10. Fidelity to a uniformly entangled state

- **Question:** How close can a rank-limited vector be to an equal-Schmidt-weight target of rank $R$?
- **Understanding target:** Derive the squared-overlap bound given by the available Schmidt rank divided by $R$, capped at one.
- **Dependencies and connection:** 7–9; converts the rank-growth converse into an approximate communication converse.
- **Sources:** Anchor §3.2 and §6.1.1 (Proposition 6.15 and equation 6.84); [rank frontier](../science/02-rank-frontier.md).

### 11. Matrix rank under sums

- **Question:** Why can adding two coefficient matrices produce rank at most the sum of their ranks?
- **Understanding target:** Explain rank subadditivity using column spaces and use it to bound the sum of two sector contributions.
- **Dependencies and connection:** 7; supplies the elementary inequality behind the transfer recurrences.
- **Sources:** Anchor §1.1.2–1.1.3; [rank frontier](../science/02-rank-frontier.md).

### 12. The spectral norm and iterated growth

- **Question:** What controls the maximum norm increase when a matrix acts repeatedly?
- **Understanding target:** Compute the induced Euclidean norm from the largest eigenvalue of the matrix's transpose times itself, and interpret a product-of-norms bound.
- **Dependencies and connection:** 7, 11; will turn repeated communication updates into a uniform exponential upper bound.
- **Sources:** Anchor §1.1.3 (p. 32); [rank frontier](../science/02-rank-frontier.md).

## Phase II — Research narrative (13–30)

### 13. The exact target and the counted resource

- **Question:** What does it mean to prepare a fixed-charge maximally entangled state under a hard transmission cap?
- **Understanding target:** Specify the target rank $R$, fixed total $K$, output B charge $j$, squared fidelity $F$, and the number $q$ of physical-qubit transfers.
- **Dependencies and connection:** 1–10; separates target quality, excitation budget, and communication cost from local mode width.
- **Sources:** [Model](../science/01-model.md); [consequences](../science/04-consequences.md).

### 14. Why ordinary entanglement rank is not enough

- **Question:** How can two states of the same total Schmidt rank have different prospects for communication under excitation conservation?
- **Understanding target:** Decompose a fixed-total-charge vector into local charge sectors and assign each sector a Schmidt rank $r_j$.
- **Dependencies and connection:** 3–4, 7, 13; introduces the project-specific state variable rather than merely total rank.
- **Sources:** [Bridge, section 1](bridge.md); [rank frontier](../science/02-rank-frontier.md).

### 15. The vacuum boundary condition

- **Question:** Why cannot the extreme B-charge sectors hold large entanglement rank?
- **Understanding target:** Show that each extreme has at most one Schmidt term because one party's vacuum is nondegenerate, even with many physical qubits.
- **Dependencies and connection:** 4, 14; identifies the physical bottleneck that ordinary rank growth misses.
- **Sources:** [Rank frontier](../science/02-rank-frontier.md).

### 16. One A-to-B message

- **Question:** Into which charge sectors can the zero and one occupations of a transmitted qubit contribute?
- **Understanding target:** Decompose its two contributions and prove the rank ceiling by summing the previous ranks from sectors $j$ and $j-1$.
- **Dependencies and connection:** 11, 14–15; obtains the upward bidiagonal rank update.
- **Sources:** [Rank frontier](../science/02-rank-frontier.md); [bridge, section 2](bridge.md).

### 17. One B-to-A message

- **Question:** Which indices switch when communication reverses direction?
- **Understanding target:** Derive the corresponding ceiling from previous sectors $j$ and $j+1$ and identify its transpose relation.
- **Dependencies and connection:** 16; isolates the new direction of growth rather than treating a return as a classical acknowledgement.
- **Sources:** [Rank frontier](../science/02-rank-frontier.md).

### 18. Adaptive classical control

- **Question:** Can selecting the next direction of communication using an earlier measured outcome beat every rank bound?
- **Understanding target:** Follow a fixed classical transcript; apply the appropriate transfer update to each branch, and average fidelity over outcomes.
- **Dependencies and connection:** 8–10, 16–17; extends the deterministic direction analysis to adaptive charge-preserving protocols with a hard cap.
- **Sources:** [Model](../science/01-model.md); [rank frontier](../science/02-rank-frontier.md).

### 19. Two excitations: a single interior sector

- **Question:** Why does the interior rank grow only additively, not multiplicatively, when $K=2$?
- **Understanding target:** Track the single interior rank and the two unit-capped boundary ranks; explain why one extra transfer contributes at most one to interior rank.
- **Dependencies and connection:** 15–18; establishes the linear side of the particle-number transition.
- **Sources:** [Rank frontier](../science/02-rank-frontier.md); [consequences](../science/04-consequences.md).

### 20. The one-direction receiver weight

- **Question:** How much information can reside in $q$ physical carriers if their total occupation is known?
- **Understanding target:** Count the binomial-dimensional sector at fixed transmitted charge, including the constraints imposed by the receiver's initial and final local charge.
- **Dependencies and connection:** 4, 13, 16; provides the directional one-way communication benchmark.
- **Sources:** [Rank frontier](../science/02-rank-frontier.md); [constructions](../science/03-constructions.md).

### 21. One-way construction and the two-excitation match

- **Question:** How is the one-way carrier sector actually used to distribute entanglement?
- **Understanding target:** Encode orthogonal Schmidt labels in fixed-weight transmitted configurations, send the physical carriers, and decode within receiver charge sectors.
- **Dependencies and connection:** 6–7, 19–20; shows the linear law at two excitations is not merely a loose converse.
- **Sources:** [Constructions](../science/03-constructions.md).

### 22. The interior transfer matrices

- **Question:** What remains of the recurrence when the two vacuum boundary ranks are set aside?
- **Understanding target:** Express the interior updates through $L=I+S$ and its transpose, and account for the bounded contribution originating at an extreme.
- **Dependencies and connection:** 12, 15–17; turns the communication problem into a controlled vector recurrence.
- **Sources:** [Rank frontier](../science/02-rank-frontier.md).

### 23. The induced norm and its exact growth constant

- **Question:** Why does the constant depend on the number of allowed interior charges rather than the number of physical modes?
- **Understanding target:** Relate the largest singular value of the bidiagonal transfer matrix to the eigenvalues of its tridiagonal Gram matrix, giving $\mu_K=2\cos(\pi/(2K-1))$.
- **Dependencies and connection:** 12, 22; derives the central growth constant without fitting numerics.
- **Sources:** Anchor §1.1.3; [rank frontier](../science/02-rank-frontier.md).

### 24. Converse for arbitrary direction strings

- **Question:** How can the same exponential rank ceiling hold even if the directions alternate irregularly?
- **Understanding target:** Use identical norms of the two transpose matrices and sum the bounded boundary contributions; translate the result through fidelity to a lower bound on $q$.
- **Dependencies and connection:** 10, 18, 22–23; establishes an all-allowed-protocol communication converse for fixed $K\geq3$.
- **Sources:** [Rank frontier](../science/02-rank-frontier.md).

### 25. Counting strictly interior charge paths

- **Question:** What is the combinatorial meaning of alternating (L) and (L^T)?
- **Understanding target:** Interpret matrix multiplication as counting histories of carrier occupations with allowed successive B charges; require the paths to return to the chosen interior target charge.
- **Dependencies and connection:** 16–17, 22; builds the set of labels that might realize the matching rank.
- **Sources:** [Constructions](../science/03-constructions.md); [bridge, section 3](bridge.md).

### 26. Why the returning path count grows at the same rate

- **Question:** Why does the largest eigenvalue contribute to the count at every fixed interior start and end charge?
- **Understanding target:** Use a positive eigenvector of the alternating Gram matrix and its nonnegative eigenvalues to bound the return count, identifying exponential growth with base $\mu_K$ per transfer.
- **Dependencies and connection:** 23, 25; makes the path-count lower construction match the converse exponent.
- **Sources:** [Constructions](../science/03-constructions.md); [rank frontier](../science/02-rank-frontier.md).

### 27. Turning a classical path tree into a coherent state

- **Question:** How can a finite set of selected paths become a superposition with equal terminal amplitudes, without samplings or postselection?
- **Understanding target:** Choose local branch amplitudes proportional to square roots of descendant-path counts, so every selected terminal history receives equal amplitude.
- **Dependencies and connection:** 6, 25–26; transforms the combinatorial multiplicity into a deterministic quantum construction.
- **Sources:** [Constructions](../science/03-constructions.md).

### 28. Orthogonal prefixes, spectator excitations, and clean carriers

- **Question:** Where is the path label stored when the sender or receiver changes charge?
- **Understanding target:** Describe the one-hot prefix label and spectator occupations, check charge number at each transfer, and explain why restricting paths to the interior guarantees storage on both sides.
- **Dependencies and connection:** 4–6, 25–27; addresses the principal constructive objection of hidden neutral memory or an extra excitation.
- **Sources:** [Constructions](../science/03-constructions.md); [bridge, section 3](bridge.md).

### 29. The exponential interaction separation and finite examples

- **Question:** What changes physically when the total charge rises from two to three, and how can we optimize a finite schedule at larger inventories?
- **Understanding target:** Explain why the three-excitation interior has two accessible charges and golden-ratio growth, why additional fixed excitations change the growth base, and why the best one-way rank is limited by a fixed-weight carrier sector. Explain the exact three-excitation Lucas law and distinguish it from merely alternating interior histories. Derive the sorted rank bound by intersecting a set with its translate. Trace a schedule attaining it at one requested charge, including how reflection changes the initial split and every direction.
- **Dependencies and connection:** 19–28; synthesizes the linear/logarithmic transition and directionality comparison; checks representative finite cases against the theory.
- **Sources:** [Consequences](../science/04-consequences.md); [exact rank law](../science/02-rank-frontier.md#exact-finite-result-for-three-excitations), [finite optimization](../science/05-exact-optimum.md), [bridge, section 5](bridge.md) and [verification](../verification/README.md).

### 30. Scope, communication accounting, and scientific synthesis

- **Question:** Which assumptions are essential to the new law, and which stronger claims would require different analysis?
- **Understanding target:** Explain the entire result from physical carrier to sector ranks, converse, and constructive rate; identify the significance of unique vacuum, branchwise conservation, no pre-shared entanglement, hard-cap counted transmissions, and separate local resource budgets. Distinguish a communication theorem from a time, width, gate-optimality, or hardware-advantage theorem.
- **Dependencies and connection:** 13–29; final synthesis of the physical mechanism and its meaningful boundaries.
- **Sources:** [Model](../science/01-model.md); [rank frontier](../science/02-rank-frontier.md); [constructions](../science/03-constructions.md); [consequences](../science/04-consequences.md); [project overview](../README.md).

[Educational bridge](bridge.md) · [Learning route](README.md) · [Project overview](../README.md)
