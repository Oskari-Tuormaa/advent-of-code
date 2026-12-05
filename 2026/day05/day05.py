import re
import math

from collections import deque
from functools import reduce
from itertools import product

PART1_SAMPLE_ANSWER = 4268
PART2_SAMPLE_ANSWER = 35332647


def get_input(file: str):
    def to_callable(st):
        if st == "[oct]":
            return lambda x: int(f"{x:o}")
        if st == "[bksp]":
            return lambda x: x // 10

        digits_str = re.findall(r"\d", st)
        digits = tuple(map(int, digits_str))
        if st[1] == "*":
            return lambda x: x * digits[0]
        if st[1] == "/":
            return lambda x: x // digits[0]
        if "->" in st:
            return lambda x: int(str(x).replace(digits_str[0], digits_str[1]))
        return lambda x: x * 10 + digits[0]

    with open(file, "r") as fd:
        return tuple(map(to_callable, fd.read().strip().split(" ")))


def part1(input_file: str):
    buttons = get_input(input_file)
    return sum(
        {
            reduce(lambda a, b: b(a), seq, 0)
            for n_presses in range(1, 4)
            for seq in product(buttons, repeat=n_presses)
        }
    )


def part2(input_file: str):
    buttons = get_input(input_file)
    reachable = set()

    to_check = deque()
    to_check.append(0)

    while len(to_check) != 0:
        nxt = to_check.pop()
        for b in buttons:
            v = b(nxt)
            if v // 10000 != 0 or v in reachable:
                continue
            reachable.add(v)
            to_check.append(v)

    return sum(reachable)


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
