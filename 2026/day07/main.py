import math
from collections import Counter, defaultdict
import os


def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        return fd.readlines()


def solve_part1(instructions: list[str]) -> (int, int):
    """
    Args:
      instruction: list[str]: instructions (is at, is X from, SHOVEL is)

    Returns:
    """
    coords = dict()
    for ins in instructions:
        if "is at" in ins:
            letter, _ = ins.split(" is at ")
            x, y = ins.split(" is at ")[-1].split(",")
            coords[letter.strip()] = (int(x), int(y))
        elif "is" in ins and "from" in ins:
            letterA = ins.split(" is ")[0].strip()
            letterB = ins.split(" from ")[-1].strip()
            relx, rely = ins.split("is ")[-1].split(" from ")[0].split(",")
            coords[letterA] = (letterB, int(relx), int(rely))
        elif "is between" in ins:
            letterA = ins.split(" is between ")[0].strip()
            letterB = ins.split(" is between ")[1].split(" and ")[0].strip()
            letterC = ins.split(" is between ")[1].split(" and ")[1].strip()
            coords[letterA] = [letterB, letterC]

    def resolveRelatives(letter):
        nonlocal coords
        if letter not in coords.keys():
            return (None, None)
        if type(coords[letter]) is tuple and len(coords[letter]) == 2:
            return coords[letter]
        elif len(coords[letter]) == 2:
            x0, y0 = resolveRelatives(coords[letter][0])
            x1, y1 = resolveRelatives(coords[letter][1])
            if x0 is None or x1 is None or y0 is None or y1 is None:
                return (None, None)
            coords[letter] = (min(x1, x0) + abs(x1-x0)//2, min(y1, y0) + abs(y1-y0)//2)
            return coords[letter]
        else:
            x, y = resolveRelatives(coords[letter][0])
            if x is None or y is None:
                return (None, None)
            coords[letter] = (coords[letter][1] + x, coords[letter][2] + y)
            return coords[letter]
            
    # recursively resolve all letters
    for k, v in coords.items():
        if len(v) != 2 or type(v) is list:
            resolveRelatives(k)

    return coords


if __name__ == "__main__":
    assert solve_part1(parse("example.txt"))["SHOVEL"] == (10185,13797)
    print(solve_part1(parse("input.txt"))["SHOVEL"])
    print(solve_part1(parse("input.txt"))["X"])
