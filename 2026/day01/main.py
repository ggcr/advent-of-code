import math
from collections import Counter
import os


def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        return fd.readlines()


def solve_part1(ids: list[str], topK: int = 3) -> int:
    """
    Args:
      ids: list[str]: List of component ids (contraptions, gizmos, and apparatuses)
      topK: Optional[int]: Top K most common elements to return

    Returns:
      TopK most common ids multiplied
    """
    ids: list[int] = [int(_id) for _id in ids]
    freqs = Counter(ids)
    most_common = dict(sorted(freqs.items(), key=lambda item: item[1], reverse=True))
    return math.prod(list(most_common.keys())[:topK])


def solve_part2(ids: list[str], topK: int = 3) -> int:
    """
    Args:
      ids: list[str]: List of component ids (contraptions, gizmos, and apparatuses)
      topK: Optional[int]: Top K most common elements to return

    Returns:
      TopK LEAST common ids multiplied
    """
    ids: list[int] = [int(_id) for _id in ids]
    freqs = Counter(ids)
    least_common = dict(sorted(freqs.items(), key=lambda item: item[1]))
    return math.prod(list(least_common.keys())[:topK])


if __name__ == "__main__":
    assert solve_part1(parse("example.txt")) == 186276
    print(solve_part1(parse("input.txt")))
    assert solve_part2(parse("example.txt")) == 193050
    print(solve_part2(parse("input.txt")))
