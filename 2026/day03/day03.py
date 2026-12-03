from itertools import combinations

PART1_SAMPLE_ANSWER = 91
PART2_SAMPLE_ANSWER = 196


def get_input(file: str):
    with open(file, "r") as fd:
        raw = fd.read().strip()
    return tuple(
        (x, y)
        for y, line in enumerate(raw.splitlines())
        for x, ch in enumerate(line)
        if ch == "#"
    )


def part1(input_file: str):
    trees = get_input(input_file)
    squares = 0

    for i, (x1, y1) in enumerate(trees):
        for x2, y2 in trees[i + 1 :]:
            if y1 != y2:
                break
            dx = x2 - x1
            ny = y1 + dx
            if (x1, ny) in trees and (x2, ny) in trees:
                squares += 1

    return squares


def part2(input_file: str):
    trees = get_input(input_file)
    squares = 0

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1
        if dx <= 0 or dy < 0:
            continue
        x3 = x1 - dy
        y3 = y1 + dx
        x4 = x2 - dy
        y4 = y2 + dx
        if (x3, y3) in trees and (x4, y4) in trees:
            squares += 1

    return squares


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
    sol, dt = run(part2, SAMPLE_FILE)
    print(output_str.format("Part 2 -- Sample", dt, sol))
    assert sol == PART2_SAMPLE_ANSWER, f"{sol} != {PART2_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part2, INPUT_FILE)
    print(output_str.format("Part 2 --- Input", dt, sol))
