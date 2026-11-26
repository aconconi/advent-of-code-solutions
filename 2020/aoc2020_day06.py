"""
    Advent of Code 2020
    Day 06: Custom Customs
"""


# parse an input file that contains multi-line entries
# separated by blank lines into a list of lists
def parse_input(file_name):
    with open(file_name, "r") as data_file:
        return [line.splitlines() for line in data_file.read().split("\n\n")]


def day06_part1(data):
    return sum(len(set("".join(answers_group))) for answers_group in data)


def day06_part2(data):
    return sum(
        len(set.intersection(*(set(answer) for answer in answers_group)))
        for answers_group in data
    )


# Test cases
def test_day06_part1():
    assert day06_part1(parse_input("data/day06_test.txt")) == 11


def test_day06_part2():
    assert day06_part2(parse_input("data/day06_test.txt")) == 6


if __name__ == "__main__":
    # Part 1
    input_data = parse_input("data/day06.txt")

    print("Day 06 Part 1:")

    print(day06_part1(input_data))

    # Part 2
    print("Day 06 Part 2:")

    print(day06_part2(input_data))
