import os


def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        grid = []
        for line in fd.readlines():
            grid.append(list(line.strip()))
        return grid


def solve_part1(grid: list[str]) -> int:
    """
    F -> If has no conns UP, LEFT
    J -> If has no conns DOWN, RIGHT
    L -> If has no conns DOWN, LEFT
    7 -> If has no conns UP, RIGHT
    """
    coords = dict()
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            coords[(x, y)] = grid[x][y]

    def k(x: int, y: int, direction: tuple):
        nonlocal coords
        # repeatedly applies same inc until something is found
        if (x, y) not in coords:
            return "0"
        if coords[(x, y)] == '#':
            return "0"
        if coords[(x, y)] not in {'.'}:
            return coords[(x, y)]

        return k(x + direction[0], y + direction[1], direction)

    def kl(x: int, y: int, direction: tuple, steps: int = 0):
        nonlocal coords
        # repeatedly applies same inc until something is found
        # return what's found and the length of it
        if (x, y) not in coords:
            return "0", -1
        if coords[(x, y)] == '#':
            return "0", -1
        if coords[(x, y)] not in {'.'}:
            return coords[(x, y)], steps

        return kl(x + direction[0], y + direction[1], direction, steps + 1)

    def traceUp(x: int, y: int, steps: int = 0):
        nonlocal coords
        # repeatedly applies same inc until something is found
        # return what's found and the length of it
        if (x, y) not in coords:
            return False, None
        if coords[(x, y)] == '#':
            return False, None
        if coords[(x, y)] in {'|', 'F', '7'}:
            return coords[(x, y)], steps
        return traceUp(x + 1, y, steps + 1)

    def traceDown(x: int, y: int, steps: int = 0):
        nonlocal coords
        # repeatedly applies same inc until something is found
        # return what's found and the length of it
        if (x, y) not in coords:
            return False, None
        if coords[(x, y)] == '#':
            return False, None
        if coords[(x, y)] in {'|', 'L', 'J'}:
            return coords[(x, y)], steps
        return traceUp(x + 1, y, steps + 1)

    def isCornered(i: int, j: int):
        nonlocal coords
        up = (i-1, j)
        down = (i+1, j)
        left = (i, j-1)
        right = (i, j+1)

        if up not in coords or coords[up] == "#":
            if left not in coords or coords[left] == "#":
                return True
            elif right not in coords or coords[right] == "#":
                return True

        if down not in coords or coords[down] == "#":
            if left not in coords or coords[left] == "#":
                return True
            elif right not in coords or coords[right] == "#":
                return True

        return False


    def canBeTriangulated(i: int, j: int):
        nonlocal coords
        up = (i-1, j)
        down = (i+1, j)
        left = (i, j-1)
        right = (i, j+1)

        if up not in coords or coords[up] == "#":
            if left not in coords or coords[left] == "#":
                return True
            elif right not in coords or coords[right] == "#":
                return True

        if down not in coords or coords[down] == "#":
            if left not in coords or coords[left] == "#":
                return True
            elif right not in coords or coords[right] == "#":
                return True

        return False


    def f(i: int, j: int):
        nonlocal coords

        up = (-1, 0)
        down = (+1, 0)
        left = (0, -1)
        right = (0, +1)

        traceUp, stepsUp = kl(i, j, up)
        traceDown, stepsDown = kl(i, j, down)
        traceLeft, stepsLeft = kl(i, j, left)
        traceRight, stepsRight = kl(i, j, right)

        if isCornered(i, j):
            if traceUp in "|7F":
                coords[(i, j)] = "J" if (i,j-1) in coords and coords[(i,j-1)] != "#" else "L"
                print(f"SUCCESS! {(i, j)} = {coords[i, j]}")
                return 1
            elif traceDown in "|LJ":
                coords[(i, j)] = "7" if (i,j-1) in coords and coords[(i,j-1)] != "#" else "F"
                print(f"SUCCESS! {(i, j)} = {coords[i, j]}")
                return 1
            elif traceLeft in "-LF":
                coords[(i, j)] = "7" if (i+1,j) in coords and coords[(i+1,j)] != "#" else "J"
                print(f"SUCCESS! {(i, j)} = {coords[i, j]}")
                return 1
            elif traceRight in "-7J":
                coords[(i, j)] = "F" if (i+1,j) in coords and coords[(i+1,j)] != "#" else "L"
                print(f"SUCCESS! {(i, j)} = {coords[i, j]}")
                return 1
        elif traceLeft == "-" and traceRight == "-":
            coords[(i, j)] = "-"
            print(f"SUCCESS! {(i, j)} = {coords[i, j]}")
            return 1
        elif traceUp == "|" and traceDown == "|":
            coords[(i, j)] = "|"
            print(f"SUCCESS! {(i, j)} = {coords[i, j]}")
            return 1 
        else: # can be triangulated
            if traceLeft in "0|" and traceUp in "|7F" and traceDown in "0" and traceRight in "7J":
                coords[(i, j)] = ""
                print(f"SUCCESS! {(i, j)} = {coords[i, j]}")
                return 1 



        return 0 # no changes applied
        

    for x in range(len(grid)):
        for y in range(len(grid[0])):
            print(coords[(x, y)], end="")
        print()

    while True:
        totalChanges = 0
        changed = set()
        for key, _ in coords.items():
            if coords[*key] != ".":
                continue

            res = f(*key)
            if res:
                changed.add(key)
            totalChanges += res

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if (x, y) in changed:
                    print(f"\033[94m{coords[(x, y)]}\033[0m", end="")
                else:
                    print(coords[(x, y)], end="")
            print()

        print(f"Total Changes: {totalChanges}")

        input("Ok? ")
        print()

        


if __name__ == "__main__":
    assert solve_part1(parse("example2.txt")) == 0
