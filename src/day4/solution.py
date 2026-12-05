tests = {
        "rgb": 3,
        "rgbrgbrgbr": 3,
        "???": 1,
        "?rv": 2,
        "o??v???y": 5,
        "??bg?v??": 4,
        "??b?????": 1,
        "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r": 16
        }

colors = {'r', 'o', 'y', 'g', 'b', 'v'}

def get_minimal_instructions(barcode: str):
    for segment_length in range(1, len(barcode)+1):
        segments = [barcode[x:x+segment_length].ljust(segment_length, "?") for x in range(0, len(barcode), segment_length)]
        valid = True
        for i in range(segment_length):
            ith_letters = [segment[i] for segment in segments]
            ith_unique_letters = set(ith_letters)
            ith_valid_unique_letters = ith_unique_letters.intersection(colors)
            if len(ith_valid_unique_letters) > 1:
                valid = False
                break
        if valid:
            return segment_length
    return -1

def solution1(input: str):
    for barcode in tests.keys():
        minimal_instruction_count = get_minimal_instructions(barcode)
        assert minimal_instruction_count == tests[barcode], \
            f"\"{barcode}\" returned {minimal_instruction_count}, should've {tests[barcode]}"
        #print(f"\"{barcode}\" returned {tests[barcode]}, correct!")
    barcodes = input.strip().split("\n")
    instructions: int = 0
    for barcode in barcodes:
        instructions += get_minimal_instructions(barcode)
    return instructions



def solution2(input: str):
    for barcode in tests.keys():
        minimal_instruction_count = get_minimal_instructions(barcode)
        assert minimal_instruction_count == tests[barcode], \
            f"\"{barcode}\" returned {minimal_instruction_count}, should've {tests[barcode]}"
        #print(f"\"{barcode}\" returned {tests[barcode]}, correct!")
    barcode = ''.join(input.strip().split("\n"))
    return get_minimal_instructions(barcode)
