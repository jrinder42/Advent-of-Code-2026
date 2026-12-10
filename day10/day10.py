"""

Advent of Code 2026 - Day 10

"""

from collections import deque
from typing import NamedTuple
import heapq
import math

import numpy as np
from numpy.typing import NDArray as npt



arrs = []
with open("day10/day10.txt", "r") as file:
    arr = []
    for line in file:
        line = line.strip('\n')
        if not line.strip():
            arrs.append(arr)
            arr = []
            continue

        arr.append([char for char in line])

    if arr:
        arrs.append(arr)
        arr = []

grids = [np.array(arr) for arr in arrs]

# Part 1

def valid_moves(current_pos, arr: npt):
    r, c = current_pos
    for dr, dc in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
        if 0 <= r + dr < arr.shape[0] and 0 <= c + dc < arr.shape[1]:
            if arr[r + dr, c + dc] in ['.', 'S']:
                yield (r + dr, c + dc), 1

def dijkstra(start, end, arr):
    # Dictionary to store the shortest path from start to each node
    shortest_paths = {start: 0}

    # Priority queue to explore the graph: stores (distance, node)
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        if current_node == end:
            return current_distance

        # Explore neighbors
        for neighbor, weight in valid_moves(current_node, arr):
            distance = current_distance + weight

            # Only consider this new path if it's better
            if neighbor not in shortest_paths or distance < shortest_paths[neighbor]:
                shortest_paths[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return -1

grid_dists = []
for grid in grids:
    robots = []
    shelters = []
    robot_dists = []
    for r in range(grid.shape[0]):
        for c in range(grid.shape[1]):
            if grid[r, c] == '@':
                robots.append((r, c))
            elif grid[r, c] == 'S':
                shelters.append((r, c))

    for robot in robots:
        min_dist = None, None
        for shelter in shelters:

            dist = dijkstra(robot, shelter, grid)
            if min_dist[0] is None or dist < min_dist[0]:
                if dist == -1:
                    continue
                min_dist = dist, shelter

        robot_dists.append(min_dist[0])

    grid_dists.append(sum(robot_dists))

print(f'Advent of Code Day 10 Answer Part 1: {math.prod(grid_dists)}')

# Part 2

# Seems pretty reasonable, but too lazy to do it

print(f'Advent of Code Day 10 Answer Part 2: ')
