# Advent of Code 2018
# Day 01: Chronal Calibration

if __name__ == "__main__":
    # read input file into lines
    with open("data/day01.txt", "r") as data_file:
        lines = data_file.read().splitlines()

    # load data into array of integers
    data = []
    for line in lines:
        data.append(int(line))

    # answer step 1
    print("Day 01 Part 1:")
    print(sum(data))

    # answer step 2
    print("Day 01 Part 2:")
    freq = 0
    seen_freqs = {0}
    twice_seen = False
    while not twice_seen:
        for x in data:
            freq += x
            if freq in seen_freqs:
                twice_seen = True
                break
            else:
                seen_freqs.add(freq)

    print(freq)
