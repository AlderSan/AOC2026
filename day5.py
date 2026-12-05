from aocd import get_data
import sys
from itertools import product, chain 

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=5, year=2026)

test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"



#buttons on microwave
#[A] - appends A, i.e. 0->3, 3->33
#[*A] - multiplys by A
#[/A] - divides by A, rounding down 
#[A->B] - literally replaces all A with B. 101 [1->8] = 808
#[oct] - octal representation (converts number to base 8)
#[bksp] - remove rightmost digit, change last digit to 0

def append_A(A:int, initial_value:int) -> int:
    answer = int(str(initial_value) + str(A))
    if answer < 10000:
        return answer
    else:
        return initial_value

def multiply_A(A:int, initial_value:int) -> int:
    answer = initial_value * A
    if answer < 10000:
        return answer
    else:
        return initial_value

def divide_A(A:int, initial_value:int) -> int:
    answer = initial_value // A
    if answer < 10000:
        return answer
    else:
        return initial_value

def replace_A_with_B(A:int, B:int, initial_value:int) -> int:
    answer = int(str(initial_value).replace(str(A),str(B)))
    if answer < 10000:
        return answer
    else:
        return initial_value

def octal(initial_value:int) -> int:
    answer = int(oct(initial_value)[2:])
    if answer < 10000:
        return answer
    else:
        return initial_value

def bksp(initial_value:int) -> int:
    if initial_value < 10:
        answer = 0
    else:
        answer = int(str(initial_value)[:-1])
    if answer < 10000:
        return answer
    else:
        return initial_value

def button_pressed(button:str, initial_value:int) -> int:
    if len(button) == 3:
        A = int(button[1])
        return append_A(A, initial_value)
    elif button == "[oct]":
        return octal(initial_value)
    elif button == "[bksp]": 
        return bksp(initial_value)
    elif len(button) == 6:
        A = int(button[1])
        B = int(button[4])
        return replace_A_with_B(A, B, initial_value)
    elif button[1] == "*":
        A = int(button[2])
        return multiply_A(A, initial_value)
    elif button[1] == "/":
        A = int(button[2])
        return divide_A(A, initial_value)
    else:
        print("Incorrect button input")
        return 0

def press_set_of_buttons(list_of_buttons:list[str]) -> int:
    answer = 0
    for button in list_of_buttons:
        answer = button_pressed(button, answer)
    return answer


def find_sum_of_possible_nums(buttons:str, max_presses:int) -> int:
    list_of_buttons = buttons.split(" ")
    possible_combinations = chain.from_iterable(product(list_of_buttons, repeat=r) for r in range(1, max_presses+1))
    sum = 0
    results = {}
    results[0] = "(no buttons pressed)"
    for button_combo in possible_combinations:
        result = press_set_of_buttons(list(button_combo))
        if result not in results:
            results[result] = " ".join(button_combo)
    results = dict(sorted(results.items()))
    for key, value in results.items():
        print(f"{key}: {value}")
        sum += key
    return sum


def generate_reachable_numbers(current_list: list[int], list_of_buttons: list[str], full_list: list[int] = []):
    new_list = set()
    #run every num in current list through every button
    for num in current_list:
        for button in list_of_buttons:
            pressed = button_pressed(button, num)
            if pressed != num:
                new_list.add(pressed)
    #convert to unique set for faster lookup
    full_list_set = set(full_list)
    #clear out duplicate values from new list
    new_list = [x for x in new_list if x not in full_list_set]
    #if empty after clearing, no further recursion, return full list
    if new_list == []:
        return full_list_set
    else:
        #add new list to full list and run recursively
        full_list = full_list + new_list
        return generate_reachable_numbers(new_list, list_of_buttons, full_list)

def sum_reachable_numbers(buttons:str) -> int:
    sum = 0
    list_of_buttons = buttons.split(" ")
    nums = list(generate_reachable_numbers([0], list_of_buttons))
    for num in nums:
        sum += num
    return sum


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
        solution = find_sum_of_possible_nums(input, 3)
    elif run_part == 2:
        solution = sum_reachable_numbers(input)
    return print(solution)
        
solver(run_type, run_part)