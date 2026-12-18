# Coherent charge-history constructions

The task is to prepare a pure bipartite target of total excitation number $K$ using a chosen sequence of physical occupancy-qubit transmissions. All local operations conserve excitation number. Initially each side has a definite charge, the joint state is a product, and additional local modes are vacant. No pre-shared entanglement or charge-neutral coherent register is supplied.

## 1. Coherent history tree

Fix an initial B charge $b$ and a word of $q$ directions. At each step a history records the previous charge and the occupation $u$ of the transmitted carrier. If the direction is $s=+1$ from A to B or $s=-1$ from B to A, then

```math
j'=j+su,\qquad u\in\{0,1\}.
```

Only children with $0\leq j'\leq K$ are valid. A move with $u=1$ is allowed only if the sender has at least one excitation.

Construct a tree as follows:

1. Begin with a single empty prefix at charge $b$.
2. Extend every retained prefix by every valid occupation bit.
3. At each of the two endpoint sectors $j'=0,K$, retain at most one of the children that arrive there; retain all children in interior sectors.
4. Repeat for all $q$ transmissions.

At an endpoint only one prefix can be encoded because one side is in its vacuum. Which child is retained has no effect on the number of children available at later steps: valid extensions depend only on charge. The counts at each step are exactly the capped recurrence of [the finite rank frontier](02-rank-frontier.md#3-exact-finite-frontier).

Choose any subset of the terminal histories. The histories can have different final charges. Delete every prefix with no selected descendant, proceeding backwards through the tree. Associate each selected terminal history $h$ with a nonnegative squared amplitude $w_h$, normalized to sum to one. Prefix $p$ has mass

```math
m(p)=\sum_{h\,\text{descends from}\,p}w_h.
```

On a prefix with nonzero mass, branch to a selected child $pu$ with amplitude $\sqrt{m(pu)/m(p)}$. The product of the branching factors along the root-to-leaf path is $\sqrt{w_h}$. Pruning earlier dead prefixes does not invalidate any charge condition and preserves the endpoint constraint.

## 2. Store a label without a neutral quantum memory

Use ordinary occupancy-qubit modes at each processor. For a retained prefix $p$ at local charge $n>0$, let $|p;n\rangle$ denote a state with a single excitation in a label rail assigned to that prefix, and $n-1$ excitations in a fixed pattern of distinct spectator rails. Different prefixes in the same positive-charge sector are orthogonal. Distinct charges are orthogonal automatically.

For charge $n=0$ there is precisely one mode state, the vacuum. At any given step there is at most one surviving history at either endpoint, so no two distinct labels need to be stored in that vacuum. The other side still has its ordinary positive-charge prefix label. The label rail is part of the $K$ counted excitations, not an extra coherent internal state.

The state immediately after step $t$ is intended to be a coherent sum over retained prefixes,

```math
|\Psi_t\rangle=\sum_p\sqrt{m(p)}\,
|p;K-j(p)\rangle_A|p;j(p)\rangle_B.
```

The initial product state is the single empty-prefix term, which needs no entangled resource.

## 3. Sender and receiver isometries

Suppose A sends to B. Append one vacuum carrier to A. For a prefix $p$ with sender charge $n=K-j(p)$, A performs the local map

```math
|p;n\rangle|0\rangle_c
\longmapsto
\sum_{u:\,pu\,\text{selected}}
\sqrt{\frac{m(pu)}{m(p)}}\,
|pu;n-u\rangle|u\rangle_c .
```

Terms with a zero mass are omitted. The total charge on A plus the carrier is still $n$. Distinct inputs in one charge sector have orthogonal outputs: if the remaining sender charge is positive they carry distinct child labels, while a sender vacuum can occur for at most one retained child at that step. Orthogonality of the transmitted occupation also separates different $u$. The coefficients give unit norm. The map is therefore an isometry on the populated input subspace of each charge sector, and it extends to a unitary there by completing orthonormal bases. The whole extension is charge conserving.

After transmission, B has prefix $p$ and carrier occupation $u$. Its map on the allowed inputs is

$$
|p;j\rangle|u\rangle_c
\longmapsto
|pu;j+u\rangle|0\rangle_c.
$$

The total B charge is $j+u$ before and after this map. Distinct allowed input pairs in the same receiving charge sector are orthogonal, including those that began with B vacuum: uniqueness of the preceding boundary prefix is essential here. Distinct children at the final positive charge are orthogonal; if the receiving charge is zero, the boundary has retained at most one child. Thus this is again a sectorwise isometry extensible to a charge-conserving unitary.

Both sides now hold the same child label at the appropriate charges. The carrier is reset to vacuum as a local mode of the receiver. A subsequent transfer may use this carrier again in the reverse direction. No automatic physical return is assumed: if hardware requires a return flight, that flight must be counted explicitly. The B-to-A step is the same construction with roles exchanged.

Induction starting at the empty prefix proves the displayed state $|\Psi_t\rangle$ after each step. At the leaf level the normalized amplitudes are exactly $\sqrt{w_h}$. There are no measured outcomes or selected stochastic signs in this coherent protocol; every run completes the preparation deterministically.

## 4. Attain the arbitrary Schmidt-weight frontier

For a prescribed target, sort its positive squared Schmidt coefficients $\lambda_{j,i}$ within each sector. Select $\min(C_j,r_j^{\mathrm{target}})$ histories terminating in sector $j$, and assign them one-to-one to the largest coefficients in that sector. Normalize the selected coefficients by their total weight $W$. Use these as leaf weights $w_h$ in the tree.

For each charge, the output prefix labels are orthonormal on either side. Unitary changes of basis independently within each local fixed-charge sector map them to the corresponding target Schmidt vectors with the output data modes in their desired form and every other mode vacuum. This is possible with enough occupancy modes: both old and new orthonormal sets live in the same charge block, so a block unitary maps one set onto the other. The contraction onto target is then

$$
\langle\Psi_{\mathrm{target}}|\Psi_{\mathrm{out}}\rangle
=\sum_{\text{selected }(j,i)}
\frac{\lambda_{j,i}}{\sqrt W}=\sqrt W .
$$

Hence squared fidelity is $W$, exactly the converse bound. Complex Schmidt phases are absorbed into the target Schmidt vectors, so no assumption about a real target is required.

For a maximally entangled target with fixed local charge and rank $R$, choosing any $R$ appropriate histories gives uniform amplitudes and exact preparation. If fewer than $R$ are available, choose all available labels to achieve the exact rank-fraction fidelity. For example, $K=3$ has interior B charges 1 and 2; with $b=1$, an A-to-B step followed by B-to-A has two interior returning histories (occupation words $00$ and $11$). Their coherent equal-weight superposition yields rank two while returning local charges 2 for A and 1 for B. With more alternating rounds the returning-history count is the diagonal entry of the matrix power computed in [the interaction proof](02-rank-frontier.md#5-interaction-law-for-three-or-more-excitations).

## 5. One-way and two-particle constructions

A direct one-way construction for an interior sector $j$ starts B in charge $b\leq j$. Let $w=j-b$. Choose up to $\binom{q}{w}$ distinct binary words of weight $w$ in the train of $q$ outgoing occupancy qubits. A retains charge $K-j\geq1$, allowing a corresponding one-hot local label. A prepares a coherent superposition correlating that label with the selected train words within its fixed local total charge $K-b$. Sending all $q$ qubits leaves B with charge $j$. A local unitary on B maps each orthogonal train word with its initial charge state into the appropriate orthogonal B label, vacating unnecessary modes. The initial preparation and final decoding are within definite-charge sectors, so the possibility follows from a charge-preserving unitary taking one normalized vector or orthonormal set to another.

When $K=2$ and $j=1$, take $b=0$, $w=1$, and let $q$ outgoing modes provide the one-hot labels at B. The other single excitation remains in A's label modes. This realizes every rank at most $q$ with no returning messages. Comparing this direct method with the alternating-history protocol makes the resource distinction visible: with only two total excitations, a transfer that moves a label excitation can empty one side, removing the ability to store multiple histories there. A third excitation permits both sides to retain labels while the carrier occupation branches coherently.

## 6. Local resources and a constructive implementation

For a preparation using $D$ terminal Schmidt terms, after deleting dead prefixes at every step there are at most $D$ active labels. One-hot registers need at most a constant multiple of $D$ local occupancy modes to store old and new prefix labels, reusable between steps. In addition each side needs at most $K-1$ spectator modes and a carrier slot. Thus the abstract charge-history implementation, before the final conversion to the prescribed target register, uses $O(D+K)$ local occupancy modes per side and exactly $K$ total excitations. A physical target register may require additional vacant modes; it is counted separately, and the communication theorem does not minimize that width.

The isometry above is an operational specification using arbitrary charge-preserving local controls. It also admits a simple implementation by label Givens rotations and controlled exchanges when fully connected local continuously adjustable occupation-preserving two-qubit gates are available:

- For each occupied sender label with two positive-charge children, allocate distinct label rails for the two children and rotate the single label excitation with the prescribed branching amplitude. Then condition on the occupied child-one label to exchange the last occupied spectator rail with the vacuum carrier. Its spectator count falls by one.
- For each positive-charge receiver prefix, condition on the occupied carrier to change the old label to its child-one label. Then condition on that new label to exchange the carrier occupation into the next available spectator rail. The carrier is vacuum afterwards. A child-zero uses an unchanged or relabelled old rail.
- A zero-charge boundary needs special routing, but at most one retained prefix per endpoint is involved. If the sending party has one excitation and sends it, rotate or swap its label excitation directly into the carrier before other carrier-populating operations; those other operations are label-controlled. If the receiving party starts in vacuum and the carrier is occupied, clear all positive-charge receiver branches first, then exchange the remaining carrier occupation into the incoming label rail. In each case the special branch is unique.

Unchosen child amplitudes can be set to zero. The two register banks can be reused after the old labels vacate; the proof of sectorwise orthogonality applies without reliance on this particular arrangement. There are $O(D)$ relevant label rotations or controlled exchanges per transmission, hence $O(Dq)$ such local elementary operations before the target conversion. Local phase corrections can be absorbed into label rotations. This count is not a local depth, routing, fault-tolerance or arbitrary target synthesis optimum.

For ideal all-to-all local gates, a controlled exchange rotation may be synthesized using ordinary occupation-preserving exchange rotations and diagonal two-qubit phases. To see the control, let $R_{ab}(\theta)$ act by the real rotation of angle $\theta$ on the single-occupation subspace of rails $a,b$, and act as identity on $00,11$. A controlled phase on the control rail $c$ and rail $a$ conjugates $R_{ab}(\theta)$ to its inverse when $c$ is occupied. The product

```math
R_{ab}(\theta)\,CZ_{ca}\,R_{ab}(-\theta)\,CZ_{ca}
```

therefore gives identity when the control is vacant and $R_{ab}(2\theta)$ when it is occupied, up to the stated chosen rotation convention. At a swap angle the potential sign of the exchange can be adjusted by a charge-diagonal phase; the action on doubly occupied or vacant rail pairs remains consistent. These operations preserve excitation on every local branch. Arbitrary target-state basis conversion may require more local gates; no claim of efficient synthesis for an arbitrary supplied basis follows.

The communication gain is consequently a statement about how many physical charge-bearing qubits must cross a bipartition, under the stated excitation budget. It is not a claim that the local processors become exponentially smaller, faster or less error-prone, and it cannot be interpreted with a free carrier-degeneracy resource.
