"""

Advent of Code 2026 - Day 6

"""

import numpy as np
from copy import deepcopy


light_map = {}
with open("day06/day06.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        left, right = line.split('-')
        light_map[int(left)] = [int(num) for num in right.split(',')]

# Part 1

new_light_map = deepcopy(light_map)

for key, value in light_map.items():
    for val in value:
        if val in new_light_map:
            new_light_map[val].append(key)
        else:
            new_light_map[val] = [key]

# peel the layers back like an onion
onion_graph = deepcopy(new_light_map)

while len(onion_graph) > 1:  # keep middle piece
    edge = {light for light, neighbor in onion_graph.items() if len(neighbor) < 4}
    for light in edge:
        for neighbor in onion_graph.pop(light):  # remove original source
            if neighbor in onion_graph:  # has to be edge, so we are left with inner part only
                onion_graph[neighbor].remove(light)

middle = next(iter(onion_graph))  # or list(onion_graph.keys())[0] --> 1 key with 0 elements left


print(f'Advent of Code Day 6 Answer Part 1: {middle}')

# Part 2

edges = set()
corners = set()
for key, value in new_light_map.items():
    if len(value) == 2:
        corners.add(key)
    elif len(value) == 3:
        edges.add(key)

n = len(edges) // 4 + 2
grid = np.zeros((n, n), dtype=int)

# Fill the grid row by row starting from any corner
# can also bfs this, but would be a bit more inefficient
start_corner = list(corners)[0]
grid[0, 0] = start_corner
visited = {start_corner}

for c in range(1, n):
    prev = grid[0, c - 1]
    for neighbor in new_light_map[prev]:
        if neighbor not in visited and len(new_light_map[neighbor]) < 4:
            grid[0, c] = neighbor
            visited.add(neighbor)
            break

for r in range(1, n):
    for c in range(n):
        above = grid[r - 1, c]
        for neighbor in new_light_map[above]:
            if neighbor not in visited:
                grid[r, c] = neighbor
                visited.add(neighbor)
                break

test1 = np.array([47, 30])
test2 = np.array([29, 59])
test3 = np.array([56, 35])

answer_part2 = None
orientations = [np.rot90(arr, rotation) for arr in (grid, np.fliplr(grid)) for rotation in range(4)]
for orientation in orientations:
    point1 = np.argwhere(orientation == 1)[0]
    point2 = np.argwhere(orientation == 2)[0]
    point3 = np.argwhere(orientation == 3)[0]

    diff = test1 - point1
    if np.array_equal(point2 + diff, test2) and np.array_equal(point3 + diff, test3):
        point2026 = np.argwhere(orientation == 2026)[0]
        coords = point2026 + diff
        answer_part2 = f"{coords[0]},{coords[1]}"
        break

print(f'Advent of Code Day 6 Answer Part 2: {answer_part2}')
