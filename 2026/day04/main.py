from functools import lru_cache
import tqdm
import math
import os
from heapq import *

def parse(filename: str) -> list[str]:
    lines = []
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        for line in fd.readlines():
            lines.append(line.strip())
        return lines


def solve_part1(barcodes: list[str]) -> int:
    """
    Args:
      barcodes: list[str] each consisting of ('r', 'o', 'y', 'g', 'b', 'v') or ('?')

    Returns:

    """

    def shortest_substring(b: str, k: int) -> str:
        N = len(b)
        # sliding window approach
        L = 0
        for R in range(1, N):
            if R-L > k: return b # pruning
            if b[L] != b[R]: continue
            pattern = b[L:R]
            repeat = math.ceil(len(b) / (R-L))
            if b in pattern*repeat:
                return pattern
        return b

    @lru_cache()
    def replace(i: int, barcode: str, candidates: set = {'r','o','y','g','b','v'}):
        if i >= len(barcode):
            return [barcode]
        res = list()
        if barcode[i] != '?':
            res += replace(i+1, barcode)
        else:
            for c in candidates:
                res += replace(i+1, barcode[:i] + c + barcode[i+1:])
        return res

    res = 0

    for barcode in tqdm.tqdm(barcodes):
        if '?' in barcode:
            minPatternLen = len(barcode)
            minPattern = barcode
            for b in replace(0, barcode):
                shortest = shortest_substring(b, k=minPatternLen)
                if len(shortest) < minPatternLen:
                    minPatternLen = len(shortest)
                    minPattern = shortest
            shortest = minPattern
        else:
            shortest = shortest_substring(barcode, k=len(barcode))

        res += len(shortest)

    return res

def solve_part2(barcodes: list[str]) -> int:
    barcode = ""
    for s in barcodes:
        barcode += s

    def barcodeIsIncluded(b, candidate):
        return all(x == y for x, y in zip(b, candidate) if x != '?' and y != '?')

    def shortest_substring(b: str) -> str | None:
        N = len(b)
        # sliding window approach
        L = 0
        for R in range(1, N):
            pattern = b[L:R]
            repeat = math.ceil(len(b) / (R-L))
            if barcodeIsIncluded(b, pattern*repeat):
                return pattern
        return None

    return len(shortest_substring(barcode))

if __name__ == "__main__":
    assert solve_part1(parse("example.txt")) == 16
    print(solve_part1(parse("input.txt")))
    assert solve_part2("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r") == 16
    print(solve_part2(parse("input.txt")))
