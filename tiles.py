"""Finite checks on routing and mass balance, not a flow simulator."""

from random import Random
from itertools import permutations
from collections import Counter


def sort_pass(board, key, axis):
    m, n = len(board), len(board[0])
    if axis == 0:
        board[:] = [list(v) for v in zip(*board)]
        m, n = n, m
    for stage in range(2 * n):
        for row in board:
            for k in range(stage % 2, n - 1, 2):
                if key(row[k]) > key(row[k + 1]):
                    row[k], row[k + 1] = row[k + 1], row[k]
    for row in board:
        assert list(map(key, row)) == list(range(n))
    if axis == 0:
        board[:] = [list(v) for v in zip(*board)]


def route(perm, m, n):
    board = [list(perm[j * n : (j + 1) * n]) for j in range(m)]
    # Each tile is labeled by its destination index.
    column = {}
    for k in range(n):
        matching = {}

        def assign(i, visited):
            for v in board[i]:
                dest = v // n
                if v in column or dest in visited:
                    continue
                visited.add(dest)
                if dest not in matching or assign(matching[dest][0], visited):
                    matching[dest] = i, v
                    return True
            return False

        for i in range(m):
            assert assign(i, set())
        for _, v in matching.values():
            column[v] = k
    sort_pass(board, column.get, 1)
    sort_pass(board, lambda v: v // n, 0)
    sort_pass(board, lambda v: v % n, 1)
    assert sum(board, []) == list(range(m * n))


def balance(M, rng):
    # Integer area units. Route along a comb-shaped spanning tree.
    excess = [rng.randrange(-50, 51) for _ in range(M * M - 1)]
    excess.append(-sum(excess))
    # Choose area to enforce the small-imbalance hypothesis, with slack.
    scale = (1 + sum(map(abs, excess))) * 200
    area = [scale // 2 + v for v in excess]
    loads = excess[:]
    batches = [[] for _ in range(4)]
    for j in range(M * M - 1, 0, -1):
        y, x = divmod(j, M)
        i, group = (j - 1, (x - 1) % 2) if x else (j - M, 2 + (y - 1) % 2)
        batches[group].append((i, j, loads[j]))
        loads[i] += loads[j]
    assert loads[0] == 0
    for batch in batches:
        mult = Counter(v for i, j, _ in batch for v in (i, j))
        assert all(c == 1 for c in mult.values())
        for i, j, transfer in batch:
            area[i] += transfer
            area[j] -= transfer
            assert 0 < min(area[i], area[j]) <= max(area[i], area[j]) < scale
    assert all(a == scale // 2 for a in area)


def main():
    rng = Random(1226)
    cases = 0
    for m, n in [(2, 2), (2, 3), (3, 2), (2, 4)]:
        for perm in permutations(range(m * n)):
            route(perm, m, n)
            cases += 1
    print("exhaustive rectangle permutations", cases)
    for i in range(200):
        m = rng.randrange(2, 20)
        n = m * (1 + i % 2)
        perm = list(range(m * n))
        rng.shuffle(perm)
        route(perm, m, n)
        balance(m, rng)
    print("random routings and transfer tests", 200)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
