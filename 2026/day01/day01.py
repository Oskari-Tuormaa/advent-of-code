import numpy as np

PART1_SAMPLE_ANSWER = 186276
PART2_SAMPLE_ANSWER = 193050


def get_input(file: str) -> np.ndarray:
    with open(file) as fd:
        raw = fd.read().strip().splitlines()
    return np.array(list(map(int, raw)))


def part1(input_file: str):
    raw = get_input(input_file)
    counts = np.stack(np.unique(raw, return_counts=True)).T
    counts = counts[counts[:, 1].argsort()]
    return np.prod(counts.T[0, -3:])


def part2(input_file: str):
    raw = get_input(input_file)
    counts = np.stack(np.unique(raw, return_counts=True)).T
    counts = counts[counts[:, 1].argsort()]
    return np.prod(counts.T[0, :3])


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
