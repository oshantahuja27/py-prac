import heapq
from collections import deque

ROADS = {
    "home": {"shop": 4, "park": 2},
    "park": {"shop": 1, "school": 7},
    "shop": {"school": 3},
    "school": {},
    "island": {},
}

MAZE = """
s.#.....
..#.###.
.##.#...
......#e
"""


def bfs(graph, start):
    seen, queue = [start], deque([start])
    while queue:
        for near in graph[queue.popleft()]:
            if near not in seen:
                seen.append(near)
                queue.append(near)
    return seen


def dfs(graph, node, seen=None):
    seen = seen if seen is not None else []
    seen.append(node)
    for near in graph[node]:
        if near not in seen:
            dfs(graph, near, seen)
    return seen


def dijkstra(graph, start, goal):
    heap, done = [(0, start, [start])], set()
    while heap:
        cost, node, path = heapq.heappop(heap)
        if node == goal:
            return cost, path
        if node in done:
            continue
        done.add(node)
        for near, step in graph[node].items():
            if near not in done:
                heapq.heappush(heap, (cost + step, near, path + [near]))
    return None


def topo_sort(needs):
    order, state = [], {}

    def visit(node):
        if state.get(node) == "open":
            raise ValueError(f"loop at {node}")
        if node in state:
            return
        state[node] = "open"
        for dep in needs.get(node, ()):
            visit(dep)
        state[node] = "done"
        order.append(node)

    for node in needs:
        visit(node)
    return order


def solve_maze(text):
    rows = text.split()
    spots = {ch: (r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in "se"}
    came = {spots["s"]: None}
    queue = deque(came)
    while queue:
        spot = queue.popleft()
        if spot == spots["e"]:
            path = []
            while spot:
                path.append(spot)
                spot = came[spot]
            return path[::-1]
        r, c = spot
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            inside = 0 <= nr < len(rows) and 0 <= nc < len(rows[0])
            if inside and rows[nr][nc] != "#" and (nr, nc) not in came:
                came[nr, nc] = spot
                queue.append((nr, nc))
    return None


if __name__ == "__main__":
    print("bfs", bfs(ROADS, "home"))
    print("dfs", dfs(ROADS, "home"))
    print("cheapest", dijkstra(ROADS, "home", "school"))
    print("order", topo_sort({"bake": ["mix", "preheat"], "mix": ["shop"], "preheat": []}))
    path = solve_maze(MAZE)
    print("maze steps", len(path) - 1)
    for r, row in enumerate(MAZE.split()):
        print("".join("o" if (r, c) in path and ch == "." else ch for c, ch in enumerate(row)))
