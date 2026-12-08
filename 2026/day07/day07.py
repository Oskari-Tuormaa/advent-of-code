import re

import numpy as np

from collections import defaultdict
from dataclasses import dataclass

PART1_SAMPLE_ANSWER = "10185,13797"
PART2_SAMPLE_ANSWER = "-5,-5"


def solve(file: str, solve_for: str) -> tuple[int, int]:
    with open(file, "r") as fd:
        inp = fd.read().strip().splitlines()

    IDS_PATTERN = re.compile(r"([A-Z]+)")
    PRECISE_PATTERN = re.compile(r"(\w+) is at (\d+),(\d+)")
    RELATIVE_PATTERN = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
    BETWEEN_PATTERN = re.compile(r"(\w+) is between (\w+) and (\w+)")

    direct_correlations = defaultdict(set)
    for line in inp:
        ids = set(IDS_PATTERN.findall(line))
        for id in ids:
            direct_correlations[id].update(ids - {id})

    def resolve_dependencies(id: str, output: set):
        for id_corr in direct_correlations[id] - output:
            output.update({id_corr})
            resolve_dependencies(id_corr, output)

    relevant_ids = set()
    resolve_dependencies(solve_for, relevant_ids)

    column_indices = dict()
    for i, id in enumerate(relevant_ids):
        column_indices[id] = i * 2

    A = []
    B = []

    for line in inp:
        ids = set(IDS_PATTERN.findall(line))
        if len(ids & relevant_ids) == 0:
            continue

        if (match := PRECISE_PATTERN.search(line)) is not None:
            id, x, y = match.groups()

            A.append(np.zeros(len(relevant_ids) * 2))
            A[-1][column_indices[id]] = 1

            A.append(np.zeros(len(relevant_ids) * 2))
            A[-1][column_indices[id] + 1] = 1

            B += [int(x), int(y)]

        elif (match := RELATIVE_PATTERN.search(line)) is not None:
            id1, x, y, id2 = match.groups()

            A.append(np.zeros(len(relevant_ids) * 2))
            A[-1][column_indices[id1]] = 1
            A[-1][column_indices[id2]] = -1

            A.append(np.zeros(len(relevant_ids) * 2))
            A[-1][column_indices[id1] + 1] = 1
            A[-1][column_indices[id2] + 1] = -1

            B += [int(x), int(y)]

        elif (match := BETWEEN_PATTERN.search(line)) is not None:
            id1, id2, id3 = match.groups()

            A.append(np.zeros(len(relevant_ids) * 2))
            A[-1][column_indices[id1]] = -1
            A[-1][column_indices[id2]] = 0.5
            A[-1][column_indices[id3]] = 0.5

            A.append(np.zeros(len(relevant_ids) * 2))
            A[-1][column_indices[id1] + 1] = -1
            A[-1][column_indices[id2] + 1] = 0.5
            A[-1][column_indices[id3] + 1] = 0.5

            B += [0, 0]

    res, *_ = np.linalg.lstsq(np.vstack(A), np.array(B))
    i = column_indices[solve_for]
    return int(np.round(res[i])), int(np.round(res[i + 1]))


def part1(input_file: str):
    x, y = solve(input_file, "SHOVEL")
    return f"{x},{y}"


def part2(input_file: str):
    x, y = solve(input_file, "X")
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
