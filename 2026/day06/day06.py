from itertools import product
from collections import deque

import numpy as np

PART1_SAMPLE_ANSWER = 6
PART2_SAMPLE_ANSWER = [12, 22]


def get_input(file: str) -> dict[int, tuple[int, ...]]:
    with open(file, "r") as fd:
        inp = fd.read().strip().splitlines()
    res = dict()
    for line in inp:
        id, rest = line.split("-")
        ids = rest.split(",")
        res[int(id)] = tuple(int(x) for x in ids)
    return res


def generate_all_connections(
    inp: dict[int, tuple[int, ...]],
) -> dict[int, set[int]]:
    res = dict()
    for k, v in inp.items():
        for id in v:
            if k not in res:
                res[k] = set()
            if id not in res:
                res[id] = set()
            res[k].add(id)
            res[id].add(k)
    return res


def find_side_ids(map: dict[int, set[int]]) -> list[int]:
    sideIds = []

    # Find first corner ID
    for id, conn in map.items():
        if len(conn) == 2:
            sideIds.append(id)
            break

    while True:
        for id in map[sideIds[-1]]:
            if id in sideIds:
                continue
            if len(map[id]) == 2:
                sideIds.append(id)
                return sideIds
            if len(map[id]) == 3:
                sideIds.append(id)
                break

    return sideIds


def part1(input_file: str):
    inp = get_input(input_file)
    map = generate_all_connections(inp)

    sideIds = find_side_ids(map)
    w = len(sideIds)

    id1 = sideIds[w // 2]
    id2 = sideIds[w // 2 + 1]

    visited = set(sideIds)
    for i in range(w // 2):
        for n1, n2 in product(map[id1], map[id2]):
            if id1 in [n1, n2] or id2 in [n1, n2] or n1 in visited or n2 in visited:
                continue
            if n1 in map[n2] and n2 in map[n1]:
                id1 = n1
                id2 = n2
                visited.add(id1)
                visited.add(id2)
                break
    return id1


def find_coordinates(map: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    res = dict()
    side_ids = find_side_ids(map)
    visited = set(side_ids)
    to_visit = deque(side_ids)

    x = 0
    y = 0
    while len(to_visit) != 0:
        nxt = to_visit.popleft()
        res[nxt] = (x, y)
        x += 1
        if x >= len(side_ids):
            x = 0
            y += 1

        for n in map[nxt]:
            if n in visited:
                continue
            visited.add(n)
            to_visit.append(n)

    return res


def part2(input_file: str, c1, c2, c3, id):
    inp = get_input(input_file)
    map = generate_all_connections(inp)
    coords = find_coordinates(map)

    # Affine coordinate transformation
    X = np.stack([[*coords[1], 1], [*coords[2], 1], [*coords[3], 1]]).T
    Xp = np.stack([[*c1, 1], [*c2, 1], [*c3, 1]]).T
    M = np.matmul(Xp, np.linalg.inv(X))
    return np.matmul(M, np.array([*coords[id], 1]).T)[:-1]


#################################################
##                                             ##
##      Runner stuff beyond this point         ##
##                                             ##
#################################################
import sys, os, time, contextlib
from pathlib import Path


def run(func, *args, **kwargs):
    t0 = time.time()
    return func(*args, **kwargs), time.time() - t0


@contextlib.contextmanager
def nostdout():
    save_stdout = sys.stdout
    sys.stdout = open(os.devnull, "w")
    yield
    sys.stdout = save_stdout


if __name__ == "__main__":
    SAMPLE_FILE = Path(__file__).parent / "sample.txt"
    INPUT_FILE = Path(__file__).parent / "input.txt"

    output_str = "\x1b[38;5;247m{} \x1b[38;5;240m[{:9.5f}s]\x1b[0m {}"

    sol, dt = run(part1, SAMPLE_FILE)
    print(output_str.format("Part 1 -- Sample", dt, sol))
    assert sol == PART1_SAMPLE_ANSWER, f"{sol} != {PART1_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part1, INPUT_FILE)
    print(output_str.format("Part 1 --- Input", dt, sol))

    print()
    sol, dt = run(part2, SAMPLE_FILE, (11, 20), (10, 22), (12, 20), 7)
    print(output_str.format("Part 2 -- Sample", dt, sol))
    assert (
        sol == np.array(PART2_SAMPLE_ANSWER)
    ).all(), f"{sol} != {PART2_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part2, INPUT_FILE, (47, 30), (29, 59), (56, 35), 2026)
    print(output_str.format("Part 2 --- Input", dt, sol))
