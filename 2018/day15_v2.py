# Advent of Code - Day 15: Beverage Bandits

from queue import Queue
import operator



def targets(attacker, units):
    return (u for u in units if enemy(attacker, u))

def enemy(a, b):
    return a.team != b.team

def walkable(tile):
    (x, y, c) = tile
    return c == "."

def in_range(target):
    return (t for t in adjacents(target) if walkable(t))

def adjacents(tile):
    # TO-DO: adjacents(tile)
    pass

def first_attackable(attacker):
    try:
        return next(t for t in adjacents(attacker) if enemy(attacker, t))
    except StopIteration:
        return None

def attack(attacker, victim):
    victim.hit_points -= attack_power
    return victim.hit_points <= 0  

def unit_tick(u):






# If the unit is already in range of a target, it does not move,
# but continues its turn with an attack.
# Otherwise, since it is not in range of a target, it moves.


def flatten(list_of_lists):
    return [val for sublist in list_of_lists for val in sublist]

class Grid:
    def __init__(self, num_rows, num_cols):
        self.num_rows = num_rows
        self.num_cols = num_cols

class Unit:
    attack_power = 3
    hit_points = 200

    def __init__(self, team, row, col):
        self.team = team
        self.row = row
        self.col = col

    def __repr__(self):
        return str(self.team) + "(" + str(self.row) + "," + str(self.col) + ")"

    def __lt__(self, other):
        return (self.row < other.row) or \
            self.row == other.row and self.col < other.col

    def location(self):
        return (self.row, self.col)

    def is_enemy_with(self, other):
        return self.team != other.team

    def find_targets(self):
        return [t for t in units if self.is_enemy_with(t)]

    def adjacent(self):
        return ((self.row, self.col-1), (self.row, self.col+1),
                (self.row-1, self.col), (self.row+1, self.col))

    def in_range(self):
        return (t for t in self.adjacent() if grid[t[0]][t[1]] == ".")

    def can_reach(self, square):
        "This is can_reach"
        pass

    def is_alive(self):
        return self.hit_points > 0

    def attack(self, target):
        target.hit_points -= self.attack_power
        if not target.is_alive():
            grid[self.row][self.col] == "."
            return True


    def tick(self):
        # If the unit is already in range of a target, it does not move, but continues its
        # turn with an attack.
        # the adjacent target with the fewest hit points is selected;
        # in a tie, the adjacent target with the fewest hit points which is
        # first in reading order is selected.
        attackable = [t for t in units if t.is_alive() and t.location() in self.adjacent()].sort(key=operator.attrgetter('hit_points'))
        if attackable:
            return self.attack(victim[0])

        # Identifying all possible targets (enemy units).
        # If no targets remain, COMBAT ends.
        # else, move toward first target.
        targets = self.find_targets()
        if not targets:
            return False
        in_range = flatten([t.in_range() for t in targets])
        reachable = [s for s in in_range if self.can_reach(s)]

        # paths = sorted([shortest_path(s) for s in reachable], key=len]
        # if paths:
        #    next_step = paths[0][0] # first step of first path


        print(self, "targets:", targets, "in_range:", in_range, "attackable:", attackable, "reachable:", reachable)


def load_world(grid, units):
    for row, line in enumerate(data):
        grid.append([])
        for col, cell in enumerate(line):
            if cell == 'E' or cell == 'G':
                units.append(Unit(cell, row, col))
                # cell = '.'
            grid[row] += cell



def print_grid(grid):
    for l in grid:
        print(''.join(l))

# globals
grid  = []
units = []

# load data from puzzle input file
with open("data/day15_test2.txt", "r") as data_file:
    data = data_file.read().splitlines()

load_world(grid, units)
print_grid(grid)
for i in range(1):
    units = sorted([t for t in units if t.is_alive()])
    print("Units at round",i,":",units)
    for u in units:
        u.tick()
