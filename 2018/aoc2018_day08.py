# Advent of Code - Day 8: Memory Maneuver

# test data
# data = '2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2'.split()

def day08part1():
    def nextNodeMetadataSum():
        sum = 0

        # read number of child nodes, must be >= 0
        nc = next(dataIter)
        assert(nc >= 0)

        # read number of metadata, must be >= 1
        nm = next(dataIter)
        assert(nm >= 1)

        # recursively read child nodes
        for _ in range(nc):
            sum += nextNodeMetadataSum()

        # sum metadata
        for _ in range(nm):
            sum += next(dataIter)

        return sum

    # the solution is the total metadata of the first node
    return nextNodeMetadataSum()

def day08part2():
    def nextNodeValue():
        sum = 0

        # read number of child nodes, must be >= 0
        nc = next(dataIter)
        assert (nc >= 0)

        # read number of metadata, must be >= 1
        nm = next(dataIter)
        assert (nm >= 1)

        # recursively read child nodes and store their value
        childValues = []
        for _ in range(nc):
            childValues.append(nextNodeValue())

        if nc:
            # node has child nodes: sum over value of child nodes referenced in metadata
            for _ in range(nm):
                # read next referenced node index
                # subtracting 1 because indexes in metadata start from 1
                childIndex = next(dataIter) - 1
                if 0 <= childIndex < nc:
                    # referenced node exists
                    sum += childValues[childIndex]
        else:
            # node has no child nodes: just sum over metadata entries
            for _ in range(nm):
                sum += next(dataIter)

        return sum

    # the solution is the total metadata of the first node
    return nextNodeValue()


if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day08.txt", "r") as data_file:
        data = data_file.read().split()

    # Part 1
    dataIter = iter(list(map(int, data)))
    print("Day 08 Part 1:")
    print(day08part1())

    # Part 2
    dataIter = iter(list(map(int, data)))
    print("Day 08 Part 2:")
    print(day08part2())
