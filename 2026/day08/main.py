from collections import deque
import os
import tqdm


def parse(filename: str) -> tuple[str, int, int]:
    res = []
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        for line in fd.readlines():
            res.append(line.strip().split(": ")[-1])
    return (res[0], int(res[1]), int(res[2]))



def solve_part1(seed: str, start: int, length: int) -> str:
    s = list(seed)
    o, d = 0, 1
    while len(s) < length + start:
        actual = s[o:o + d]
        s.extend(actual[::-1])
        o += 1
        d += 1
    return "".join(s[start-1:start-1+length])

if __name__ == "__main__":
    assert solve_part1(*parse("example.txt")) == "dceacbed"
    print(solve_part1(*parse("input.txt")))
