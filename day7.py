from aocd import get_data
import sys
from sympy import linsolve, Symbol, Eq

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=7, year=2026)

test_input = """A is at 0,0
D is at 2,0
A is between B and C
D is between B and X
C is between D and X"""


def formula_builder(input:str, target:str):
    lines = input.splitlines()
    x_formulas = []
    y_formulas = []
    syms = {}
    for line in lines:
        A, B = line.split(" is ")
        if "at" in B:
            coords = B.replace("at ","")
            x,y = map(int, coords.split(","))
            syms[A] = Symbol(A)
            x_formulas.append(Eq(syms[A], x))
            y_formulas.append(Eq(syms[A], y))
        elif "from" in B:
            coords, C = B.split(" from ")
            x_delta, y_delta = map(int, coords.split(","))
            syms[A] = Symbol(A)
            syms[C] = Symbol(C)
            x_formulas.append(Eq(syms[C] + x_delta ,syms[A]))
            y_formulas.append(Eq(syms[C] + y_delta ,syms[A]))

        elif "between" in B:
            C, D = B.split(" and ")
            C = C.replace("between ","")
            syms[A] = Symbol(A)
            syms[C] = Symbol(C)
            syms[D] = Symbol(D)
            x_formulas.append(Eq((syms[C] + syms[D])/2, syms[A]))
            y_formulas.append(Eq((syms[C] + syms[D])/2, syms[A]))

    
    solve_x = linsolve(x_formulas, list(syms.values()))
    str_dict_x = dict(zip(syms.keys(), next(iter(solve_x)))) if solve_x else {} # type: ignore
    solve_y = linsolve(y_formulas,  list(syms.values()))
    str_dict_y = dict(zip(syms.keys(), next(iter(solve_y)))) if solve_y else {} # type: ignore
    return (str_dict_x[target], str_dict_y[target])
        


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
        solution = formula_builder(input, "SHOVEL")
    elif run_part == 2:
        solution = formula_builder(input, "X") 
    return print(solution)
        
solver(run_type, run_part)