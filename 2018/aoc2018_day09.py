# Advent of Code - Day 9: Marble Mania

from collections import deque
from itertools import cycle


def day09part1(numPlayers, lastMarble):
    # init players score
    playerScore = [0 for _ in range(numPlayers)]

    # place first marble in circle (first is numbered 0)
    marble = 0
    circle = deque([marble])

    # play round robin
    for i in cycle(range(numPlayers)):
        marble += 1
        if marble > lastMarble:
            # no more marbles, game is over
            break
        if not marble % 23 == 0:
            # rotate the deque so that the first element is the newly inserted marble
            circle.rotate(-2)
            circle.appendleft(marble)
        else:
            # rotate back the deque and accumulate score
            playerScore[i] += marble
            circle.rotate(7)
            playerScore[i] += circle.popleft()

    return max(playerScore)


# test data
# 10 players; last marble is worth 1618 points: high score is 1618
# 13 players; last marble is worth 7999 points: high score is 146373
# 17 players; last marble is worth 1104 points: high score is 2764
# 21 players; last marble is worth 6111 points: high score is 54718
# 30 players; last marble is worth 5807 points: high score is 37305
def test_day09part1():
    assert day09part1(9, 25) == 32
    assert day09part1(10, 1618) == 8317
    assert day09part1(13, 7999) == 146373
    assert day09part1(17, 1104) == 2764
    assert day09part1(21, 6111) == 54718
    assert day09part1(30, 5807) == 37305


if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day09.txt", "r") as data_file:
        data = data_file.read().split()

    numPlayers = int(data[0])
    lastMarble = int(data[6])

    print("Day 09 Part 1:")
    print(day09part1(numPlayers, lastMarble))

    print("Day 09 Part 2:")
    print(day09part1(numPlayers, lastMarble * 100))
