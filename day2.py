from aocd import get_data
from collections import Counter
import sys

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=2, year=2026)

test_input = "roygbvroygbvroygbv"

#lookup matrix for distances to next color from each color
next_distance = {
    "r": {
        "r": 6,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    },
    "o": {
        "r": 5,
        "o": 6,
        "y": 1,
        "g": 2,
        "b": 3,
        "v": 4
    },
    "y": {
        "r": 4,
        "o": 5,
        "y": 6,
        "g": 1,
        "b": 2,
        "v": 3
    },
    "g": {
        "r": 3,
        "o": 4,
        "y": 5,
        "g": 6,
        "b": 1,
        "v": 2
    },
    "b": {
        "r": 2,
        "o": 3,
        "y": 4,
        "g": 5,
        "b": 6,
        "v": 1
    },
    "v": {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
    }
}

def calc_steps(instructions:str) -> int:
    total_distance = 0
    last_waypoint = "r"
    for step in instructions:
        total_distance += next_distance[last_waypoint][step]
        last_waypoint = step
    return total_distance

def create_longest_order(instructions:str) -> str:
    new_instr = ""
    counts = dict(Counter(instructions))
    custom_order = ["r","v","b","g","y","o"]
    order_map = {k: i for i, k in enumerate(custom_order)}
    sorted_counts = dict(sorted(counts.items(), key=lambda item: order_map.get(item[0], float('inf'))))
    for letter in sorted_counts:
        while sorted_counts[letter] > 0:
            sorted_counts[letter] -= 1
            new_instr += letter
    return new_instr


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
        solution = calc_steps(input)
    elif run_part == 2:
        solution = calc_steps(create_longest_order(input))
    return print(solution)
        
solver(run_type, run_part)
