from .tests import squares2maps1
from .tests import squares2maps2

map2squares1 = { map_string.strip(): square_count 
               for square_count in squares2maps1.keys() 
               for map_string in squares2maps1[square_count] 
               }
map2squares2 = { map_string.strip(): square_count 
               for square_count in squares2maps2.keys() 
               for map_string in squares2maps2[square_count] 
               }

def count_squares(map: list): #list as in already stripped and splited!
    square_count = 0
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] != "#":
                continue
            for k in range(min(len(map) - i, len(map[0]) - j))[1:]:
                if map[i+k][j] == "#" and map[i][j+k] == "#" and map[i+k][j+k] == "#":
                    square_count +=1
    return square_count

def count_squares_rotated(map: list): #list as in already stripped and splited!
    def is_hash(r: int, c: int) -> bool:
        return 0 <= r < len(map) and 0 <= c < len(map[0]) and map[r][c] == "#"
    square_count = 0
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] != "#":
                continue
            for k in range(min(len(map) - i, len(map[0]) - j))[1:]:
                #relative: (k,0)|(0,k)|(k,k) 
                if map[i+k][j] == "#" and \
                    map[i][j+k] == "#" and \
                    map[i+k][j+k] == "#":
                    square_count +=1
            for k in range(1, max(len(map), len(map[0]))):
                for l in range(1, k):
                    r_right, c_right = i + k - l, j + l
                    r_left, c_left = i + l, j - k + l
                    r_down, c_down = i + k, j - k + 2 * l

                    if is_hash(r_right, c_right) and is_hash(r_left, c_left) and is_hash(r_down, c_down):
                        square_count += 1
    return square_count


def solution1(input: str):
    for map_original in map2squares1.keys():
        map  = map_original.strip()
        map = map.split("\n")
        square_count = count_squares(map)
        assert square_count == map2squares1[map_original], \
            f"\"{map}\" returned {square_count}, should've {map2squares1[map_original]}"

    input_stripped  = input.strip()
    input_proper = input_stripped.split("\n")
    square_count = count_squares(input_proper)
    return square_count


def solution2(input: str):
    for map_original in map2squares2.keys():
        map  = map_original.strip()
        map = map.split("\n")
        square_count = count_squares_rotated(map)
        assert square_count == map2squares2[map_original], \
            f"\"{map}\" returned {square_count}, should've {map2squares2[map_original]}"

    input_stripped  = input.strip()
    input_proper = input_stripped.split("\n")
    square_count = count_squares_rotated(input_proper)
    return square_count
