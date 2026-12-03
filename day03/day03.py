"""

Advent of Code 2026 - Day 3

"""

import numpy as np

arr = []
with open("day03/day03.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        temp = [char for char in line]
        arr.append(temp)

arr = np.array(arr)

# Part 1

def check_bounds(arr, r: int, c: int) -> bool:
    if 0 <= r < arr.shape[0] and 0 <= c < arr.shape[1]:
        return True
    return False

trees = []
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        if arr[i, j] == '#':
            trees.append((i, j))

attempts = set()
for tree in trees:
    r, c = tree

    # right
    pos = c + 1
    while pos < arr.shape[1]:
        if arr[r, pos] == '#':
            dist = pos - c
            if check_bounds(arr, r + dist, c) and arr[r + dist, c] == '#' and check_bounds(arr, r + dist, c + dist) and arr[r + dist, c + dist] == '#':
                square = {(r, c), (r + dist, c), (r + dist, c + dist), (r, c + dist)}
                attempts.add(frozenset(square))
        pos += 1

    # left
    pos = c - 1
    while pos > 0:
        if arr[r, pos] == '#':
            dist = c - pos
            if check_bounds(arr, r + dist, c) and arr[r + dist, c] == '#' and check_bounds(arr, r + dist, c - dist) and arr[r + dist, c - dist] == '#':
                square = {(r, c), (r + dist, c), (r + dist, c - dist), (r, c - dist)}
                attempts.add(frozenset(square))
        pos -= 1

    # don't need up and down as it is already taken care of

print(f'Advent of Code Day 3 Answer Part 1: {len(attempts)}')

# Part 2

# smort

attempts = set()
# do pairwise comparison of all trees
for i in range(len(trees)):
    r1, c1 = trees[i]
    for j in range(i + 1, len(trees)):
        r2, c2 = trees[j]
        dr, dc = r2 - r1, c2 - c1

        # check squares on both sides of the edge
        """
        Rotate square 90 degrees, squares should be in the same place

        Rotate (dr, dc) --> (-dc, dr) and (dc, -dr) depending on which way the turn is
        --> point 1 and point 2 below
        """
        for point1, point2 in (((r1 - dc, c1 + dr), (r2 - dc, c2 + dr)), ((r1 + dc, c1 - dr), (r2 + dc, c2 - dr))):
            if point1 in trees and point2 in trees:
                attempts.add(frozenset({(r1, c1), (r2, c2), point1, point2}))

print(f'Advent of Code Day 3 Answer Part 2: {len(attempts)}')
