#!/usr/bin/env python3
"""Finite, independent checks of the charge-sector rank and history laws.

Uses only the Python standard library.  No numerical eigensolver or optimizer
is used.  The tests support, but do not replace, the analytical proofs.
"""
from fractions import Fraction
from itertools import product
from math import comb, cos, isclose, pi, sin, sqrt


def initial(K, b):
    return tuple(int(j == b) for j in range(K + 1))


def rank_step(r, direction):
    """Capped charge-sector propagation, +1 means A sends to B."""
    K = len(r) - 1
    out = [r[j] + (r[j - direction] if 0 <= j - direction <= K else 0)
           for j in range(K + 1)]
    out[0], out[K] = min(1, out[0]), min(1, out[K])
    return tuple(out)


def rank_vector(K, b, directions):
    r = initial(K, b)
    for direction in directions:
        r = rank_step(r, direction)
    return r


def greedy_prefixes(K, b, directions):
    """Build admissible prefix labels, retaining one at each vacuum boundary.

    Explicitly processes histories, rather than numerical matrix ranks.
    Every surviving prefix has current charge in [0,K].
    """
    paths = {((), b)}
    for direction in directions:
        children = sorted((p + (bit,), j + direction * bit)
                          for p, j in paths for bit in (0, 1)
                          if 0 <= j + direction * bit <= K)
        paths, seen_boundary = set(), set()
        for p, j in children:
            if j in (0, K):
                if j in seen_boundary:
                    continue
                seen_boundary.add(j)
            paths.add((p, j))
    return paths


def all_paths(K, b, directions, target):
    paths = []
    for p in product((0, 1), repeat=len(directions)):
        j = b
        for a, bit in zip(directions, p):
            j += a * bit
            if not 0 <= j <= K:
                break
        else:
            if j == target:
                paths.append(p)
    return paths


def boundary_keys(K, b, directions, path):
    """Each (time, charge) boundary may have only one distinct prefix."""
    j = b
    keys = []
    for t, (a, bit) in enumerate(zip(directions, path), 1):
        j += a * bit
        if j in (0, K):
            keys.append(((t, j), path[:t]))
    return keys


def brute_max_compatible(K, b, directions, target):
    """Exhaustively choose/reject leaves subject to *all* time-boundary caps.

    Unlike rank_step or greedy_prefixes, this method first lists every path
    without pruning and then solves a small subset problem at the terminal
    charge.  It independently checks that greedy intermediate pruning does
    not lose optimal terminal multiplicity.
    """
    paths = all_paths(K, b, directions, target)
    keys = [boundary_keys(K, b, directions, p) for p in paths]

    best = 0

    def search(i, used, count):
        nonlocal best
        if count + len(paths) - i <= best:
            return
        if i == len(paths):
            best = max(best, count)
            return
        if all(key not in used or used[key] == pref for key, pref in keys[i]):
            new = used.copy()
            new.update(keys[i])
            search(i + 1, new, count + 1)
        search(i + 1, used, count)

    search(0, {}, 0)
    return best


def best_vectors(K, qmax):
    """Deduplicate exact finite rank profiles; retain all possible initial b."""
    states = {initial(K, b) for b in range(K + 1)}
    out = [tuple(max(r[j] for r in states) for j in range(K + 1))]
    for _ in range(qmax):
        states = {rank_step(r, a) for r in states for a in (-1, 1)}
        out.append(tuple(max(r[j] for r in states) for j in range(K + 1)))
    return out


def prefix_charge(K, b, directions, p):
    j = b + sum(a * bit for a, bit in zip(directions, p))
    assert 0 <= j <= K
    return j


def label(charge, prefix):
    """Abstract local one-hot label with spectator charges; vacuum unique."""
    return (charge, None if charge == 0 else prefix)


def check_prefix_isometries(K, b, directions, leaves):
    """Check local orthogonality/charge of the abstract coherent maps.

    leaves is a dict {full history: exact squared amplitude}. The check
    constructs all used prefix transitions, not physical gate matrices.
    """
    q = len(directions)
    assert leaves and all(len(p) == q and w > 0 for p, w in leaves.items())
    assert sum(leaves.values()) == 1
    masses = [{} for _ in range(q + 1)]
    for leaf, w in leaves.items():
        for t in range(q + 1):
            p = leaf[:t]
            masses[t][p] = masses[t].get(p, Fraction(0)) + w

    for t, a in enumerate(directions):
        # Every current prefix carries a distinct local basis label at each
        # site, including the unique prefix if a site has zero particles.
        old_a, old_b = set(), set()
        for p in masses[t]:
            j = prefix_charge(K, b, directions, p)
            la, lb = label(K - j, p), label(j, p)
            assert la not in old_a and lb not in old_b
            old_a.add(la)
            old_b.add(lb)

        send_output, recv_input, recv_output = set(), set(), set()
        for p, parent_mass in masses[t].items():
            j = prefix_charge(K, b, directions, p)
            sender_charge, receiver_charge = (K - j, j) if a == 1 else (j, K - j)
            conditional_sum = Fraction(0)
            for bit in (0, 1):
                child = p + (bit,)
                if child not in masses[t + 1]:
                    continue
                weight = masses[t + 1][child] / parent_mass
                conditional_sum += weight
                new_s, new_r = sender_charge - bit, receiver_charge + bit
                assert new_s >= 0 and new_r >= 0
                assert new_s + bit == sender_charge
                assert receiver_charge + bit == new_r
                sender_out = (label(new_s, child), bit)
                receiver_in = (label(receiver_charge, p), bit)
                receiver_out = label(new_r, child)
                # Orthogonality between nonzero basis branches.
                assert sender_out not in send_output
                assert receiver_in not in recv_input
                assert receiver_out not in recv_output
                send_output.add(sender_out)
                recv_input.add(receiver_in)
                recv_output.add(receiver_out)
            assert conditional_sum == 1

    # Reconstruct exact leaf probabilities from the branching weights.
    for leaf, w in leaves.items():
        p = Fraction(1)
        for t in range(q):
            p *= masses[t + 1][leaf[:t + 1]] / masses[t][leaf[:t]]
        assert p == w


def matmul(A, B):
    return [[sum(a * b for a, b in zip(row, col))
             for col in zip(*B)] for row in A]


def matvec(A, v):
    return [sum(a * b for a, b in zip(row, v)) for row in A]


def transpose(A):
    return list(map(list, zip(*A)))


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def inner(a, b):
    return sum(x * y for x, y in zip(a, b))


def test_rank_histories():
    greedy_cases = brute_cases = 0
    for K in range(2, 6):
        for b in range(K + 1):
            for q in range(8):
                for directions in product((-1, 1), repeat=q):
                    recurrence = rank_vector(K, b, directions)
                    paths = greedy_prefixes(K, b, directions)
                    explicit = tuple(sum(j == tgt for _, j in paths)
                                     for tgt in range(K + 1))
                    assert recurrence == explicit, (K, b, directions, recurrence, explicit)
                    greedy_cases += 1
                    if K <= 4 and q <= 5:
                        for target in range(K + 1):
                            brute = brute_max_compatible(K, b, directions, target)
                            assert recurrence[target] == brute, (K, b, directions, target, brute)
                            brute_cases += 1
    print(f"rank/history agreement: {greedy_cases} profiles; {brute_cases} exhaustive target subsets")


def test_prefix_maps():
    cases = 0
    for K in range(2, 5):
        for b in range(K + 1):
            for q in range(6):
                for directions in product((-1, 1), repeat=q):
                    paths = greedy_prefixes(K, b, directions)
                    # Nonuniform target probabilities across multiple sectors
                    # challenge simultaneous prefix pruning and normalization.
                    histories = sorted(p for p, _ in paths)
                    norm = len(histories) * (len(histories) + 1) // 2
                    leaves = {p: Fraction(i, norm) for i, p in enumerate(histories, 1)}
                    check_prefix_isometries(K, b, directions, leaves)
                    cases += 1
    # A nontrivial selected subset with K=3: return from B charge 1
    # after six alternating transmissions, then retain five histories.
    ds = (1, -1) * 3
    selected = sorted(p for p, j in greedy_prefixes(3, 1, ds) if j == 1)[:5]
    assert len(selected) == 5
    check_prefix_isometries(3, 1, ds, {p: Fraction(1, 5) for p in selected})
    print(f"charge-preserving prefix-map agreement: {cases + 1} weighted branching trees")


def test_one_way():
    count = 0
    for K in range(2, 11):
        for q in range(21):
            for b in range(K + 1):
                for direction in (-1, 1):
                    result = rank_vector(K, b, (direction,) * q)
                    for j in range(K + 1):
                        w = (j - b) * direction
                        expected = comb(q, w) if 0 <= w <= q else 0
                        if j in (0, K):
                            expected = min(1, expected)
                        assert result[j] == expected, (K, q, b, direction, j)
                        count += 1
    print(f"one-way binomial law: {count} sector values")
    # A rank-12 target in a K=3, j=1 sector demands 12 A→B sends,
    # or at least 6 B→A sends when optimizing the initial charge.
    # Reverse direction can encode weight two among six carriers (15).
    assert max(rank_vector(3, b, (1,) * 11)[1] for b in range(4)) == 11
    assert max(rank_vector(3, b, (1,) * 12)[1] for b in range(4)) == 12
    assert max(rank_vector(3, b, (-1,) * 5)[1] for b in range(4)) == 10
    assert max(rank_vector(3, b, (-1,) * 6)[1] for b in range(4)) == 15


def test_two_particles():
    maxima = best_vectors(2, 20)
    assert [r[1] for r in maxima] == [max(1, q) for q in range(21)]
    for q in range(1, 21):
        assert rank_vector(2, 0, (1,) * q)[1] == q
    print("K=2 optimal central rank: max(1,q), q=0..20")


def test_interior_growth():
    cases = 0
    for K in range(2, 16):
        n = K - 1
        L = [[int(i == j or i == j + 1) for j in range(n)] for i in range(n)]
        M = matmul(transpose(L), L)
        vectors, evals = [], []
        for ell in range(1, n + 1):
            theta = 2 * ell * pi / (2 * n + 1)
            eigenvalue = 2 + 2 * cos(theta)
            v = [sin((i + 1) * theta) for i in range(n)]
            norm = sqrt(inner(v, v))
            v = [z / norm for z in v]
            assert all(isclose(w, eigenvalue * x, abs_tol=2e-12)
                       for w, x in zip(matvec(M, v), v))
            assert isclose(inner(v, v), 1, abs_tol=1e-12)
            assert all(isclose(inner(v, prev), 0, abs_tol=2e-12) for prev in vectors)
            vectors.append(v)
            evals.append(eigenvalue)

        mu = 2 * cos(pi / (2 * K - 1))
        assert all(e > 0 for e in evals)
        assert isclose(sqrt(max(evals)), mu, abs_tol=1e-12)
        dominant = vectors[0]
        assert all(x > 0 for x in dominant)

        # Entries of M^t are exact integer counts of restricted interior paths.
        P = eye(n)
        for t in range(25):
            for j in range(n):
                lower = dominant[j] ** 2 * mu ** (2 * t)
                upper = mu ** (2 * t)
                assert P[j][j] >= lower * (1 - 1e-12)
                assert P[j][j] <= upper * (1 + 1e-12)
                # Spectral-theorem numerical reconstruction of integer diagonal.
                estimate = sum(v[j] ** 2 * e ** t for v, e in zip(vectors, evals))
                assert isclose(P[j][j], estimate, rel_tol=1e-11, abs_tol=1e-9)
                cases += 1
            P = matmul(P, M)
    assert isclose(2 * cos(pi / 5), (1 + sqrt(5)) / 2, abs_tol=1e-12)
    print(f"interior growth/norm law: K=2..15, {cases} diagonal counts")


def test_examples():
    maxima = best_vectors(3, 12)
    expected = [1, 1, 2, 3, 6, 10, 17, 28, 46, 75, 122, 198, 321]
    actual = [r[1] for r in maxima]
    assert actual == expected, (actual, expected)
    lucas = [2, 1]
    for _ in range(2, 13):
        lucas.append(lucas[-1] + lucas[-2])
    assert actual[2:] == [x - 1 for x in lucas[2:]]
    assert [r[2] for r in maxima] == expected
    # The fidelity bound for a maximally entangled rank-R target is r_j / R,
    # capped at one. Test the R=12 example: q=5 cannot attain exact target;
    # q=6 permits an exact 12-rank target. A 10-rank equal-amplitude truncation
    # has squared overlap 10/12, verified by direct rational calculation.
    R = 12
    assert maxima[5][1] == 10 and maxima[6][1] == 17
    assert Fraction(maxima[5][1], R) == Fraction(5, 6)
    print("K=3 optimum rank at q=0..12:", ", ".join(map(str, actual)))


def main():
    test_rank_histories()
    test_prefix_maps()
    test_one_way()
    test_two_particles()
    test_interior_growth()
    test_examples()
    print("All finite verification checks passed.")


if __name__ == "__main__":
    main()
