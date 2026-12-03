def solution1(input: str):
    contents = input
    contents = contents.split("\n")
    if contents[-1] == '': contents = contents[:-1]
    array = [ 0 for _ in range(1000) ]
    for number_string in contents:
        number = int(number_string, 10)
        array[number] +=1

    first_index = max(range(len(array)), key=array.__getitem__)
    array[first_index] = -1
    second_index = max(range(len(array)), key=array.__getitem__)
    array[second_index] = -1
    third_index = max(range(len(array)), key=array.__getitem__)
    return first_index * second_index * third_index

def solution2(input: str):
    contents= input
    contents = contents.split("\n")
    if contents[-1] == '': contents = contents[:-1]
    array = [ 0 for _ in range(1000) ]
    for number_string in contents:
        number = int(number_string, 10)
        array[number] +=1

    counts = [count if count > 0 else float("inf") for count in array]
    first_index = min(range(len(counts)), key=counts.__getitem__)
    counts[first_index] = float("inf")
    second_index = min(range(len(counts)), key=counts.__getitem__)
    counts[second_index] = float("inf")
    third_index = min(range(len(counts)), key=counts.__getitem__)
    return first_index * second_index * third_index
