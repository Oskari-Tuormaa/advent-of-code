import numpy as np

PART1_SAMPLE_ANSWER = 16
PART2_SAMPLE_ANSWER = 16


def get_input(file: str):
    with open(file, "r") as fd:
        return tuple(np.array([*line]) for line in fd.read().strip().splitlines())


def get_fewest_instructions(barcode: np.ndarray) -> int:
    for instruction_count in range(1, barcode.size + 1):
        good = True
        for offset in range(instruction_count):
            slice = barcode[offset::instruction_count]
            filtered = slice[slice != "?"]
            good = len(filtered) == 0 or (filtered == filtered[0]).all()
            if not good:
                break
        if good:
            return instruction_count
            break
    return 0


def part1(input_file: str):
    inp = get_input(input_file)
    return sum(map(get_fewest_instructions, inp))


def part2(input_file: str):
    inp = get_input(input_file)
    return get_fewest_instructions(np.concat(inp))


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

    with nostdout():
        sol, dt = run(part2, INPUT_FILE)
    print(output_str.format("Part 2 --- Input", dt, sol))
