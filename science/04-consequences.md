# Consequences and resource interpretation

[Home](../README.md) · [Model](01-model.md) · [Rank frontier](02-rank-frontier.md) · [Constructions](03-constructions.md)

## Direction matters

An A-to-B protocol with no reverse transmissions, initial B charge $b$, and final B charge $j$ sends a register in its sector of weight $w$, where $w=j-b$. The carrier sector has dimension $\binom{q}{w}$. In an interior target sector the optimum over initial allocations is thus

```math
M_{A\to B}(q,j)=\max_{0\leq w\leq j}\binom{q}{w}.
```

For fixed $j$ and large $q$ this grows as $q^j/j!$. The one-way cost at fixed error is $\Theta(R^{1/j})$; reversing direction replaces $j$ by $K-j$. Even the better one-way direction has a power-law cost, whereas for fixed $K\geq3$ interaction gives logarithmic communication.

For $K=3$, $j=1$, the directions separately have linear and square-root cost; the interactive rate is logarithmic with base $\varphi=2\cos(\pi/5)$. With two excitations there is one interior sector; one-way transmission of one excitation encoded over $R$ physical modes is already optimal for exact rank $R\geq2$. The advantage is not obtained by allowing wider messages or more supplied charges in the interactive case.

## Why the additional excitation matters

An interior sector lets each processor retain an orthogonal prefix label in the position of a particle. With two excitations there is only one interior sector: changing the local charge split must visit a vacuum boundary, where one side loses its local degeneracy. With three excitations there are two interior sectors $j=1,2$. Opposite-direction transfers can branch between them without either side becoming vacuum. Allowed histories accumulate exponentially many orthogonal correlations while conserving exactly the same total charge.

For larger fixed $K$, the interior charge space is a path of $K-1$ vertices. The norm of the one-direction addition matrix gives the rate. The base $\mu_K$ increases toward the unrestricted value 2. This compares exponents for fixed $K$, not a bound uniform in a regime where $K$ grows; constants depend on charge budget.

## A small exact example

For three excitations the maximum central rank across initial allocations and direction words at $q=0,1,2,3,4,5,6$ is respectively $1,1,2,3,6,10,17$. These values follow from the finite Lucas law and are reproduced by the [verification suite](../verification/README.md). For rank 12 and B charge one, exact communication costs six interactively, twelve A-to-B, and six B-to-A. Interaction need not strictly improve on the better one-way direction at every small rank. Alternating interior paths provide the asymptotic attaining family; the full capped recurrence handles endpoints and other schedules.

## Costs not optimized

The construction stores labels in occupied modes with spectator excitations. At most $R$ selected prefixes are active per level for a target of rank $R$. Local modes, plus spectator and carrier modes, and local coherent rotations and controlled transfers implement the abstract sector isometries. These local resources can be much larger than the logarithmic number of transmissions; the law does not assert small local width, low depth or hardware advantage.

Providing neutral coherent degrees, a charge reservoir or shared entanglement changes the model. Requiring carrier hardware to return to its original owner or limiting local couplings can increase costs. None of these is covered by the fixed-charge communication theorem.
