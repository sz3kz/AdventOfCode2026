def fetch_next_action(program: str):
    for character in program:
        if character != "\n":
            yield character

def fetch_next_waypoint():
    repeating_path_segment = "oygbvr"
    while True:
        for character in repeating_path_segment:
            yield character
            
def calculate_distance(program: str):
    actions = fetch_next_action(program)
    waypoints= fetch_next_waypoint()
    distance = 0
    while True:
        try:
            action = next(actions)
            while True:
                next_waypoint = next(waypoints)
                distance += 1
                if (action == next_waypoint):
                    break
        except StopIteration:
            break
    return distance

def count_actions(program: str):
    unique_actions = set(program)
    action2count = {action: 0 for action in unique_actions}
    for character in program:
        action2count[character] += 1
    return action2count

def rearrange(action2count: dict):
    program = []
    segment = "rvbgyo" # sequence in reverse (robot cant go back!) with "r" as exception
    sorted_actions = [character for character in segment if character in action2count.keys()]
    for action in sorted_actions:
        for _ in range(action2count[action]):
            program.append(action)
    return ''.join(program)

def solution1():
    tests: dict = {
            "roygbv": 11, 
            "vbgyor": 30, 
            "vvvvvv": 35 
            }
    for program in tests.keys():
        distance = calculate_distance(program)
        assert distance == tests[program], \
            f"(-) \"{program}\" returned {distance}, should've {tests[program]}"

    with open("inputs/2.txt", "r") as file:
        program = file.read()
    distance = calculate_distance(program)
    print(f"Distance: {distance}")

def solution2():
    with open("inputs/2.txt", "r") as file:
        program = file.read()
    print(f"Program: \"{program}\"")
    tests: dict = {
            "vrvbvg": 33,
            "groovyyoyo": 55,
            "roygbvroygbvroygbv": 103
    }
    for program in tests.keys():
        print(f"Program: \"{program}\"")
        action2count = count_actions(program)
        new_program = rearrange(action2count)
        print(f"New program: {new_program}")
        distance = calculate_distance(new_program)
        assert distance == tests[program], \
            f"(-) \"{program}\" returned {distance}, should've {tests[program]}"

    #with open("inputs/2.txt", "r") as file:
    #    program = file.read()
    #action2count = count_actions(program)
    #new_program = rearrange(action2count)
    #distance = calculate_distance(new_program)
    #print(f"Distance: {distance}")
