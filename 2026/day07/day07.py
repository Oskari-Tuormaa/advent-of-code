import re

import numpy as np

from collections import deque, defaultdict
from dataclasses import dataclass
from pprint import pp

PART1_SAMPLE_ANSWER = "10185,13797"
PART2_SAMPLE_ANSWER = "-5,-5"


@dataclass
class Precise:
    id: str
    x: int
    y: int


@dataclass
class Relative:
    id1: str
    id2: str
    x: int
    y: int


@dataclass
class Between:
    id1: str
    id2: str
    id3: str


Constraint = Precise | Relative | Between
Constraints = dict[str, list[Constraint]]


# A is between X and B
# B is 10,10 to X
# A is 0,0


def get_input(
    file: str,
) -> Constraints:
    with open(file, "r") as fd:
        inp = fd.read().strip().splitlines()

    PRECISE_PATTERN = re.compile(r"(\w+) is at (\d+),(\d+)")
    RELATIVE_PATTERN = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
    BETWEEN_PATTERN = re.compile(r"(\w+) is between (\w+) and (\w+)")

    constraints = defaultdict(list)
    for line in inp:
        if (match := PRECISE_PATTERN.search(line)) is not None:
            id, x, y = match.groups()
            constraints[id].append(Precise(id, int(x), int(y)))
        elif (match := RELATIVE_PATTERN.search(line)) is not None:
            id1, x, y, id2 = match.groups()
            constraints[id1].append(Relative(id1, id2, int(x), int(y)))
        elif (match := BETWEEN_PATTERN.search(line)) is not None:
            id1, id2, id3 = match.groups()
            constraints[id1].append(Between(id1, id2, id3))
    return constraints


def solve(constraints: Constraints, search_id: str) -> tuple[int, int]:
    # Filter constraints
    ids_of_interest = {search_id}
    filtered = defaultdict(list)

    done = False
    while not done:
        done = True
        for id,cc in constraints.items():
            for c in cc:
                if id in filtered and c in filtered[id]:
                    continue

                if isinstance(c, Precise):
                    if id in ids_of_interest:
                        filtered[id].append(c)
                        done = False
                elif isinstance(c, Relative):
                    touches = {c.id1, c.id2}
                    if len(touches.intersection(ids_of_interest)) != 0:
                        ids_of_interest.update(touches)
                        filtered[id].append(c)
                        done = False
                elif isinstance(c, Between):
                    touches = {c.id1, c.id2, c.id3}
                    if len(touches.intersection(ids_of_interest)) != 0:
                        ids_of_interest.update(touches)
                        filtered[id].append(c)
                        done = False

    column_indices = dict()
    for i, id in enumerate(ids_of_interest):
        column_indices[id] = i * 2

    A = np.array(np.zeros(len(ids_of_interest) * 2))
    B = np.array([0])
    for _, cc in filtered.items():
        for c in cc:

            if isinstance(c, Precise):
                ix = column_indices[c.id]
                iy = ix + 1

                rowx = np.zeros(len(ids_of_interest) * 2)
                rowx[ix] = 1

                rowy = np.zeros(len(ids_of_interest) * 2)
                rowy[iy] = 1

                A = np.vstack([A, rowx, rowy])
                B = np.concat((B, [c.x, c.y]))

            elif isinstance(c, Relative):
                ix1 = column_indices[c.id1]
                iy1 = ix1 + 1

                ix2 = column_indices[c.id2]
                iy2 = ix2 + 1

                rowx = np.zeros(len(ids_of_interest) * 2)
                rowx[ix1] = 1
                rowx[ix2] = -1

                rowy = np.zeros(len(ids_of_interest) * 2)
                rowy[iy1] = 1
                rowy[iy2] = -1

                A = np.vstack([A, rowx, rowy])
                B = np.concat((B, [c.x, c.y]))

            elif isinstance(c, Between):
                ix1 = column_indices[c.id1]
                iy1 = ix1 + 1

                ix2 = column_indices[c.id2]
                iy2 = ix2 + 1

                ix3 = column_indices[c.id3]
                iy3 = ix3 + 1

                rowx = np.zeros(len(ids_of_interest) * 2)
                rowx[ix1] = -1
                rowx[ix2] = 0.5
                rowx[ix3] = 0.5

                rowy = np.zeros(len(ids_of_interest) * 2)
                rowy[iy1] = -1
                rowy[iy2] = 0.5
                rowy[iy3] = 0.5

                A = np.vstack([A, rowx, rowy])
                B = np.concat((B, [0, 0]))

    res,*_ = np.linalg.lstsq(A[1:], B[1:])
    i = column_indices[search_id]
    print(res)
    return int(res[i]), int(res[i + 1])


def part1(input_file: str):
    constraints = get_input(input_file)
    x, y = solve(constraints, "SHOVEL")
    return f"{x},{y}"


def part2(input_file: str):
    constraints = get_input(input_file)
    x, y = solve(constraints, "X")
    return f"{x},{y}"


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
    SAMPLE_FILE_1 = Path(__file__).parent / "sample1.txt"
    SAMPLE_FILE_2 = Path(__file__).parent / "sample2.txt"
    INPUT_FILE = Path(__file__).parent / "input.txt"

    output_str = "\x1b[38;5;247m{} \x1b[38;5;240m[{:9.5f}s]\x1b[0m {}"

    sol, dt = run(part1, SAMPLE_FILE_1)
    print(output_str.format("Part 1 -- Sample", dt, sol))
    assert sol == PART1_SAMPLE_ANSWER, f"{sol} != {PART1_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part1, INPUT_FILE)
    print(output_str.format("Part 1 --- Input", dt, sol))

    print()
    sol, dt = run(part2, SAMPLE_FILE_2)
    print(output_str.format("Part 2 -- Sample", dt, sol))
    assert sol == PART2_SAMPLE_ANSWER, f"{sol} != {PART2_SAMPLE_ANSWER}"

    sol, dt = run(part2, INPUT_FILE)
    print(output_str.format("Part 2 --- Input", dt, sol))
