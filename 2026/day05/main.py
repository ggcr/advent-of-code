import sys
from decimal import DivisionByZero
import os


def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        line = fd.readline().strip()
        return [l[1:-1] for l in line.split(" ")]


def update_screen(btn, screen):
    if btn[0] == "/":  # div
        try:
            denom = int(btn[1:])
            return int(screen // denom)
        except DivisionByZero:
            return screen
    elif btn[0] == "*":  # mult
        op = int(btn[1:])
        return screen * op
    elif btn == "bksp":
        if screen < 10:
            return 0
        else:
            return screen // 10
    elif "->" in btn:
        op1, op2 = btn.split("->")
        return int(str(screen).replace(op1, op2))
    elif btn == "oct":
        return int(oct(screen)[2:])
    else:
        return screen * 10 + int(btn)


def solve_part1(buttons: list[str]) -> int:
    """
    Args:
      buttons: list[str] buttons on the fancy microwave

    Returns:
    """

    def f(screen: int = 0, applied_ops: int = 0):
        if applied_ops >= 3:
            return {screen}
        results = set()
        for btn in buttons:
            res = f(update_screen(btn, screen), applied_ops + 1)
            results = results.union(res)
        return results

    results = f(0)

    return sum(results)


def solve_part2(buttons: list[str]) -> int:
    """
    Args:
      buttons: list[str] buttons on the fancy microwave

    Returns:
    """
    sys.setrecursionlimit(10000) # :(

    results = set()

    def f(screen: int = 0):
        if screen >= 10000:
            return
        results.add(screen)
        for btn in buttons:
            new_s = update_screen(btn, screen)
            # allow incremental updates
            if new_s > screen:
                f(new_s)
            # allow decremental updates, if new screen not computed yet
            if (new_s < screen and new_s not in results):
                f(new_s)

    f(0)

    return sum(results)


if __name__ == "__main__":
    assert solve_part1(parse("example.txt")) == 4268
    print(solve_part1(parse("input.txt")))
    assert solve_part2(parse("example.txt")) == 35332647
    print(solve_part2(parse("input.txt")))
