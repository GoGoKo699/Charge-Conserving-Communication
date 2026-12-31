# Learning route

**Question:** How can an extra conserved excitation make two-way entanglement distribution exponentially more communication-efficient?

This route develops the mathematical and physical ideas needed to answer the question. It starts with tensor-product states, local charge, and Schmidt rank, then builds the communication converse, coherent path construction, asymptotic rate and exact schedule optimization.

## Reading route

1. [Educational anchor and notation bridge](bridge.md) — one textbook and the missing steps from standard entanglement theory to this project.
2. [Thirty milestones](milestones.md) — a dependency-ordered map of the preliminaries and the research narrative.
3. [Scientific model](../science/01-model.md) — the precise task and resource assumptions.
4. [Rank frontier](../science/02-rank-frontier.md) — converse and finite communication bounds.
5. [Constructions](../science/03-constructions.md) — how coherent charge paths become entanglement.
6. [Consequences](../science/04-consequences.md) — the two-versus-three excitation transition and its scope.
7. [Exact finite optimum](../science/05-exact-optimum.md) — how a single feasible direction schedule can attain the bound for a chosen interior sector.
8. [Verification](../verification/README.md) — finite checks and their relation to the analytical results.

The milestone map records shared scientific understanding targets, not a personal assessment or completion log. The textbook supplies background; the charge-constrained communication law and its constructive proof belong to the scientific account.

[Project overview](../README.md)

## How many excitations remove the communication penalty?

Why does a capped vacuum sector lead to reflection at one end of the recurrence and absorption at the other?

[Starting result](../science/05-exact-optimum.md) · [Solution](../science/charge-window.md) · [Finite example](../verification/check_charge_window.py)
