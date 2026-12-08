from aocd import get_data
import sys
from collections import defaultdict

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=6, year=2026)


test_input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
#(light id) - (list of connected lights)

test_coords = {1:(11,20),
               2:(10,22),
               3:(12,20)}

puzzle_coords = {1:(47,30),
               2:(29,59),
               3:(56,35)}

def build_connections_list(input:str) -> list[tuple[int,int]]:
    conns = input.splitlines()
    connections_list = []
    for conn in conns:
        A, B = conn.split("-",1)
        B = B.split(",")
        for b in B:
            connections_list.append([int(A), int(b)])
    return connections_list

def edges_to_2d_grid(edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = defaultdict(set)
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    # 1. Pick a corner node (degree 2) as top-left (0, 0)
    corners = [n for n, nbrs in adj.items() if len(nbrs) == 2]
    start = min(corners)

    # 2. Walk along the top edge until reaching the next corner (degree 2)
    nbrs = sorted(adj[start])
    top_row = [start, nbrs[0]]
    visited = set(top_row)
    while len(adj[top_row[-1]]) != 2:
        nxt = next(
            n for n in adj[top_row[-1]]
            if n not in visited and len(adj[n]) <= 3
        )
        top_row.append(nxt)
        visited.add(nxt)

    # 3. Fill subsequent rows by finding each cell's single unvisited neighbor below
    grid = [top_row]
    cols = len(top_row)
    while len(visited) < len(adj):
        prev_row = grid[-1]
        new_row = []
        for c in range(cols):
            above = prev_row[c]
            below = next(n for n in adj[above] if n not in visited)
            new_row.append(below)
            visited.add(below)
        grid.append(new_row)
    return grid


def get_symmetries(grid: list[list[int]]) -> list[list[list[int]]]:
    syms = []
    curr = grid
    for _ in range(4):
        syms.append(curr)
        syms.append([row[::-1] for row in curr]) #flip horizontal
        curr = [list(row) for row in zip(*curr[::-1])] #rotate 90
    return syms

def solve_anchored_coordinates(edges: list[tuple[int, int]],anchors: dict[int, tuple[int, int]]) -> dict[int, tuple[int, int]]:
    base_grid = edges_to_2d_grid(edges)
    ref_node, (ref_x, ref_y) = next(iter(anchors.items())) #pulls first anchor

    for g in get_symmetries(base_grid):
        # Find where the reference anchor sits in this orientation
        ref_r, ref_c = next(
            (r, c)
            for r, row in enumerate(g)
            for c, val in enumerate(row)
            if val == ref_node
        )

        # Map row/col offsets to (x, y) coordinates (column -> x, row -> y)
        coords = {
            val: (ref_x + (c - ref_c), ref_y + (r - ref_r))
            for r, row in enumerate(g)
            for c, val in enumerate(row)
        }

        # Return the orientation where all anchors match
        if all(coords.get(node) == target for node, target in anchors.items()):
            return dict(sorted(coords.items()))

    raise ValueError("No valid grid orientation")



#primary run function
def solver(run_type: str, run_part: int) -> None:
    input = "incorrect type"
    solution = "incorrect part"

    if run_type == "test":
        input = test_input
        coords = test_coords
        node = 7
    elif run_type == "puzzle":
        input = puzzle_input
        coords = puzzle_coords
        node = 2026
    else:
        return print(input)
    
    if run_part == 1:
        edges = build_connections_list(input)
        grid = edges_to_2d_grid(edges)
        solution = "middle value: " + str(grid[len(grid) // 2][len(grid[0]) // 2])

    elif run_part == 2:
        edges = build_connections_list(input)
        result = solve_anchored_coordinates(edges, coords)
        solution = "node " + str(node) + ": " + str(result[node])
    return print(solution)
        

solver(run_type, run_part)

