# Advent of Code 2019
# Day 14: Space Stoichiometry

import math

TRILLION = 1_000_000_000_000


def parse_input(file_name):
    reacts = {}
    with open(file_name) as file:
        for line in file.read().splitlines():
            lhs, rhs = line.split(" => ")
            rq, rn = rhs.split(" ")
            ls = {}
            for lv in lhs.split(", "):
                lvq, lvn = lv.split(" ")
                ls[lvn] = int(lvq)
            reacts[rn] = (int(rq), ls)
    return reacts


def getore(reacts, fuel):
    have = {k: 0 for k in reacts}
    need = {k: 0 for k in reacts}
    have["ORE"] = need["ORE"] = 0
    need["FUEL"] = fuel

    needed_quant = fuel
    while needed_quant > 0:
        for c in need:
            if c == "ORE" or need[c] == 0:
                continue
            add = need[c] - have[c]
            if add > 0:
                repeat = math.ceil(add / reacts[c][0])
                have[c] += reacts[c][0] * repeat
                for c2, need2 in reacts[c][1].items():
                    need[c2] += need2 * repeat
                    if c2 != "ORE":
                        needed_quant += need2 * repeat
            have[c] -= need[c]
            needed_quant -= need[c]
            need[c] = 0

    for k, v in need.items():
        if k != "ORE" and v != 0:
            print("something wrong:", k, v)

    return need["ORE"]


def day14part1(reacts):
    return getore(reacts, 1)


def day14part2(reacts):
    # binary search for the largest amount of fuel one trillion ore can produce
    low, high = 1, TRILLION
    while low < high:
        mid = (low + high + 1) // 2
        if getore(reacts, mid) <= TRILLION:
            low = mid
        else:
            high = mid - 1
    return low


if __name__ == "__main__":
    reacts = parse_input("data/day14.txt")

    print("Day 14 Part 1:")
    print(day14part1(reacts))

    print("Day 14 Part 2:")
    print(day14part2(reacts))
