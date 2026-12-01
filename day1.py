from aocd import get_data
from collections import Counter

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

#multiple IDs of #0, #1, #2 
def calc_ids_most_common (input:list[tuple[str, int]]) -> int:
    result = int(input[0][0]) * int(input[1][0]) * int(input[2][0])
    return result

def calc_ids_least_common (input:list[tuple[str, int]]) -> int:
    least_common = input[:-4:-1]
    result = int(least_common[0][0]) * int(least_common[1][0]) * int(least_common[2][0])
    return result

#id_list = input_to_id_list(test_input)
id_list = input_to_id_list(puzzle_input)
unique_list = count_uniques(id_list)
#results = calc_ids_most_common(unique_list)
results = calc_ids_least_common(unique_list)
print(results)

