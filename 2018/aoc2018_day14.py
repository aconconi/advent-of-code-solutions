# Advent of Code - Day 14: Chocolate Charts

from timeit import timeit

currentRecipes = [0, 1]
recipes = "37"


def recipe_score(r):
    return int(recipes[r])


def select_next_recipe(elfIndex):
    currentElfScore = int(recipes[currentRecipes[elfIndex]])
    moveForward = currentElfScore + 1
    nextRecipeIndex = (currentRecipes[elfIndex] + moveForward) % len(recipes)
    # print("elf", elfIndex, "currentElfScore", currentElfScore, "moveForward", moveForward, "nextRecipeIndex", nextRecipeIndex)
    return nextRecipeIndex


def new_recipes():
    return str(sum(recipe_score(r) for r in currentRecipes))


def print_recipes():
    for i, c in enumerate(recipes):
        if i == currentRecipes[0]:
            print("({}) ".format(c), end="")
        elif i == currentRecipes[1]:
            print("[{}] ".format(c), end="")
        else:
            print("{} ".format(c), end="")
    print()


def print_elves():
    for e, r in enumerate(currentRecipes):
        print("elf number", e, "working on recipe", r, "with score", recipe_score(r))


def day14part1(target):
    global recipes
    while len(recipes) < target + 10:
        recipes += new_recipes()
        for elfIndex, r in enumerate(currentRecipes):
            currentRecipes[elfIndex] = select_next_recipe(elfIndex)

    return recipes[target : target + 10]


def day14part1_v2(target):
    scores = [3, 7]
    a = 0
    b = 1

    while len(scores) < target + 10:
        # update scores
        sum = scores[a] + scores[b]
        if sum >= 10:
            scores.append(1)
        scores.append(sum % 10)

        # update elves
        a = (a + scores[a] + 1) % len(scores)
        b = (b + scores[b] + 1) % len(scores)

    return "".join(map(str, scores[target : target + 10]))


def day14part2(target):
    global recipes
    targetStr = str(target)
    targetLen = len(targetStr)
    leftLimit = 0
    tick = 0
    while True:
        # pos = recipes.find(targetStr, 0)
        pos = recipes.find(targetStr, leftLimit)
        if pos != -1:
            return pos
        else:
            leftLimit = len(recipes) - targetLen - 5

        recipes += str(
            int(recipes[currentRecipes[0]]) + int(recipes[currentRecipes[1]])
        )
        currentRecipes[0] = select_next_recipe(0)
        currentRecipes[1] = select_next_recipe(1)

        if tick % 100000 == 0:
            print(tick, len(recipes), recipes)
        tick += 1
        # print(recipes)


def day14part2_v2(target):
    scores = [3, 7]
    a = 0
    b = 1
    targetList = [int(i) for i in str(target)]
    targetLen = len(targetList)
    while True:
        # if target found, exit loop
        # TO-DO

        if scores[-targetLen:] == targetList:
            return len(scores) - targetLen
        if scores[-targetLen - 1 : -1] == targetList:
            return len(scores) - targetLen - 1

        # update scores
        sumScores = scores[a] + scores[b]
        if sumScores >= 10:
            scores.append(1)
        scores.append(sumScores % 10)

        # update elves
        a = (a + scores[a] + 1) % len(scores)
        b = (b + scores[b] + 1) % len(scores)


if __name__ == "__main__":
    data = int(open("data/day14.txt").read())

    print("Day 14 Part 1:")
    print(day14part1_v2(data))

    print("Day 14 Part 2:")
    print(day14part2_v2(data))
    # Test data
    # 51589 first appears after 9 recipes
    # 59414 first appears after 2018 recipes
    # 01245 first appears after 5 recipes.
    # 92510 first appears after 18 recipes.
