"""Finite witnesses for OPEN_HISTORICAL_MULTIPLICITY.md; stdlib, read-only."""
import itertools
import json
import sys

if not __debug__:
    raise SystemExit("Run without Python optimization: assertions are required")


def factors(obs, target):
    # Independently enumerate every decoder on the occupied record image.
    image = sorted(set(obs))
    values = sorted(set(target))
    return any(all(d[image.index(x)] == y for x, y in zip(obs, target))
               for d in itertools.product(values, repeat=len(image)))


def kernel_inclusion(obs, target):
    return all(x != y or target[i] == target[j]
               for i, x in enumerate(obs) for j, y in enumerate(obs))


def combines_with_every_condition(m, r):
    # Can we forget the run before asking whether r and d both hold?
    yes = {v for v, flag in zip(m, r) if flag}
    for d in itertools.product((0, 1), repeat=len(m)):
        other = {v for v, flag in zip(m, d) if flag}
        both = {v for v, a, b in zip(m, r, d) if a and b}
        if both != (yes & other):
            return False
    return True


def exact_update_exists(m, a):
    image = sorted(set(m))
    # -1 marks unavailable; enumerate partial updates, including domain.
    for outputs in itertools.product([-1] + image, repeat=len(image)):
        if all(outputs[image.index(m[h])] == (-1 if t == -1 else m[t])
               for h, t in enumerate(a)):
            return True
    return False


def check_history_examples():
    pairs = list(itertools.product((0, 1), repeat=2))
    report = {(x, y, x ^ y) for x, y in pairs}
    instruction = {(x, x ^ p, p) for x, p in pairs}
    assert report == instruction
    conditioned = {(x, y) for x, y, p in report if p == 0}
    force_report = {(x, y) for x, y in pairs}
    force_instruction = {(x, x ^ 0) for x, _ in pairs}
    assert conditioned == force_instruction < force_report

    # Execute, or keep the same instruction without executing it.
    kept = pairs * 2
    produced = [x ^ p for x, p in pairs]
    defined = [1] * 4 + [0] * 4
    target = produced + [-1] * 4
    assert factors(pairs, produced)
    assert not factors(kept, defined)
    assert not factors(kept, target)
    assert factors(list(zip(kept, defined)), target)

    # The two runs 01 and 10 produce both zeros but no common zero.
    runs = {(0, 1), (1, 0)}
    left, right = zip(*runs)
    pooled = set(itertools.product(left, right))
    allowed = {(0, 0), (0, 1), (1, 0)}
    assert pooled - allowed == {(1, 1)}
    assert (pooled & allowed) - runs == {(0, 0)}
    # Require every reading to be used exactly once.
    matchings = [set(zip(left, perm)) for perm in itertools.permutations(right)]
    assert [pairs_used for pairs_used in matchings if pairs_used <= allowed] == [runs]

    # A local result can cross another even if the archive retains every pair.
    for support in (allowed, pairs):
        left = {r for r in support if r[0] == 0}
        right = {r for r in support if r[1] == 0}
        assert left & right and left - right and right - left


def check_comparisons():
    # Order: AB, AC, BC, AD, BD. A single bad entry spoils at most one route.
    origins = {}
    for a, b, c, d in itertools.product((0, 1), repeat=4):
        clean = (a ^ b, a ^ c, b ^ c, a ^ d, b ^ d)
        for error in range(-1, 5):  # -1 means no error
            row = tuple(v ^ (i == error) for i, v in enumerate(clean))
            ab, ac, bc, ad, bd = row
            assert (ab + (ac ^ bc) + (ad ^ bd) >= 2) == (a ^ b)
            origins.setdefault(row, set()).add((error, c ^ d))
        # One common fault on A mimics a change in A on every comparison.
        assert tuple(v ^ (i in (0, 1, 3)) for i, v in enumerate(clean)) == (
            1 ^ a ^ b, 1 ^ a ^ c, b ^ c, 1 ^ a ^ d, b ^ d)
    # Both origins require an error, so a separate CD must now be correct.
    assert origins[0, 1, 0, 0, 0] == {(1, 0), (2, 1)}


def main():
    check_history_examples()
    check_comparisons()
    cases = {"factorizations": 0, "partial_updates": 0, "retention": 0,
             "relabellings": 0}
    for n in range(1, 4):
        for m in itertools.product(range(2), repeat=n):
            for r in itertools.product(range(2), repeat=n):
                assert factors(m, r) == kernel_inclusion(m, r) == combines_with_every_condition(m, r)
                cases["factorizations"] += 1
            for a in itertools.product(range(-1, n), repeat=n):
                saturated = all(m[i] != m[j] or (a[i] == -1) == (a[j] == -1)
                                for i in range(n) for j in range(n))
                constant = all(m[i] != m[j] or m[a[i]] == m[a[j]]
                               for i in range(n) for j in range(n)
                               if a[i] != -1 and a[j] != -1)
                exists = exact_update_exists(m, a)
                assert exists == (saturated and constant)
                cases["partial_updates"] += 1
                for r in itertools.product(range(2), repeat=n):
                    obs = tuple(m[t] for t in a if t != -1)
                    past = tuple(r[i] for i, t in enumerate(a) if t != -1)
                    assert factors(obs, past) == kernel_inclusion(obs, past)
                    cases["retention"] += 1
                for p in itertools.permutations(range(n)):
                    inverse = {old: new for new, old in enumerate(p)}
                    mm = tuple(1 - m[old] for old in p)
                    aa = tuple(-1 if a[old] == -1 else inverse[a[old]] for old in p)
                    assert exact_update_exists(mm, aa) == exists
                    cases["relabellings"] += 1

    assert exact_update_exists((0, 1), (0, 0))
    assert not factors((0, 0), (0, 1))  # erasure despite exact update
    assert not exact_update_exists((0, 0, 1), (0, 2, 2))
    assert not exact_update_exists((0, 0, 1), (0, -1, -1))
    assert set((0,)) == set((0, 0))  # same profile image, different carriers
    assert not factors((0, 0), (0, 1))  # forgotten provenance / selector
    histories = list(itertools.product(range(2), repeat=2))
    first = tuple(x for x, y in histories)
    joint = tuple(histories)
    assert len(set(zip(first, first))) == 2  # redundant channels
    assert len(set(joint)) == 4  # jointly usable complementary probes
    assert not factors(first, tuple(y for x, y in histories))
    assignments = list(itertools.product(range(2), repeat=3))
    constraints = [lambda x,y,z: x == y, lambda x,y,z: y == z,
                   lambda x,y,z: z != x]
    assert all(any(c(*v) for v in assignments) for c in constraints)
    assert all(any(c(*v) and d(*v) for v in assignments)
               for c, d in itertools.combinations(constraints, 2))
    assert not any(all(c(*v) for c in constraints) for v in assignments)
    assert not any(p.index(0) < p.index(1) and p.index(1) < p.index(0)
                   for p in itertools.permutations(range(2)))
    print(json.dumps({"status": "OPEN_HISTORIES_PASS", "cases": cases,
                      "semantic_controls": "explicit finite witnesses only",
                      "general_proofs_mechanized": False}, sort_keys=True))


if __name__ == "__main__":
    main()
