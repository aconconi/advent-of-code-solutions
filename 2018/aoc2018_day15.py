import heapq
from dataclasses import dataclass
from enum import Enum
from io import DEFAULT_BUFFER_SIZE
from itertools import count
from typing import Iterator


class Team(Enum):
    ELF = "E"
    GOBLIN = "G"


DEFAULT_ATTACK_POWER = 3


@dataclass
class Position:
    x: int
    y: int

    def __lt__(self, other):
        # looking at 'y' first, then 'x', provides the desired reading order
        return (self.y, self.x) < (other.y, other.x)

    def __hash__(self):
        return hash((self.x, self.y))

    def adjacent(self) -> Iterator["Position"]:
        for dx, dy in [(0, -1), (-1, 0), (1, 0), (0, 1)]:
            yield Position(self.x + dx, self.y + dy)

    def manhattan_distance(self, other: "Position") -> int:
        return abs(self.x - other.x) + abs(self.y - other.y)


Path = list[Position]


def parse_input(file_name: str) -> list[str]:
    with open(file_name, "r", encoding="ascii") as data_file:
        return data_file.read().splitlines()


@dataclass
class Unit:
    team: Team
    position: Position
    hp: int = 200

    def is_enemy(self, other: "Unit") -> bool:
        return self.team != other.team and other.hp > 0

    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, amount: int) -> bool:
        self.hp -= amount
        return self.hp <= 0

    def move_to(self, new_position: Position) -> None:
        self.position = new_position


class Grid:
    def __init__(self, lines: list[str]):
        self.walls: set[Position] = set()
        self.units: list[Unit] = []
        for y, line in enumerate(lines):
            for x, c in enumerate(line.strip()):
                pos = Position(x, y)
                if c == "#":
                    self.walls.add(pos)
                elif c == "E":
                    self.units.append(Unit(Team.ELF, pos))
                elif c == "G":
                    self.units.append(Unit(Team.GOBLIN, pos))

    def occupied(self, exclude: Unit | None = None) -> set[Position]:
        return self.walls | {
            u.position for u in self.units if u != exclude and u.is_alive()
        }

    def shortest_paths(
        self, source: Position, targets: set[Position], occupied: set[Position]
    ) -> list[Path]:
        result = []
        best = None
        visited = set(occupied)
        queue = [(0, [source])]
        while queue:
            distance, path = heapq.heappop(queue)
            if best and len(path) > best:
                # any path from now on will be longer than best
                return result
            node = path[-1]
            if node in targets:
                result.append(path)
                best = len(path)
                continue
            if node in visited:
                continue
            visited.add(node)
            for neighbor in node.adjacent():
                if neighbor not in visited:
                    heapq.heappush(queue, (distance + 1, path + [neighbor]))
        return result


class Game:
    def __init__(self, lines: list[str], elf_attack_power: int | None = None):
        self.elf_attack_power = elf_attack_power
        self.grid = Grid(lines)

    def choose_target(
        self, position: Position, targets: set[Position], occupied: set[Position]
    ) -> Position | None:
        if not targets:
            return None
        if position in targets:
            return position
        paths = self.grid.shortest_paths(position, targets, occupied)
        ends = [path[-1] for path in paths]
        return min(ends, default=None)

    def choose_move(
        self, position: Position, target: Position, occupied: set[Position]
    ) -> Position | None:
        if position == target:
            return position
        paths = self.grid.shortest_paths(position, {target}, occupied)
        starts = [x[1] for x in paths if len(x) > 1]
        return min(starts, default=None)

    def get_move(self, unit: Unit) -> Position | None:
        occupied = self.grid.occupied(unit)
        targets = {u.position for u in self.grid.units if unit.is_enemy(u)}
        if not targets:
            return None
        in_range = {pos for t in targets for pos in t.adjacent() if pos not in occupied}
        target = self.choose_target(unit.position, in_range, occupied)
        return (
            unit.position
            if target is None
            else self.choose_move(unit.position, target, occupied)
        )

    def get_attack_target(self, unit: Unit) -> Unit | None:
        # The adjacent target (if any) with the fewest hit points is selected;
        # in a tie, the adjacent target with the fewest hit points
        # which is first in reading order is selected.
        enemies = [
            enemy
            for enemy in self.grid.units
            if unit.is_enemy(enemy)
            and unit.position.manhattan_distance(enemy.position) == 1
        ]
        return min(enemies, key=lambda u: (u.hp, u.position), default=None)

    def step(self) -> bool | None:
        # returns True if the game can continue, False if it is over,
        # and None if an elf died and no losses are tolerated
        for unit in sorted(self.grid.units, key=lambda u: u.position):
            if not unit.is_alive():
                continue
            new_position = self.get_move(unit)
            if new_position is None:
                return False
            unit.move_to(new_position)
            victim = self.get_attack_target(unit)
            if victim is None:
                continue
            damage = (
                self.elf_attack_power
                if self.elf_attack_power and unit.team == Team.ELF
                else DEFAULT_ATTACK_POWER
            )
            died = victim.take_damage(damage)
            if died and self.elf_attack_power and victim.team == Team.ELF:
                # if an elf died and no losses are tolerated, return None
                return None
        return True

    def solve(self) -> int | None:
        for game_round in count():
            match self.step():
                case None:
                    return None
                case False:
                    return game_round * sum(
                        unit.hp for unit in self.grid.units if unit.hp > 0
                    )


def day15_part1(data: list[str]) -> int | None:
    return Game(data).solve()


def day15_part2(data: list[str]) -> int:
    return next(
        result
        for elf_attack_power in count(4)
        if (result := Game(data, elf_attack_power).solve()) is not None
    )


if __name__ == "__main__":
    input_data = parse_input("data/day15.txt")
    print("Day 15 Part 1:")
    print(day15_part1(input_data))
    print("Day 15 Part 2:")
    print(day15_part2(input_data))
