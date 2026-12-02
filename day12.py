from aocd import get_data
import sys

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=12, year=2026)

test_input = ""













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
        solution = ""
    elif run_part == 2:
        solution = ""
    return print(solution)
        
solver(run_type, run_part)