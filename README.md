# Charge-Conserving Communication

**Can two processors distribute entanglement efficiently by communicating back and forth with a fixed supply of excitations?** For physical occupancy-qubit carriers, the answer changes sharply between two and three total excitations.

A physical qubit crossing the cut carries zero or one excitation. There is no other coherent channel, charge reservoir or pre-shared entanglement. For a maximally entangled target of Schmidt rank $R$ within an interior fixed local-charge sector and fixed squared-fidelity error $0\leq\varepsilon\lt1$, optimal interactive communication is:

| Total excitations | Physical qubit transmissions |
|---|---|
| Two | $\Theta(R)$ |
| Three | $\log_\varphi R+O_\varepsilon(1)$ |
| Fixed $K\geq3$ | $\log_{\mu_K}R+O_{K,\varepsilon}(1)$ |

```math
\mu_K=2\cos\frac{\pi}{2K-1},\qquad \varphi=\mu_3=\frac{1+\sqrt5}{2}.
```

**One additional excitation changes linear communication into logarithmic communication.** With three total excitations the exact maximum rank in either interior sector after $q\geq2$ transmissions is $L_q-1$, where $L_q$ is the Lucas sequence ($L_0=2,L_1=1$).

The finite rank recurrence adds neighboring charge-sector Schmidt ranks when a carrier crosses the cut, but caps the vacuum boundaries at one. It gives an exact fidelity characterization for any direction schedule. Coherently labelled charge histories attain the capacities. By contrast, one-way A-to-B communication with final B charge $j$ requires a power-law $\Theta(R^{1/j})$ number of transmissions.

**Which direction schedule is best at a given budget?** For every $K\ge3$ and freely chosen initial allocation, the [exact finite optimum](science/05-exact-optimum.md) is the same for each requested interior charge. A recurrence on sums of the largest ranks computes it in $O(Kq)$ additions. The proof gives a schedule for the chosen charge. At $K=3$ and $q=6$ the optimum is 17, even though unrestricted Pascal growth would predict 20.

## Read the science

| Question | Scientific account |
|---|---|
| What is the task and what is counted? | [Model and claims](science/01-model.md) |
| How are the finite and asymptotic limits proved? | [Rank frontier](science/02-rank-frontier.md) |
| How are the ranks attained by conserving operations? | [Coherent constructions](science/03-constructions.md) |
| What changes between one-way and interactive communication? | [Consequences](science/04-consequences.md) |
| How do I optimize the schedule for a single sector? | [Exact finite optimum](science/05-exact-optimum.md) |
| What comes from earlier work? | [Related work](references/README.md) and [bibliography](references/bibliography.bib) |

## Learn the project

The educational anchor is John Watrous, *The Theory of Quantum Information* (2018). Follow the [educational bridge](learning/bridge.md), the [30-milestone map](learning/milestones.md) and [learning route](learning/README.md). The [LLM reading guide](llms.txt) maps scientific questions to authoritative files.

## Reproduce the finite checks

```bash
python3 verification/verify.py
python3 verification/optimum.py
```

The standard-library suite checks small direction schedules, weighted history realizations, one-way binomial ranks and the matrix growth laws, plus the new schedule formula. See [verification](verification/README.md). General claims rest on the analytical proofs, not finite enumeration.

## Scope

All coherent degrees of freedom are occupancy qubits; vacuum has dimension one. Local operations conserve excitation number in every branch. Every physical transmission counts even when the carrier is vacuum, including reverse transmissions. All trials count; the cap is per branch, not an expected count. No initially shared entanglement, supplied charge reservoir or neutral coherent memory is available. Fixed total charge, target local charge and error precede the large-rank limit. Local width, gates and timing are separate resources.

## How many excitations remove the communication penalty?

With q transfers and K excitations, the optimal interior rank recovers the unrestricted central binomial benchmark precisely when K grows faster than √q, with an explicit limiting fraction at K proportional to √q.

[Proof and scope](science/charge-window.md) · [Reproduce the calculation](verification/README.md#charge-window)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
