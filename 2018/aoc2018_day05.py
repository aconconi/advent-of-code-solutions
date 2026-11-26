# Advent of Code - Day 5: Alchemical Reduction

from collections import Counter


def isReaction(a, b):
    if a.lower() == b.lower() and (
        a.isupper() and b.islower() or a.islower() and b.isupper()
    ):
        return True
    else:
        return False


def remove_pair_at(s, i):
    return s[:i] + s[i + 2 :]


# I could write a more efficient implementation that does not create intermediate strings
def react(s):
    oldlen = newlen = len(s)
    startIndex = 0
    while True:
        for i in range(startIndex, newlen - 1):
            a = s[i]
            b = s[i + 1]
            if isReaction(a, b):
                s = remove_pair_at(s, i)
                newlen = len(s)
                startIndex = i - 1 if i - 1 > 0 else 0
                break
        if oldlen == newlen:
            return newlen
        else:
            oldlen = newlen


if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day05.txt", "r") as data_file:
        data = data_file.read().strip()
        # strip is important to remove newline character at the end of the line

    s = data
    # s = 'dabAcCaCBAcCcaDA' # test data, expected result: dabCBAcaDA

    print("Day 05 Part 1:")
    print(react(s))

    # Part 2

    # create a set containing all polymers (characters), ignoring polarity (case)
    units = set()
    for c in s:
        units.add(c.lower())

    minlen = len(s)
    for u in units:
        # for each unit, remove it from the polymer and react the polymer
        l = react(s.replace(u, "").replace(u.upper(), ""))
        if l < minlen:
            minlen = l

    print("Day 05 Part 2:")
    print(minlen)
