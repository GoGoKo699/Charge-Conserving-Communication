# Verification

Run from the repository root with Python 3.8 or later:

```bash
python verification/verify.py
```

The script uses only the Python standard library. It executes exact integer and rational checks, except for the explicitly numerical trigonometric eigenvector checks.

| Check | What is tested |
|---|---|
| Rank propagation | The capped charge-sector recurrence and explicit prefix-history counts agree on every tested initial charge and direction schedule for $K=2,3,4,5$ and up to seven transmissions. |
| Independent exhaustive search | For smaller cases, the script lists every allowed unpruned path ending at a specified charge and exhaustively selects compatible subsets, enforcing at most one distinct prefix at each vacuum boundary and time. This does not use the greedy recurrence. |
| Coherent prefix labels | Exact rational branching weights normalize and reproduce nonuniform leaf probabilities. The abstract sender and receiver basis maps are checked for orthogonality and occupation-number balance, including paths that reach vacuum. |
| One direction | The recurrence matches the binomial dimension of the transmitted occupation sector for all tested initial and final charges and one-way schedules. |
| Two excitations | Maximization over initial charge and both directions reproduces the exact rank frontier through twenty transmissions. |
| Interior growth | The matrix $L^TL$, where $L$ is the lower bidiagonal matrix of ones on its diagonal and immediate subdiagonal, has the proposed eigenvectors and eigenvalues in floating-point checks. Integer diagonal entries of powers of $L^TL$ agree with the spectral formula and the Perron lower and upper bounds. |
| Worked example | For $K=3$ the exact finite central-sector ranks through twelve transmissions are recovered by explicit rank-profile search and compared with the exact Lucas law. The rank-twelve target has one-way costs twelve and six in the two respective directions, and interactive exact cost six. |

A successful run ends with `All finite verification checks passed.` These are finite computational checks of recurrences, arithmetic, label maps and the stated small examples. They do **not** establish a converse over all quantum operations, the existence of sectorwise unitary extensions, asymptotic optimality, noise tolerance or hardware performance. Those claims require the analytical arguments and scope conditions in the scientific account.

The prefix labels are not additional neutral coherent registers in this model: they represent orthogonal physical occupation patterns at the specified local charge. The script checks their abstract charge and orthogonality constraints, not a decomposition into a particular hardware gate set.
