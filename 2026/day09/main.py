from collections import defaultdict
from enum import auto, Enum
import os

def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        grid = []
        for line in fd.readlines():
            grid.append(list(line.strip()))
        return grid


class State(Enum):
    BLOCKED = auto() # if has no connection
    CONNECTED = auto() # if has a connection onto it
    UNKNOWN = auto() # if it ends with "." just before going out-of-bounds

def solve_part1(grid: list[str]) -> int:
    totalChanges = 0

    coords = dict()
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            coords[(x, y)] = grid[x][y]

    def up(curr: tuple[int, int], direction: tuple = (-1,0)):
        nonlocal coords
        x, y = curr
        dx, dy = direction

        if (x + dx, y + dy) not in coords:
            return State.BLOCKED

        match coords[(x + dx, y + dy)]:
            case '#':
                return State.BLOCKED
            case 'J' | '-' | 'L':
                return State.BLOCKED
            case 'F' | '|' | '7':
                return State.CONNECTED

        return State.UNKNOWN
        
    def down(curr: tuple[int, int], direction: tuple = (+1,0)):
        nonlocal coords
        x, y = curr
        dx, dy = direction

        if (x + dx, y + dy) not in coords:
            return State.BLOCKED

        match coords[(x + dx, y + dy)]:
            case '#':
                return State.BLOCKED
            case 'J' | '|' | 'L':
                return State.CONNECTED
            case 'F' | '-' | '7':
                return State.BLOCKED

        return State.UNKNOWN
    
    def left(curr: tuple[int, int], direction: tuple = (0,-1)):
        nonlocal coords
        x, y = curr
        dx, dy = direction

        if (x + dx, y + dy) not in coords:
            return State.BLOCKED

        match coords[(x + dx, y + dy)]:
            case '#':
                return State.BLOCKED
            case 'L' | '-' | 'F':
                return State.CONNECTED
            case 'J' | '|' | '7':
                return State.BLOCKED

        return State.UNKNOWN
        
    def right(curr: tuple[int, int], direction: tuple = (0,+1)):
        nonlocal coords
        x, y = curr
        dx, dy = direction

        if (x + dx, y + dy) not in coords:
            return State.BLOCKED

        match coords[(x + dx, y + dy)]:
            case '#':
                return State.BLOCKED
            case 'L' | '|' | 'F':
                return State.BLOCKED
            case 'J' | '-' | '7':
                return State.CONNECTED

        return State.UNKNOWN

    def f(i: int, j: int):
        nonlocal coords

        _up, _down, _left, _right = up((i, j)), down((i, j)), left((i, j)), right((i, j))

        if _left == State.CONNECTED and _right == State.CONNECTED:
            coords[(i, j)] = "-"
            return 3
        elif _left == State.BLOCKED and _right == State.BLOCKED:
            coords[(i, j)] = "|"
            return 2

        if _up == State.CONNECTED and _down == State.CONNECTED:
            coords[(i, j)] = "|"
            return 2
        elif _up == State.BLOCKED and _down == State.BLOCKED:
            coords[(i, j)] = "-"
            return 3

        if _up == State.CONNECTED and _down == State.CONNECTED:
            coords[(i, j)] = "|"
            return 2

        if _up == State.BLOCKED and _left == State.BLOCKED:
            coords[(i, j)] = "F"
            return 5
        elif _up == State.CONNECTED and _left == State.CONNECTED:
            coords[(i, j)] = "J"
            return 13

        if _up == State.BLOCKED and _right == State.BLOCKED:
            coords[(i, j)] = "7"
            return 7
        elif _up == State.CONNECTED and _right == State.CONNECTED:
            coords[(i, j)] = "L"
            return 11

        if _down == State.BLOCKED and _left == State.BLOCKED:
            coords[(i, j)] = "L"
            return 11
        elif _down == State.CONNECTED and _left == State.CONNECTED:
            coords[(i, j)] = "7"
            return 7

        if _down == State.BLOCKED and _right == State.BLOCKED:
            coords[(i, j)] = "J"
            return 13
        elif _down == State.CONNECTED and _right == State.CONNECTED:
            coords[(i, j)] = "F"
            return 5

        return 0 # no changes applied

    totalChanges = 1

    while totalChanges != 0:
        totalChanges = 0
        for key, _ in coords.items():
            if coords[*key] != ".":
                continue
            totalChanges += f(*key)

    total = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if coords[(x, y)] in ".#":
                continue
            match coords[(x, y)]:
                case "|":
                    res = 2
                case "-":
                    res = 3
                case "F":
                    res = 5
                case "7":
                    res = 7
                case "L":
                    res = 11
                case "J":
                    res = 13
            total += res * (1 + x + y * 1000)

    return total


if __name__ == "__main__":
    assert solve_part1(parse("example.txt")) == 1853455
    print(solve_part1(parse("input.txt")))
