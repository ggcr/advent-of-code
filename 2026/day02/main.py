from dataclasses import dataclass
import os

PATTERN = ['r', 'o', 'y', 'g', 'b', 'v']

def parse(filename: str) -> str:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        for line in fd.readlines():
            return line.strip()
    raise ValueError()

@dataclass
class Node:
    val: str
    child: "Node | None" = None

def solve_part1(programme: str) -> int:
    """
    Args:
      programme: list[str]: A line of colors "obbvb"

    Returns:
      distance
    """

    nr = Node('r')
    no = Node('o')
    ny = Node('y')
    ng = Node('g')
    nb = Node('b')
    nv = Node('v')

    nr.child = no
    no.child = ny
    ny.child = ng
    ng.child = nb
    nb.child = nv
    nv.child = nr

    head = nr
    curr = head

    assert curr.val == 'r', "Starting waypoint is not red"

    cumDist = 0

    for nextColor in programme:

        curr = curr.child
        cumDist += 1

        while curr.val != nextColor:
            curr = curr.child
            cumDist += 1

    return cumDist

def solve_part2(programme: str) -> int:
    """
    Args:
      programme: list[str]: A line of colors "obbvb"

    Returns:
      distance
    """
    nr = Node('r')
    no = Node('o')
    ny = Node('y')
    ng = Node('g')
    nb = Node('b')
    nv = Node('v')

    nr.child = no
    no.child = ny
    ny.child = ng
    ng.child = nb
    nb.child = nv
    nv.child = nr

    head = nr

    def computeDistance(current: Node, destination: str) -> (Node, int):
        dist = 0
        current = current.child
        dist += 1
        while current.val != destination:
            current = current.child
            dist += 1
        return current, dist

    def computeFurthestDistance(current: Node, avail: list[str]) -> (Node, int):
        maxDist = 0
        maxNode = None
        for nextColor in set(avail):
            nextNode, d = computeDistance(current, nextColor)
            if d > maxDist:
                maxDist = d
                maxNode = nextNode
        return maxNode, maxDist

    cumDist = 0

    programme = list(programme)
    curr = head
    while len(programme) > 0:
        nextNode, d = computeFurthestDistance(curr, programme)
        del programme[programme.index(nextNode.val)]
        curr = nextNode
        cumDist += d

    return cumDist

if __name__ == "__main__":
    assert solve_part1(parse("example.txt")) == 16
    assert solve_part1("roygbv") == 11
    assert solve_part1("vbgyor") == 30
    assert solve_part1("vvvvvv") == 35
    print(solve_part1(parse("input.txt")))
    assert solve_part2("rybryb") == 32
    print(solve_part2(parse("input.txt")))
