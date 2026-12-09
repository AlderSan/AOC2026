from aocd import get_data
import sys

run_type = sys.argv[1]
run_part = int(sys.argv[2])
puzzle_input = get_data(day=8, year=2026)

test_input = """Seed: abcde
Password start: 60
Password length: 8"""

def input_to_params(input:str) -> tuple[str,int,int]:
    lines = input.splitlines()
    seed = lines[0].replace("Seed: ","")
    start = int(lines[1].replace("Password start: ", ""))
    length = int(lines[2].replace("Password length: ", ""))
    return (seed,start,length)

def generate_pass_password_word(seed:str, steps:int) -> str:
    extended_seed = seed
    step = 1
    while step <= steps:
        addition = extended_seed[step-1:2*step-1:][::-1]
        extended_seed += addition
        step += 1
    return extended_seed

def generate_pass_password_word_backwards(seed:str, pw_start:int, pw_length:int) -> str:
    counter = len(seed)
    step = 0
    while counter < pw_start + pw_length:
        step += 1
        counter += step       
    print(f"final step: {step}, length: {counter}")
    step_start = counter - step # 0 
    pass_start = pw_start - step_start - 1 #index of step value that pw starts at
    pass_end = pass_start + pw_length #index of step value that pw ends at
    print(f"password start: {pass_start}, end: {pass_end}, pw_length = {pass_end-pass_start}")
    needed_chars = 2*step - 1
    print(f"needed characters for final step: {needed_chars}")
    step2, counter2 = generate_steps_needed(needed_chars, seed)
    print(f"steps needed for that: {step2}, chars: {counter2}")
    full_str = generate_pass_password_word(seed, step2)
    addition = full_str[step-1:2*step-1:][::-1]
    solution = addition[pass_start:pass_end]
    return "password is: " + solution

def generate_steps_needed(length:int, seed:str) -> tuple[int,int]:
    total_counter = len(seed)
    current_step = 0
    while total_counter <= length:
        current_step += 1
        total_counter += current_step

    return (current_step, total_counter)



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
        seed, start, length = input_to_params(input)
        #solution = generate_pass_password_word(seed, start, length)
        solution = generate_pass_password_word_backwards(seed, start, length)
    elif run_part == 2:
        seed, start, length = input_to_params(input)
        solution = generate_pass_password_word_backwards(seed, start + 100000000000000, length)
    return print(solution)
        
solver(run_type, run_part)