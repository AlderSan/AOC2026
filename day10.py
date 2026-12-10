from aocd import get_data
import sys
from pathfinding.core.diagonal_movement import DiagonalMovement
from pathfinding.core.grid import Grid
from pathfinding.core.graph import Graph
from pathfinding.core.node import GraphNode
from pathfinding.finder.a_star import AStarFinder

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=10, year=2026)

test_input = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""


class MultiGridNode(GraphNode):
    def __init__(self, positions):
        # state_id must be a unique hashable key (like a tuple)
        super().__init__(node_id=positions)
        self.positions = positions  # e.g., ((x1, y1), (x2, y2))

class MultiGridGraph(Graph):
    """Manages transitions across multiple 2D grids simultaneously."""
    def __init__(self, grids):
        super().__init__(nodes=[], edges=[], bi_directional=False)
        self.grids = grids
        self.height = len(grids[0])
        self.width = len(grids[0][0])

    def node(self, positions):
        """Lazily creates and registers states in self.nodes."""
        if positions not in self.nodes:
            self.nodes[positions] = MultiGridNode(positions)
        return self.nodes[positions]

    def is_walkable(self, grid_idx, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grids[grid_idx][y][x] == 1
        return False

    def neighbors(self, node, diagonal_movement=None):
        """Generates valid next states for Up, Down, Left, Right inputs."""
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        valid_neighbors = []

        for dx, dy in directions:
            next_positions = []
            moved = False

            for i, (x, y) in enumerate(node.positions):
                nx, ny = x + dx, y + dy
                if self.is_walkable(i, nx, ny):
                    next_positions.append((nx, ny))
                    moved = True
                else:
                    next_positions.append((x, y))

            if moved:
                valid_neighbors.append(self.node(tuple(next_positions)))

        return valid_neighbors

    def calc_cost(self, node_a, node_b, weighted=False):
        return 1.0

    def cleanup(self):
        """Resets pathfinding attributes across all registered states."""
        for node in self.nodes.values():
            node.g = 0
            node.h = 0
            node.f = 0
            node.opened = 0
            node.closed = False
            node.parent = None
    
class MultiGridAStarFinder(AStarFinder):
    """Custom A* finder that computes heuristics and costs from node.positions."""
    def apply_heuristic(self, node, end, heuristic=None, graph=None):
        """Overrides Finder.apply_heuristic() to avoid accessing node.x and node.y."""
        return max(
            abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
            for p1, p2 in zip(node.positions, end.positions)
        )

    def calc_cost(self, node_a, node_b):
        """Overrides Finder.calc_cost() to avoid accessing node.x and node.y."""
        return 1.0
  
def input_into_regions(input:str) -> list[list[str]]:
    regions = input.split("\n\n")
    output = []
    for region in regions:
        split_region = region.split("\n")
        output.append(split_region)
    return output

def regions_into_blocks(list_of_regions: list[list[str]]) -> list[list[str]]:
    new_list_of_regions = []
    for region in list_of_regions:
        new_list_of_regions.append(region_into_blocks(region))
    return new_list_of_regions

def region_into_blocks(region: list[str]) -> list[list[str]]:
    list_of_blocks = []
    previous_i = 0
    for i, c in enumerate(region[1]):
        block = []
        if c == "#" and i > 0:
            if all(region[r][i] == "#" for r in range(len(region))):
                for r in range(len(region)):
                    block.append(region[r][previous_i:i+1])
                previous_i = i
                list_of_blocks.append(block)
    return list_of_blocks

def build_matrix(block:list[str]) -> tuple[list[list[int]], tuple[int,int], tuple[int,int]]:
    matrix = []
    start = (0,0)
    end = (0,0)
    for r_i, row in enumerate(block):
        m_row = []
        for c_i, char in enumerate(row):
            if char == "#":
                m_row.append(0)
            elif char == ".":
                m_row.append(1)
            elif char == "@":
                m_row.append(1)
                start = (c_i, r_i) #reverse order for solver
            elif char == "S":
                m_row.append(1)
                end = (c_i, r_i) #reverse order for solver
        matrix.append(m_row)
    return matrix, start, end
            
def matrix_solver(matrix, start, end) -> int:
    grid = Grid(matrix=matrix)
    grid_start = grid.node(start[0],start[1])
    grid_end = grid.node(end[0],end[1])

    finder = AStarFinder(diagonal_movement=DiagonalMovement.never)
    path, runs = finder.find_path(grid_start, grid_end, grid)
    print(grid.grid_str(path=path, start=start, end=end))
    return len(path) - 1

def multi_matrix_solver(region) -> int:
    for row in region:
        print(row)
    blocks = region_into_blocks(region)
    list_of_matrix = []
    list_of_starts = []
    list_of_ends = []
    for block in blocks:
        m, s, e = build_matrix(block)
        list_of_matrix.append(m)
        list_of_starts.append(s)
        list_of_ends.append(e)
    
    graph = MultiGridGraph(grids=list_of_matrix)
    
    start_node = graph.node(tuple(list_of_starts))
    end_node = graph.node(tuple(list_of_ends))

    finder = MultiGridAStarFinder()
    path, runs = finder.find_path(start_node, end_node, graph)
    if path:
        print(f"Solved in {len(path) - 1} moves ({runs} iterations):")
    else:
        print("No synchronized path found.")
    return len(path) - 1

def solve_all_input_separate(input:str) -> int:
    list_of_regions = input_into_regions(input)
    list_of_regions_blocks = regions_into_blocks(list_of_regions)
    total = 1
    for region in list_of_regions_blocks:
        region_total = 0
        for block in region:
            m, s, e = build_matrix(block)
            region_total += matrix_solver(m, s, e)
        total *= region_total
    return total

def solve_all_input_simultaneously(input:str) -> int:
    list_of_regions = input_into_regions(input)
    total = 1
    for region in list_of_regions:
        region_total = multi_matrix_solver(region)
        total *= region_total
    return total

def print_regions(list_of_regions:list[list[str]]) -> None:
    for region in list_of_regions:
        for block in region:
            for row in block:
                print(row)               
            print("\n")
        print("\n\n")
    return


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
    
    if run_part == 1:
        solution = solve_all_input_separate(input)
    elif run_part == 2:
        solution = solve_all_input_simultaneously(input)
    return print(solution)
        
solver(run_type, run_part)