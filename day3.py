from aocd import get_data
import sys

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=3, year=2026)

test_input = """#######
#######
#######
#######
#######
#######
#######"""

#turn into list of strings
def grid_into_list(grid:str) -> list[str]:
    return grid.splitlines()

#determine if a square based off origin and distance to # on right
def is_square(grid:list[str], origin_row: int, origin_char:int, distance: int) -> bool:
    if origin_row+distance >= len(grid):
        return False
    return grid[origin_row+distance][origin_char] == "#" and grid[origin_row+distance][origin_char+distance] == "#"
    
#determine if a rotated square based off origin and distance right and down
def is_rotated_square(grid:list[str], origin_row: int, origin_char:int, dist_right: int, dist_down: int) -> bool:
    if origin_char - dist_down < 0 or origin_row + dist_right + dist_down >= len(grid):
        return False
    return grid[origin_row+dist_right][origin_char-dist_down] == "#" and grid[origin_row+dist_right+dist_down][origin_char-dist_down+dist_right]  == "#"

#for loop for each string in list -> for loop for each character in string, checking for # to the right
#of it and then checking for square
def count_squares(grid:list[str]) -> int:
    squares = 0
    for row in range(len(grid) - 1):
        for char in range(len(grid[row])):
            if grid[row][char] == "#":
                for next_char in range(char+1, len(grid[row])):   
                    if grid[row][next_char] == "#" and is_square(grid, row, char, next_char-char):
                        squares += 1
    return squares

def count_rotated_squares(grid:list[str]) -> int:
    squares = 0
    for row in range(len(grid) - 1):
        for char in range(len(grid[row]) - 1):
            if grid[row][char] == "#":
                for next_row in range(row+1, len(grid)):
                    for next_char in range(char+1, len(grid[next_row])):   
                        if grid[next_row][next_char] == "#" and is_rotated_square(grid, row, char, next_char-char, next_row-row):
                            squares += 1
    return squares
   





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

    grid_list = grid_into_list(input)
    
    if run_part == 1:
        solution = count_squares(grid_list)
    elif run_part == 2:
        solution = count_squares(grid_list) + count_rotated_squares(grid_list)
    return print(solution)
        
solver(run_type, run_part)