from functools import cache
import tqdm
import math
from dataclasses import dataclass
import os


def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        return fd.readlines()


def build_grid(forest: list[str]) -> set:
    trees = set()
    for x in range(len(forest)):
        for y in range(len(forest[0])):
            if forest[x][y] == "#":
                trees.add((x, y))
    return trees


def solve_part1(forest: list[str]) -> int:
    """
    Args:
      forest: list[str] grid of trees # and ground .

    Returns:
      number of trees
    """
    trees = build_grid(forest)
    N = len(forest)

    Nsquares = 0

    def countTrees(starting: (int, int), step: int = 1):
        nonlocal Nsquares
        x, y = starting  # garanteed to be a tree
        if x + step > N or y + step > N:
            return
        square = [
            (x       , y       ), 
            (x + step, y       ), 
            (x       , y + step), 
            (x + step, y + step)
        ]
        if all([(i, j) in trees for i, j in square]):
            Nsquares += 1

        countTrees(starting, step + 1)

    for x in range(len(forest)):
        for y in range(len(forest[0])):
            if forest[x][y] == "#":
                countTrees((x, y))

    return Nsquares

def solve_part2(forest: list[str]) -> int:
    """
    Args:
      forest: list[str] grid of trees # and ground .

    Returns:
      number of trees
    """

    # basic properties of the square:
    # all sides are equal
    trees = build_grid(forest)

    Nsquares = 0

    triangles = list() # (A, B, C)

    def angle(a, b, c):
        """ Taken from the internet """
        ang = math.degrees(
            math.atan2(c[1] - b[1], c[0] - b[0])
            - math.atan2(a[1] - b[1], a[0] - b[0])
        )
        ang = ang + 360 if ang < 0 else ang
        return 360 - ang if ang > 180 else ang

    def is_isosceles(A, B, C):
        # two equal sides
        return (
            math.dist(A, B) == math.dist(A, C) or
            math.dist(B, A) == math.dist(B, C) or
            math.dist(C, A) == math.dist(C, B)
        )


    """ find (B & C) such that:
      - angle(A, B) == angle(A, C) == 90
      - isosceles -> two sides are equal
    """
    trees = list(trees)
    for i in tqdm.tqdm(range(len(trees) - 2)):
        A = trees[i]
        for j in range(i, len(trees) - 1):
            B = trees[j]
            if B == A: continue
            for k in range(j, len(trees)):
                C = trees[k]
                if B == C: continue
                if ((angle(A, B, C) == 90.0 or angle(B, A, C) == 90.0 or angle(A, C, B) == 90.0) and is_isosceles(A, B, C)):
                    triangles.append((A, B, C))

    squares = set()
    # find two triangles sharing two points
    for i in tqdm.tqdm(range(len(triangles))):
        A, B, C = triangles[i]
        for j in range(i, len(triangles)):
            t2 = triangles[j]
            def check(A, B, C, t2):
                if A in t2 and B in t2:
                    D = [p for p in t2 if p != A and p != B][0]
                    if math.dist(A, B) == math.dist(C, D):
                        # check that the square does not exists already
                        for s in squares:
                            if A in s and B in s and C in s and D in s: 
                                return False
                        return D
                return False

            if D := check(A, B, C, t2):
                squares.add((A, B, C, D))
                Nsquares += 1
            elif D := check(A, C, B, t2):
                squares.add((A, B, C, D))
                Nsquares += 1
            elif D := check(B, C, A, t2):
                squares.add((A, B, C, D))
                Nsquares += 1

    return Nsquares

if __name__ == "__main__":
    assert solve_part1(parse("example_part1.txt")) == 1
    print(solve_part1(parse("input.txt")))
    assert solve_part2(parse("example_part2.txt")) == 6
    print(solve_part2(parse("input.txt")))
