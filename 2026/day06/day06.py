from collections import deque, defaultdict

import numpy as np

PART1_SAMPLE_ANSWER = 6
PART2_SAMPLE_ANSWER = [12, 22]


def get_input(file: str) -> dict[int, set[int]]:
    with open(file, "r") as fd:
        inp = fd.read().strip().splitlines()

    res = defaultdict(set)
    for line in inp:
        id, *rest = map(int, line.replace("-", ",").split(","))
        for x in rest:
            res[id].add(x)
            res[x].add(id)
    return res


def find_side_ids(conns: dict[int, set[int]]) -> list[int]:
    sideIds = []

    # Find any corner ID
    for id, conn in conns.items():
        if len(conn) == 2:
            sideIds.append(id)
            break

    while True:
        for id in conns[sideIds[-1]]:
            if id in sideIds:
                continue
            if len(conns[id]) == 2:
                sideIds.append(id)
                return sideIds
            if len(conns[id]) == 3:
                sideIds.append(id)
                break

    return sideIds


def find_coordinates(
    conns: dict[int, set[int]],
) -> tuple[int, dict[int, tuple[int, int]]]:
    res = dict()
    side_ids = find_side_ids(conns)
    w = len(side_ids)
    visited = set(side_ids)
    to_visit = deque(side_ids)

    i = 0
    while len(to_visit) != 0:
        nxt = to_visit.popleft()
        res[nxt] = (i % w, i // w)
        i += 1

        for n in conns[nxt]:
            if n in visited:
                continue
            visited.add(n)
            to_visit.append(n)

    return w, res


def part1(input_file: str):
    conns = get_input(input_file)
    w, coords = find_coordinates(conns)
    for id, c in coords.items():
        if c[0] == w // 2 and c[1] == w // 2:
            return id


def part2(input_file: str, c1, c2, c3, id):
    conns = get_input(input_file)
    _, coords = find_coordinates(conns)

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
