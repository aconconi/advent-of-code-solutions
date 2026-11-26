# Advent of Code - Day 4: Repose Record

from collections import Counter, defaultdict, namedtuple
from enum import Enum
from operator import itemgetter

if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day04.txt", "r") as data_file:
        data = data_file.read().splitlines()

    # Part 1

    # time stamps in input file are sortable as strings
    data.sort()

    ShiftEvent = Enum("ShiftEvent", "begin asleep awake")

    def event_from_string(s):
        if s == "Guard":
            return ShiftEvent.begin
        if s == "falls":
            return ShiftEvent.asleep
        if s == "wakes":
            return ShiftEvent.awake
        else:
            raise ValueError(f"Unknown event: {s}")

    count = defaultdict(Counter)
    total = defaultdict(int)

    for line in data:
        s = line.split()
        date = s[0].split("1518-")[1]

        # sloppy parser, assumes events are always presented in a correct sequence
        ev = event_from_string(s[2])
        if ev == ShiftEvent.begin:
            # new shift starting, store guard ID
            guardID = s[3][1:]
        elif ev == ShiftEvent.asleep:
            # current guard fell asleep, store starting minute
            minuteAsleep = int(s[1][3:5])
        elif ev == ShiftEvent.awake:
            # update total number of minutes slept for current guard
            minuteWakeup = int(s[1][3:5])
            # for each slept minute update log
            total[guardID] += minuteWakeup - minuteAsleep
            for m in range(minuteAsleep, minuteWakeup):
                count[guardID].update([int(m)])
        else:
            exit(1)

    guardID = max(total.items(), key=itemgetter(1))[0]
    minute = max(count[guardID].items(), key=itemgetter(1))[0]
    solution = int(guardID) * minute
    print("Day 04 Part 1:")
    print(solution)

    # Part 2
    # Of all guards, which guard is most frequently asleep on the same minute?
    mostFreqCount = 0
    mostFreqMinute = 0
    for guardID in count:
        mc = max(count[guardID].items(), key=itemgetter(1))[1]  # most freq minute count
        if mc > mostFreqCount:
            mostFreqCount = mc
            mostFreqMinute = max(count[guardID].items(), key=itemgetter(1))[
                0
            ]  # most freq minute index
            mostFreqID = guardID

    solution = int(mostFreqID) * mostFreqMinute
    print("Day 04 Part 2:")
    print(solution)
