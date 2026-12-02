from aocd import get_data
from collections import Counter
import sys

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=1, year=2026)

test_input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

#input into list of IDs
def input_to_id_list(input: str) -> list[str]:
    return input.splitlines()

#list of IDs into (unique ID, # of occurances), sorted
def count_uniques(input: list[str]) -> list[tuple[str, int]]:
    unique_list = Counter(input).most_common()
    return unique_list

#multiply IDs
def calc_ids_most_common (input:list[tuple[str, int]]) -> int:
    result = int(input[0][0]) * int(input[1][0]) * int(input[2][0])
    return result

def calc_ids_least_common (input:list[tuple[str, int]]) -> int:
    least_common = input[:-4:-1]
    result = int(least_common[0][0]) * int(least_common[1][0]) * int(least_common[2][0])
    return result

#primary function
def solver(run_type: str, run_part: int) -> None:
    input = "incorrect type"
    solution = "incorrect part"

    if run_type == "test":
        input = test_input
    elif run_type == "puzzle":
        input = puzzle_input
    else:
        return print(input)
    
    id_list = input_to_id_list(input)
    unique_list = count_uniques(id_list)

    if run_part == 1:
        solution = calc_ids_most_common(unique_list)
    elif run_part == 2:
        solution = calc_ids_least_common(unique_list)
    return print(solution)
        
solver(run_type, run_part)
