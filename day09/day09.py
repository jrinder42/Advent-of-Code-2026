"""

Advent of Code 2026 - Day 9

"""

from collections import deque
from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray as npt


arr = []
with open("day09/day09.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        arr.append([char for char in line])

grid = np.array(arr)

# Part 1

TILE_DIRS: dict[str, set[str]] = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}

DIRS: dict[str, tuple[int, int, str]] = {
    "U": (-1, 0, "D"),
    "D": (1, 0, "U"),
    "L": (0, -1, "R"),
    "R": (0, 1, "L"),
}

class Point(NamedTuple):
    r: int
    c: int

def potential_tiles(grid: npt, point: Point) -> list[str]:
    rows, cols = grid.shape
    required: set[str] = set()
    forbidden: set[str] = set()

    for direction, (dr, dc, opposite) in DIRS.items():
        nr, nc = point.r + dr, point.c + dc

        if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr, nc] == "#":
            forbidden.add(direction)
            continue

        neighbor = grid[nr, nc]
        if neighbor == ".":
            continue

        if opposite in TILE_DIRS[neighbor]:
            required.add(direction)
        else:
            forbidden.add(direction)

    return [tile for tile, dirs in TILE_DIRS.items() if required <= dirs and dirs.isdisjoint(forbidden)]

dots = deque(Point(int(r), int(c)) for r, c in np.argwhere(grid == "."))

stale = 0
while dots and stale < len(dots):
    pt = dots.popleft()
    options = potential_tiles(grid, pt)

    if len(options) == 1:
        grid[pt.r, pt.c] = options[0]
        stale = 0
    else:
        dots.append(pt)
        stale += 1

COST: dict[str, int] = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

total_cost = 0
for r in range(grid.shape[0]):
    for c in range(grid.shape[1]):
        if grid[r, c] in COST:
            tile = grid[r, c]
            cost = COST[tile] * (1 + r + 1000 * c)
            total_cost += cost

print(f'Advent of Code Day 9 Answer Part 1: {total_cost}')

# Part 2

# clear dfs, but seems super complicated

print(f'Advent of Code Day 9 Answer Part 2: ')
