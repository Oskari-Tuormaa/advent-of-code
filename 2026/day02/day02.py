from itertools import pairwise

PART1_SAMPLE_ANSWER = 16
PART2_SAMPLE_ANSWER = 103


def dist(a: str, b: str) -> int:
    MAP = "roygbv"
    return ((MAP.index(b) - MAP.index(a) - 1) % 6) + 1


def get_input(file: str) -> str:
    with open(file, "r") as fd:
        return fd.read().strip()


def part1(input_file: str):
    inp = get_input(input_file)
    return sum(dist(a, b) for a, b in pairwise("r" + inp))


def part2(input_file: str):
    OPTIMAL_ORDER = "rvbgyo"
    inp = get_input(input_file)
    rearranged = sorted(inp, key=lambda c: OPTIMAL_ORDER.index(c))
    return sum(dist(a, b) for a, b in pairwise(["r", *rearranged]))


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
    SAMPLE1_FILE = Path(__file__).parent / "sample1.txt"
    SAMPLE2_FILE = Path(__file__).parent / "sample2.txt"
    INPUT_FILE = Path(__file__).parent / "input.txt"

    output_str = "\x1b[38;5;247m{} \x1b[38;5;240m[{:9.5f}s]\x1b[0m {}"

    sol, dt = run(part1, SAMPLE1_FILE)
    print(output_str.format("Part 1 -- Sample", dt, sol))
    assert sol == PART1_SAMPLE_ANSWER, f"{sol} != {PART1_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part1, INPUT_FILE)
    print(output_str.format("Part 1 --- Input", dt, sol))

    print()
    sol, dt = run(part2, SAMPLE2_FILE)
    print(output_str.format("Part 2 -- Sample", dt, sol))
    assert sol == PART2_SAMPLE_ANSWER, f"{sol} != {PART2_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part2, INPUT_FILE)
    print(output_str.format("Part 2 --- Input", dt, sol))
