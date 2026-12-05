from itertools import permutations, product
from collections import deque
import re

tests = {
    "": 0,
    "[9]": 9,
    "[9][9]": 99,
    "[9][9][9]": 999,
    "[9][9][*9]": 891,
    "[9][*9][*9]": 729,
    "[9][*9][9]": 819,
    "[9][/2]": 4,
    "[9][/2][/2]": 2,
    "[9][/2][*9]": 36,
    "[9][*9][/2]": 40,
    "[9][9][/2]": 49,
    "[9][*9]": 81,
    "[9][*9][1->9]": 89,
    "[9][9][oct]": 143,
    "[9][oct]": 11,
    "[9][oct][oct]": 13,
    "[9][oct][9]": 119,
    "[9][oct][/2]": 5,
    "[9][*9][oct]": 121,
    "[9][oct][bksp]": 1,
    "[9][*9][bksp]": 8,
}

def fancy_microwave(button_sequence: str, starting_point:int = 0):
    result = starting_point
    individual_buttons = re.findall(r"\[([^\[\]]+)\]", button_sequence)
    for individual_button in individual_buttons:
        if individual_button in {"0","1","2","3","4","5","6","7","8","9"}:
            new_result = result * 10 + int(individual_button)
            if len(str(new_result)) > 4:
                continue
            result = new_result
        elif individual_button[0] == "*":
            new_result = result * int(individual_button[1])
            if len(str(new_result)) > 4:
                continue
            result = new_result
        elif individual_button[0] == "/":
            result = result // int(individual_button[1])
        elif individual_button[1:-1] == "->":
            str_result = str(result)
            str_result = str_result.replace(individual_button[0], individual_button[-1])
            result = int(str_result)
        elif individual_button == "oct":
            new_result = int(oct(result)[2:])
            if len(str(new_result)) > 4:
                continue
            result = new_result
        elif individual_button == "bksp":
            result //= 10
    return result

def solution1(input: str):
    for button_sequence in tests.keys():
        result = fancy_microwave(button_sequence)
        assert result == tests[button_sequence], \
            f"\"{button_sequence}\" returned {result}, should've {tests[button_sequence]}"
        #print(f"\"{button_sequence}\" returned {tests[button_sequence]}, correct!")
    available_buttons = input.strip().split(" ")
    possible_sequences = set()
    for i in available_buttons:
        possible_sequences.add(i)
    for i in available_buttons:
        for j in available_buttons:
            possible_sequences.add(i+j)
    for i in available_buttons:
        for j in available_buttons:
            for k in available_buttons:
                possible_sequences.add(i+j+k)
    possible_results = {fancy_microwave(sequence) for sequence in possible_sequences}
    return sum(possible_results)

def get_reachable_numbers(available_buttons):
    visited = {0}
    queue = deque()
    queue.append(0)
    while queue:
        starting_value = queue.pop()
        for button in available_buttons:
            new_value = fancy_microwave(button, starting_point=starting_value)
            if new_value not in visited:
                visited.add(new_value)
                queue.append(new_value)
    return visited

def solution2(input: str):
    available_buttons = input.strip().split(" ")
    possible_results = get_reachable_numbers(available_buttons)
    return sum(possible_results)

