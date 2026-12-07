import re

import numpy as np

from collections import defaultdict, deque
from dataclasses import dataclass

PART1_SAMPLE_ANSWER = "10185,13797"
PART2_SAMPLE_ANSWER = "10185,13797"


@dataclass
class Precise:
    x: int
    y: int


@dataclass
class Relative:
    id: str
    x: int
    y: int


@dataclass
class Between:
    id1: str
    id2: str


@dataclass
class Projected:
    id1: str
    id2: str


Constraint = Precise | Relative | Between | Projected
Constraints = dict[str, list[Constraint]]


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
            constraints[id].append(Precise(int(x), int(y)))
        elif (match := RELATIVE_PATTERN.search(line)) is not None:
            id1, x, y, id2 = match.groups()
            constraints[id1].append(Relative(id2, int(x), int(y)))
            constraints[id2].append(Relative(id1, -int(x), -int(y)))
        elif (match := BETWEEN_PATTERN.search(line)) is not None:
            id1, id2, id3 = match.groups()
            constraints[id1].append(Between(id2, id3))
            constraints[id2].append(Projected(id3, id1))
            constraints[id3].append(Projected(id2, id1))
    return constraints


def resolve_positions(constraints: Constraints) -> dict[str, tuple[int, int]]:
    positions = dict()
    to_resolve = deque()

    for id, cs in constraints.items():
        for c in cs:
            if isinstance(c, Precise):
                positions[id] = (c.x, c.y)
                to_resolve.append(id)
                break

    while len(to_resolve) != 0:
        nxt = to_resolve.popleft()
        x, y = positions[nxt]

        for c in constraints[nxt]:
            if isinstance(c, Relative):
                if c.id in positions:
                    continue
                positions[c.id] = x - c.x, y - c.y
                to_resolve.append(c.id)

            elif isinstance(c, Between):
                if c.id1 not in positions and c.id2 in positions:
                    x2, y2 = positions[c.id2]
                    positions[c.id1] = x2 + (x - x2) * 2, y2 + (y - y2) * 2
                    to_resolve.append(c.id1)
                if c.id1 in positions and c.id2 not in positions:
                    x2, y2 = positions[c.id1]
                    positions[c.id2] = x2 + (x - x2) * 2, y2 + (y - y2) * 2
                    to_resolve.append(c.id2)

            elif isinstance(c, Projected):
                if c.id1 not in positions and c.id2 in positions:
                    x2, y2 = positions[c.id2]
                    positions[c.id1] = x + (x2 - x) * 2, y + (y2 - y) * 2
                    to_resolve.append(c.id1)
                if c.id1 in positions and c.id2 not in positions:
                    x2, y2 = positions[c.id1]
                    positions[c.id2] = (x + x2) // 2, (y + y2) // 2
                    to_resolve.append(c.id2)

    return positions


def part1(input_file: str):
    constraints = get_input(input_file)
    x, y = resolve_positions(constraints)["SHOVEL"]
    return f"{x},{y}"


def part2(input_file: str, id: str):
    constraints = get_input(input_file)
    pos = resolve_positions(constraints)
    x, y = pos[id]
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
    sol, dt = run(part2, SAMPLE_FILE, "SHOVEL")
    print(output_str.format("Part 2 -- Sample", dt, sol))
    assert sol == PART2_SAMPLE_ANSWER, f"{sol} != {PART2_SAMPLE_ANSWER}"

    sol, dt = run(part2, INPUT_FILE, "X")
    print(output_str.format("Part 2 --- Input", dt, sol))
