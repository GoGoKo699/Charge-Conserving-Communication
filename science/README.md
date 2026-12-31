# Scientific account

[Model and claims](01-model.md) defines the physical resources and target. The [rank frontier](02-rank-frontier.md) gives the exact capacity recurrence and converse for all adaptive classical protocols. [Coherent constructions](03-constructions.md) gives the matching sector-preserving isometries. [Consequences](04-consequences.md) interprets the one-way and interactive frontiers and the transition at three excitations. For a target in one interior sector, the [exact finite optimum](05-exact-optimum.md) computes the largest rank over all initial charges and schedules. Its proof first bounds the sums of the largest ranks, then constructs a word attaining the singleton bound at the requested charge. See [related work](../references/README.md) and [finite checks](../verification/README.md).

## How many excitations remove the communication penalty?

With q transfers and K excitations, the optimal interior rank recovers the unrestricted central binomial benchmark precisely when K grows faster than √q, with an explicit limiting fraction at K proportional to √q. [Proof](charge-window.md) · [Calculation](../verification/check_charge_window.py)
