# Advent of Code - Day 01

# read input file into lines
with open("data/day01.txt", "r") as data_file:
    lines = data_file.readlines().splitlines()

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
seen_freqs = { 0 }
twice_seen = False
while twice_seen != True:
    for x in data:
        freq += x
        if freq in seen_freqs:
            twice_seen = True
            break
        else:
            seen_freqs.add(freq)

print(freq)