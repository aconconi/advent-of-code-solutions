# Advent of Code 2019
# Day 9: Sensor Boost

from intcomputer import IntComputer


def day09part1(program):
    computer = IntComputer(program.copy(), [1])
    computer.run()
    return computer.output_buffer


def day09part2(program):
    computer = IntComputer(program.copy(), [2])
    computer.run()
    return computer.output_buffer


# Test cases for Part 1
test_program1 = [
    109,
    1,
    204,
    -1,
    1001,
    100,
    1,
    100,
    1008,
    100,
    16,
    101,
    1006,
    101,
    0,
    99,
]
test_program2 = [1102, 34915192, 34915192, 7, 4, 7, 99, 0]
test_program3 = [104, 1125899906842624, 99]


if __name__ == "__main__":
    # read input file into a list of integers
    # expecting just one line of comma separated integers
    with open("data/day09.txt", "r") as data_file:
        data = [int(x) for x in data_file.read().split(",")]

    assert day09part1(test_program1) == test_program1

    assert len(str(day09part1(test_program2)[0])) == 16

    assert day09part1(test_program3) == [1125899906842624]

    # # Part 1
    print("Day 09 Part 1:")

    print(day09part1(data))

    # # print(day09part1([9,4, 204,0, 99], [1000]))
    print("Day 09 Part 2:")

    print(day09part2(data))

    # # Part 2
    # print(day07part2(data))
