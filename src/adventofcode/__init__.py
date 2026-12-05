from day1.solution import solution1 as s1_1, solution2 as s1_2
from day2.solution import solution1 as s2_1, solution2 as s2_2
from day3.solution import solution1 as s3_1, solution2 as s3_2
from day4.solution import solution1 as s4_1, solution2 as s4_2
from day5.solution import solution1 as s5_1, solution2 as s5_2
from .FilePathHandler import FilePathHandler

def main():
    days = (1,2,3,4,5)
    solutions = { day: dict() for day in days}
    solutions[1][1] = s1_1
    solutions[1][2] = s1_2
    solutions[2][1] = s2_1
    solutions[2][2] = s2_2
    solutions[3][1] = s3_1
    solutions[3][2] = s3_2
    solutions[4][1] = s4_1
    solutions[4][2] = s4_2
    solutions[5][1] = s5_1
    solutions[5][2] = s5_2
    parts = (1,2)
    for day in days:
        for part in parts:
            filepath_string = f"inputs/{day}.txt"
            path_handler = FilePathHandler()
            filepath = path_handler.append_repository_root(
                    filepath_string
            )
            
            with open(filepath, "r") as file:
                input = file.read()
            answer = solutions[day][part](input)
            print(f"Day: {day:0>2} | Part: {part:1} | Answer: {answer}")
if __name__ == "__main__":
    main()
