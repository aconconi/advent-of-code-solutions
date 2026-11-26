# Advent of Code - Day 12: Subterranean Sustainability


def day12part1(gen, target):

    zeroMark = 0
    currentGen = gen

    def transform(pattern):
        if pattern in rules:
            return rules[pattern]
        else:
            return "."

    def evaluateGeneration(gen):
        return sum(i - zeroMark for i in range(len(gen)) if gen[i] == "#")

    # iterate over generations
    for k in range(0, target + 1):
        # print("{:2d}: {} | mark {:d}".format(k, currentGen, zeroMark))

        # pad left side
        leftPadding = ""
        firstLeft = currentGen.find("#")
        if 0 <= firstLeft < 5:
            leftPadding = "." * (5 - firstLeft)
            zeroMark += len(leftPadding)
        # pad right side
        rightPadding = ""
        firstRight = currentGen[::-1].find("#")
        if 0 <= firstRight < 5:
            rightPadding = "." * (5 - firstRight)

        currentGen = leftPadding + currentGen + rightPadding

        total = evaluateGeneration(currentGen)

        print(
            "{:2d}: {} | mark {:d} | total {:d} | left {} {} | right {} {}".format(
                k,
                currentGen,
                zeroMark,
                total,
                firstLeft,
                leftPadding,
                firstRight,
                rightPadding,
            )
        )
        print("    " + zeroMark * " " + "^")

        # compute next generation
        nextGen = currentGen[0:2]
        for i in range(2, len(currentGen) - 2):
            pattern = currentGen[i - 2 : i + 3]
            nextGen += transform(pattern)

        if nextGen.lstrip(".").rstrip(".") == currentGen.lstrip(".").rstrip("."):
            print("converged?")
            break
        else:
            currentGen = nextGen
        # print("{:2d}: {} | mark {:d}".format(k, currentGen, zeroMark))
    return total


def day12part2(gen, target):

    def test_expr(expr, index, pots):
        for i, c in enumerate(expr):
            # if logical xor is True, then there is a mismatch
            if (c == "#") ^ ((index + i) in pots):
                return False
        return True

    def are_equivalent(a, b):
        return {x - min(a) for x in a} == {x - min(b) for x in b}

    # activePots = set({i for i in range(len(gen)) if gen[i] == '#'})
    activePots = {i for i, c in enumerate(gen) if c == "#"}
    # print("{:2d}: {} | total {:d}".format(0, activePots, sum(activePots) ))

    # iterate over generations
    for k in range(0, target + 1):
        newPots = set()
        minRange = min(activePots) - 4
        maxRange = max(activePots) + 4

        total = sum(activePots)
        # print("{:2d}: {} | total {:d}".format(k, activePots, total ))

        # for each expression, check matching active pots
        for expr in rules.keys():
            a = set(
                {
                    i + 2
                    for i in range(minRange, maxRange)
                    if test_expr(expr, i, activePots)
                }
            )
            if rules[expr] == "#":
                newPots.update(a)

        if are_equivalent(activePots, newPots):
            # print("converged, jump to 50000000000")
            future = 50000000000 - k
            newPots = {p + future for p in activePots}
            total = sum(newPots)
            # print("{:2d}: {} | total {:d}".format(k+future, newPots, total))
            return total

        activePots = newPots

    return total


if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day12.txt", "r") as data_file:
        data = data_file.read().splitlines()

    # load first generation from data (pots with index 0,1,2,... at generation 0)
    firstGeneration = data[0].split()[2]

    # load transformation rules from data (rules["...##"] = '#'_
    rules = dict()
    for line in data[2:]:
        outcome = line.split()[2]
        if outcome == "#":
            # this is not obvious from the puzzle description: rules generating a '.' can be ignored
            rules[line.split()[0]] = line.split()[2]

    # More compact expression:
    # rules = dict(line.split()[::2] for line in data[2:] if line.split()[2] == '#')

    # Part 1

    print("Day 12 Part 1:")
    print(day12part2(firstGeneration, 20))

    # Part 2

    print("Day 12 Part 2:")
    print(day12part2(firstGeneration, 50000000000))
