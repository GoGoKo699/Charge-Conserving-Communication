# Verification

Run from the repository root with Python 3.8 or later:

```bash
python verification/verify.py
python verification/optimum.py
```

Both scripts use only the Python standard library. Run them with assertions enabled. The first executes exact integer and rational checks, except for the explicitly numerical trigonometric eigenvector checks.

| Check | What is tested |
|---|---|
| Rank propagation | The capped charge-sector recurrence and explicit prefix-history counts agree on every tested initial charge and direction schedule for $K=2,3,4,5$ and up to seven transmissions. |
| Independent exhaustive search | For smaller cases, the script lists every allowed unpruned path ending at a specified charge and exhaustively selects compatible subsets, enforcing at most one distinct prefix at each vacuum boundary and time. This does not use the greedy recurrence. |
| Coherent prefix labels | Exact rational branching weights normalize and reproduce nonuniform leaf probabilities. The abstract sender and receiver basis maps are checked for orthogonality and occupation-number balance, including paths that reach vacuum. |
| One direction | The recurrence matches the binomial dimension of the transmitted occupation sector for all tested initial and final charges and one-way schedules. |
| Two excitations | Maximization over initial charge and both directions reproduces the exact rank frontier through twenty transmissions. |
| Interior growth | The matrix $L^TL$, where $L$ is the lower bidiagonal matrix of ones on its diagonal and immediate subdiagonal, has the proposed eigenvectors and eigenvalues in floating-point checks. Integer diagonal entries of powers of $L^TL$ agree with the spectral formula and the Perron lower and upper bounds. |
| Worked example | For $K=3$ the exact finite central-sector ranks through twelve transmissions are recovered by explicit rank-profile search and compared with the exact Lucas law. The rank-twelve target has one-way costs twelve and six in the two respective directions, and interactive exact cost six. |

A successful run of the first script ends with `All finite verification checks passed.` These are finite computational checks of recurrences, arithmetic, label maps and the stated small examples. They do **not** establish a converse over all quantum operations, the existence of sectorwise unitary extensions, asymptotic optimality, noise tolerance or hardware performance. Those claims require the analytical arguments and scope conditions in the scientific account.

The prefix labels are not additional neutral coherent registers in this model: they represent orthogonal physical occupation patterns at the specified local charge. The script checks their abstract charge and orthogonality constraints, not a decomposition into a particular hardware gate set.

## Exact finite optimization

[optimum.py](optimum.py) compares the [sorted sums recurrence and proposed schedules](../science/05-exact-optimum.md) with direct charge-by-charge propagation using `rank_vector` from [verify.py](verify.py). The enumeration chooses no words based on the proposed rule.

- For $K=3,\ldots,8$ and $q=0,\ldots,11$, all 159,705 choices of inventory, budget, initial charge and direction word are tested. The script sorts the actual vector including endpoints, checks every prefix bound and the total mass ceiling, then compares the maximum at each interior charge with $U_1(q)$.
- For $K=3,\ldots,16$ and $q=0,\ldots,41$, 9,996 schedule tests check every interior target with both alternating orientations. These can repeat a word if there is no alternating part. For right-side targets the script reflects the starting charge and every direction and checks the original target coordinate.
- Without spatial cutoffs or vacuum caps the Pascal bound gives 20 at $K=3,q=6$, above the attainable 17. At $K=6,q=8,j=1$ taking seven forward sends then one reverse from initial charge zero gives 28. Starting at five and reversing all eight times gives 70.

The second script ends with `Controls passed (20 vs 17, 28 vs 70).` The enumeration checks the optimization independently of the proposed schedule, while relying on the original vector update. The first script separately tests that update against explicit histories.

## Charge window

[Proof](../science/charge-window.md) · [Script](check_charge_window.py)

Compares the integer optimum at 1,600 transfers to two dual series. The tolerance is a finite example, with no asserted rate of convergence.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_charge_window.py
```

Expected output follows.

```text
0.5 0.02842 0.03605
1.0 0.71597 0.73
2.0 0.99926 0.99933
```
