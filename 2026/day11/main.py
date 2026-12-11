import math
from collections import Counter
import os


def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        return [l.strip() for l in fd.readlines()]

def apply(ins: str, acc: int) -> bool | int:
    return eval(
        ins.replace("acc", str(acc))
    )

def solve_part1(instructions: list[str], acc: int = 2026) -> int:
    for ins in instructions:
        cond = ins.split("if")[-1]
        if "if" in ins and apply(cond, acc) or "if" not in ins:
            op = ins.split("=")[-1].split("if")[0]
            acc = apply(op, acc)
    return acc

def solve_part2(instructions: list[str], acc: int = 2026) -> int:
    # flip out instructions
    instructions = instructions[::-1]

    print(f"acc = {acc}")

    results = set()

    def eq(ins, acc):
        # solve acc' = acc + b
        expr = ins.split("= ").pop()
        b = eval(expr.replace("acc", "(0)"))
        a = eval(expr.replace("acc", "(1)")) - b
        return (acc - b) // a

    def f(i, acc):
        nonlocal results
        if i >= len(instructions):
            results.add(acc)
            return
        ins = instructions[i]
        if "if" in ins:
            cond = ins.split("if")[-1]
            prev = eq(ins.split("if")[0], acc)
            if apply(cond, prev):
                f(i+1, prev)
            if not apply(cond, acc):
                f(i+1, acc)
        else:
            f(i+1, eq(ins, acc))

    f(0, acc)

    return len(results)

if __name__ == "__main__":
    assert solve_part1(parse("example.txt")) == 3545
    print(solve_part1(parse("input.txt")))
    print(solve_part2(parse("input.txt")))
