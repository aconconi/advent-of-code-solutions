# Advent of Code 2018
# Day 02: Inventory Management System

# read input file into lines
with open("data/day02.txt", "r") as data_file:
    data = data_file.read().splitlines()

# answer step 1

# test data; checksum result is 4 * 3 = 12
# data = ['abcdef', 'bababc', 'abbcde', 'abcccd', 'aabcdd', 'abcdee', 'ababab']


def day02step01(data):
    repeated_twice = 0
    repeated_three_times = 0
    for id in data:

        # count occurences of each character in the id string
        dict = {}
        for c in id:
            if c in dict:
                dict[c] += 1
            else:
                dict[c] = 1

        # check if there is a character repeated exactly twice or three times
        contains_twice = False
        contains_three_times = False
        for i in dict:
            if dict[i] == 2:
                contains_twice = True
            if dict[i] == 3:
                contains_three_times = True

        # update counters accordingly to calculate checksum
        if contains_twice:
            repeated_twice += 1
        if contains_three_times:
            repeated_three_times += 1

    print("Day 02 Part 1:")
    print(repeated_twice, " * ", repeated_three_times, " = ", repeated_twice * repeated_three_times)


# answer step 1

# test data for part 2
# data = ['abcde', 'fghij', 'klmno', 'pqrst', 'fguij', 'axcye', 'wvxyz']

def day02step02(data):
    firstID = ''
    secondID = ''
    for a in data:
        for b in data:
            # let's compare the two strings
            diffCount = 0
            for i, c in enumerate(b):
                if a[i] != b[i]:
                    diffCount += 1
                    diffPos = i
                    if diffCount > 1:
                        # too many chars differing, step to the next comparison
                        break
            if diffCount == 1:
                # exactly one char differing, solution found
                secondID = b
                break
        if secondID:
            firstID = a
            break

    # answer step 2
    solution = firstID[:diffPos] + firstID[diffPos + 1:]
    print("Day 02 Part 2:")
    print("id1     :", firstID)
    print("id2     :", secondID)
    print("solution:", solution)


day02step01(data)
day02step02(data)
