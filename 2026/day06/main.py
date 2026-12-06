import itertools
import math
from collections import Counter, defaultdict, deque
import os


def parse(filename: str) -> list[str]:
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), filename), "r+"
    ) as fd:
        return fd.readlines()


def build_graph(edges: list[str]) -> dict:
    graph = defaultdict(list)
    for edge in edges:
        x, ys = edge.split("-")
        for y in ys.split(","):
            x, y = int(x), int(y.strip())
            graph[x].append(y)
            graph[y].append(x)  # bidirectional
    return graph


def filterNodes(graph, degree) -> list:
    return [x for x, neighs in graph.items() if len(neighs) == degree]


def solve_part1(lights: list[str]) -> int:
    """
    Args:
      lights: list[str] instruction manual

    Returns:
    """
    graph = build_graph(lights)
    V = filterNodes(graph, 2)

    # manhattan dist
    #   for a 5x5
    #    [0,1,2,1,0]
    #    [1,2,3,2,1]
    #    [2,3,4,3,2]
    #    [1,2,3,2,1]
    #    [0,1,2,1,0]

    def bfs(graph):
        dist = {v: 0 for v in V}
        q = deque(V)
        while q:
            N = len(q)
            for _ in range(N):
                node = q.popleft()
                for nxt in graph[node]:
                    if nxt not in dist.keys():
                        q.append(nxt)
                        dist[nxt] = dist[node] + 1
        return dist

    D = bfs(graph)
    return max(D.items(), key=lambda item: item[1])[0]


def solve_part2(lights: list[str]) -> int:
    """
    Args:
      lights: list[str] instruction manual

    Returns:
    """

    graph = build_graph(lights)
    V = filterNodes(graph, 2)

    def bfs(start, graph):
        dist = {start: 0}
        q = deque([start])
        level = 0
        while q:
            N = len(q)
            for _ in range(N):
                node = q.popleft()
                for nxt in graph[node]:
                    if nxt not in dist.keys():
                        q.append(nxt)
                        dist[nxt] = dist[node] + 1
            level += 1
        return dist


    def solve(anchored_vertices: list[int]):
        # anchor vertices
        start = anchored_vertices[0]
        distStart = bfs(start, graph)
        end = max(distStart.items(), key=lambda item: item[1])[0]  # furthest vertex of start will be the opposite
        topRight, bottomLeft = [v for v in anchored_vertices if v not in [start, end]]

        # distance matrices
        distTopRight = bfs(topRight, graph)
        
        coords = {start: (20, 26)}
        q = deque([start])
        level = 0
        while q:
            N = len(q)
            for _ in range(N):
                node = q.popleft()
                for nxt in graph[node]:
                    if nxt not in coords.keys():
                        (x, y) = coords[node]
                        if distTopRight[node] > distTopRight[nxt]:
                            coords[nxt] = (x, y+1)
                        else:
                            coords[nxt] = (x+1, y)
                        q.append(nxt)
            level += 1

        print((coords[1]), (coords[2]), (coords[3]), " -> ", coords[2026])

        return coords[2026]

    for v in list(itertools.permutations(V)):
        res = solve(list(v))


if __name__ == "__main__":
    assert solve_part1(parse("example.txt")) == 6
    print(solve_part1(parse("input.txt")))
    print(solve_part2(parse("input.txt")))
