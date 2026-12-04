from aocd import get_data
import sys
from itertools import chain, permutations, product

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=4, year=2026)

test_input = """rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"""


def check_instr(barcode:str, instr:str) -> bool:
    multi = len(barcode) // len(instr)
    instr = instr * (multi + 1)
    for index in range(len(barcode)):
        if barcode[index] != instr[index] and barcode[index] != "?":
            return False
    return True

def filtered_possible_instr(input: str, length: int):
    options = ["r","o","y","g","b","v"]
    fixed = {}
    for i in range(0,length+1):
        if input[i] != "?":
            fixed[i] = input[i]
    print(f"input: {input} fixed: {fixed}")
    pools = [options] * length
    possible_instr = [''.join(p) for p in fixed_index_product(pools, fixed)]
    return possible_instr

def fixed_index_product(pools, fixed_map):
    # Replace pools at fixed indexes with a single-element list
    constrained_pools = [
        [fixed_map[i]] if i in fixed_map else pool
        for i, pool in enumerate(pools)
    ]

    def backtrack(index, current_path):
        if index == len(constrained_pools):
            yield current_path
            return
        for item in constrained_pools[index]:
            yield from backtrack(index + 1, current_path + (item,))

    yield from backtrack(0, ())


def find_shortest_instructions(input: str) -> int:
    count = 0
    for l in range(1,len(input)):
        print(f"checking length {l}")
        for p in filtered_possible_instr(input, l):
            if check_instr(input, p):
                count = len(p) 
                break
        if count != 0:
           break
    return count


def find_smallest_solution_mod(barcode:str) -> int:
    # generate fixed positions
    fixed = {}
    length = 0
    solved = False
    for i in range(0,len(barcode)):
        if barcode[i] != "?":
            fixed[i] = barcode[i]
    #if barcode is all "?"
    if fixed == {}:
        return 1
    #loop through increasing lengths 
    for l in range(1, len(barcode) + 1):
        for f in fixed:
            #checking all characters at F mod L match each fixed character
            if all(char == fixed[f] or char == "?" for char in barcode[f::l]): 
                solved = True
            else:
                #something doesnt match, break out of F and move to next length
                solved = False
                break
        if solved:
            length = l
            break
    return length


#primary run function
def solver(run_type="test", run_part=1) -> None:
    input = "incorrect type"
    solution = "incorrect part"

    if run_type == "test":
        input = test_input
    elif run_type == "puzzle":
        input = puzzle_input
    else:
        return print(input)
    
    if run_part == 1:
        list_of_barcodes = input.splitlines()
        solution = 0
        for barcode in list_of_barcodes:
            solution += find_smallest_solution_mod(barcode)
    elif run_part == 2:
        clean_input = "".join(input.split())
        solution = find_smallest_solution_mod(clean_input)
    return print(solution)
        
solver(run_type, run_part)


