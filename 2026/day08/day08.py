import numpy as np

INPUT_SAMPLE = ("abcde", 60, 8)
INPUT_REAL = ("nbwqgjfk", 1309, 16)

PART1_SAMPLE_ANSWER = "dceacbed"
PART2_SAMPLE_ANSWER = "edebcaac"


def part1(seed: str, start: int, length: int):
    n = 0
    while len(seed) < start + length:
        seed += seed[n : 2 * n + 1][::-1]
        n += 1
    return seed[start - 1 : start + length - 1]


def part2(seed: str, start: int, length: int):
    start += 100000000000000

    password = ""
    for i in range(start - 1, start - 1 + length):
        while i >= len(seed):
            # Nth triangle number => T = N * (N+1) / 2
            # Solved for N        => N = (√(8 * T + 1) - 1) / 2

            n = int((np.sqrt(8 * (i - len(seed)) + 1) - 1) / 2)
            t = len(seed) + int((n + 1) * (n + 2) / 2 - 1)
            i = n + t - i
        password += seed[i]

    return password


#################################################
##                                             ##
##      Runner stuff beyond this point         ##
##                                             ##
#################################################
import sys, os, time, contextlib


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
    output_str = "\x1b[38;5;247m{} \x1b[38;5;240m[{:9.5f}s]\x1b[0m {}"

    sol, dt = run(part1, *INPUT_SAMPLE)
    print(output_str.format("Part 1 -- Sample", dt, sol))
    assert sol == PART1_SAMPLE_ANSWER, f"{sol} != {PART1_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part1, *INPUT_REAL)
    print(output_str.format("Part 1 --- Input", dt, sol))

    print()
    sol, dt = run(part2, *INPUT_SAMPLE)
    print(output_str.format("Part 2 -- Sample", dt, sol))
    assert sol == PART2_SAMPLE_ANSWER, f"{sol} != {PART2_SAMPLE_ANSWER}"

    with nostdout():
        sol, dt = run(part2, *INPUT_REAL)
    print(output_str.format("Part 2 --- Input", dt, sol))
