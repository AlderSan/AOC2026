from aocd import get_data
import sys
import networkx as nx
from ortools.sat.python import cp_model
import matplotlib.pyplot as plt

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=9, year=2026)

test_input = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""


def build_grid(input:str) -> list[list[str]]:
    rows = input.splitlines()
    grid = []
    for row in rows:
        grid.append(list(row))
    return grid

def solve_grid(grid:list[list[str]]) -> list[list[str]]:
    solved_grid = grid
    changes = 1
    while changes != 0:
        changes = 0
        #logic for finding traces
        #each trace change, change += 1
        for r_i, row in enumerate(grid):
                for c_i, char in enumerate(row):
                    if char == ".":
                        #find nearby traces
                        if c_i == 0:
                            west = "#"
                        else:
                            west = row[c_i - 1]
                        if r_i == 0:
                            north = "#"
                        else:
                            north = grid[r_i - 1][c_i]
                        if c_i == len(row) - 1:
                            east = "#"
                        else:
                            east = row[c_i + 1]
                        if r_i == len(grid) - 1:
                            south = "#"
                        else:
                            south = grid[r_i + 1][c_i]
                        
                        #check for F
                        if (((west in ["#","7","J","|"]) and 
                            (north in ["#","L","J","-"])) or
                            ((east in ["7","J","-"]) and
                             (south in ["L","J","|"]) and not
                             (west in ["L","F","-"]) and not
                             (north in ["7","F","|"]))):
                            solved_grid[r_i][c_i] = "F"
                            changes += 1
                        #check for 7
                        elif (((east in ["#","F","L","|"]) and 
                              (north in ["#","L","J","-"])) or
                              ((west in ["F","L","-"]) and
                               (south in ["L","J","|"]) and not
                               (east in ["J","7","-"]) and not
                               (north in ["7","F","|"]))):
                            solved_grid[r_i][c_i] = "7"
                            changes += 1
                        #check for L
                        elif (((west in ["#","7","J","|"]) and 
                              (south in ["#","F","7","-"])) or
                              ((east in ["7","J","-"]) and
                               (north in ["F","7","|"]) and not
                               (west in ["L","F","-"]) and not
                               (south in ["L","J","|"]))):
                            solved_grid[r_i][c_i] = "L"
                            changes += 1
                        #check for J
                        elif (((east in ["#","L","F","|"]) and 
                              (south in ["#","F","7","-"])) or
                              ((west in ["F","L","-"]) and
                               (north in ["F","7","|"]) and not
                               (east in ["J","7","-"]) and not
                               (south in ["L","J","|"]))):
                            solved_grid[r_i][c_i] = "J"
                            changes += 1
                        #check for |
                        else:
                            if(r_i > 0 and r_i < len(grid) - 1):
                                if ((north in ["F","7","|"] and
                                    south in ["L", "J","|"]) or
                                    (east in ["#","L","F","|"] and
                                    west in ["#","7","J","|"])):
                                        solved_grid[r_i][c_i] = "|"
                                        changes += 1
                        #check for -
                            if (c_i > 0 and c_i < len(row) - 1):
                                if ((west in ["F","L","-"] and
                                     east in ["7", "J","-"]) or
                                    (north in ["#","L","J","-"] and
                                    south in ["#","F","7","-"])):
                                        solved_grid[r_i][c_i] = "-"
                                        changes += 1
    return solved_grid

def calculate_printing_time(grid:list[list[str]]) -> int:
    values = {
        "|" : 2,
        "-" : 3,
        "F" : 5,
        "7" : 7,
        "L" : 11,
        "J" : 13
    }
    printing_time = 0
    for r_i, row in enumerate(grid):
        for c_i, char in enumerate(row):
            char_value = values[char]if char in values else 0
            printing_time += char_value * (1 + r_i + (c_i * 1000))
    return printing_time

#part 2 - solving entire grid

#setup for cp_model
directions_to_symbol = {
    frozenset(["U", "D"]): "|",
    frozenset(["L", "R"]): "-",
    frozenset(["D", "R"]): "F",
    frozenset(["D", "L"]): "7",
    frozenset(["U", "R"]): "L",
    frozenset(["U", "L"]): "J",
}

symbol_to_directions = {v: k for k,v in directions_to_symbol.items()}

#solve entire grid
def full_solve_grid(grid:list[list[str]]) -> list[list[str]] | None:
    rows = len(grid)
    cols = len(grid[0])
    model = cp_model.CpModel()

    # 1. Create boolean edge variables between adjacent valid cells
    # h_edges[(r, c)] connects (r, c) <-> (r, c + 1)
    # v_edges[(r, c)] connects (r, c) <-> (r + 1, c)
    h_edges = {}
    v_edges = {}
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":  # Optional blocked/wall cell
                continue
            if c + 1 < cols and grid[r][c + 1] != "#":
                h_edges[(r, c)] = model.new_bool_var(f"h_{r}_{c}")
            if r + 1 < rows and grid[r + 1][c] != "#":
                v_edges[(r, c)] = model.new_bool_var(f"v_{r}_{c}")

    # 2. Enforce Degree = 2 on every active cell & respect pre-filled symbols
    active_nodes=[]
    for r in range(rows):
            for c in range(cols):
                cell = grid[r][c]
                if cell == "#":
                    continue
                active_nodes.append((r, c))

                up = v_edges.get((r - 1, c))
                down = v_edges.get((r, c))
                left = h_edges.get((r, c - 1))
                right = h_edges.get((r, c))

                conns = [e for e in (up, down, left, right) if e is not None]
                # Every cell must have degree 2 (prevents dead ends and T-junctions)
                model.add(sum(conns) == 2)

                # If cell already has a fixed pipe symbol, lock its edges
                if cell in symbol_to_directions:
                    req = symbol_to_directions[cell]
                    for direction, edge_var in [
                        ("U", up),
                        ("D", down),
                        ("L", left),
                        ("R", right),
                    ]:
                        if edge_var is not None:
                            model.add(edge_var == (1 if direction in req else 0))
                        elif direction in req:
                            raise ValueError(
                                f"Impossible boundary pipe {cell} at {(r, c)}"
                            )

    # 3. Solve iteratively, adding NetworkX sub-tour cuts until 1 loop remains
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 8  # Use multi-core CPU

    while True:
        status=solver.Solve(model)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return None #no valid loop exists

        #build networkx graph from active solver edges
        G = nx.Graph()
        G.add_nodes_from(active_nodes)
        for (r, c), var in h_edges.items():
            if solver.Value(var) == 1:
                G.add_edge((r,c), (r, c+1))
        for (r, c), var in v_edges.items():
            if solver.Value(var) == 1:
                G.add_edge((r, c), (r + 1, c))

        components = list(nx.connected_components(G))
        if len(components) == 1:
            #solved! convert back to AOC symbols
            solved_grid = [list(row) for row in grid]
            for r, c in active_nodes:
                dirs = set()
                if G.has_edge((r, c), (r - 1, c)):
                    dirs.add("U")
                if G.has_edge((r, c), (r + 1, c)):
                    dirs.add("D")
                if G.has_edge((r, c), (r, c - 1)):
                    dirs.add("L")
                if G.has_edge((r, c), (r, c + 1)):
                    dirs.add("R")
                solved_grid[r][c] = directions_to_symbol[frozenset(dirs)]

            #draw solved with networkx
            # Graph = nx.Graph()
            # grows, gcols = len(solved_grid), len(solved_grid[0])
            # solved_nodes = [
            #     ((r,c), {"value": solved_grid[r][c]})
            #     for r in range(grows)
            #     for c in range(gcols)
            # ]
            # Graph.add_nodes_from(solved_nodes)
            # pos = {(r, c): (c,-r) for r,c in Graph.nodes()}
            # node_values = nx.get_node_attributes(Graph, "value")
            # nx.draw(Graph, pos=pos, labels=node_values, with_labels=True, node_size=0, font_size=6)
            # plt.show()
            return solved_grid

        # Sub-tour elimination: forbid any disconnected sub-loop from repeating
        for comp in components:
            boundary_edges = []
            for r,c in comp:
                for nr,nc in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]: #checks potential neighbors
                    if (nr, nc) not in comp:
                        if nr==r: # if horizontal neighbor, verify edge
                            e = h_edges.get((r, min(c, nc)))
                        else: # if vertical neighbor, verify edge
                            e = v_edges.get((min(r, nr), c))
                        if e is not None: #if there is an edge, add it to the list
                            boundary_edges.append(e)
            # At least 2 edges must cross out of this component to merge it
            model.add(sum(boundary_edges) >= 2)

#primary run function
def solver(run_type: str, run_part: int) -> None:
    input = "incorrect type"
    solution = "incorrect part"

    if run_type == "test":
        input = test_input
    elif run_type == "puzzle":
        input = puzzle_input
    else:
        return print(input)
    grid = solve_grid(build_grid(input))
    
    if run_part == 1:
        solution = calculate_printing_time(grid)
    elif run_part == 2:
        filled_grid = full_solve_grid(grid)
        if filled_grid is not None:
            solution = calculate_printing_time(filled_grid)
        else:
            solution = "Error"
    return print(solution)
        
solver(run_type, run_part)