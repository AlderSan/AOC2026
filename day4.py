from aocd import get_data
import sys
from itertools import chain, permutations, product

run_type = sys.argv[1]
run_part = int(sys.argv[2])

puzzle_input = get_data(day=4, year=2026)

test_input = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""



def find_smallest_solution_mod(barcode:str) -> int:
    # generate dict of known letters and their indexes
    known = {}
    for i in range(0,len(barcode)):
        if barcode[i] != "?":
            known[i] = barcode[i]
    #if barcode is all "?"
    if known == {}:
        return 1
    #loop through increasing lengths 
    for l in range(1, len(barcode) + 1):
        if all(all(char == known[f] or char == "?" for char in barcode[f::l]) for f in known):
            return l
    return 0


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


