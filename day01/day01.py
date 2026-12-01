"""

Advent of Code 2026 - Day 1

"""

from collections import Counter
from math import prod

nums = []
with open("day01/day01.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        num = int(line)
        nums.append(num)

# Part 1

count = Counter(nums).most_common(3)
values = [elem[0] for elem in count]

print(f'Advent of Code Day 1 Answer Part 1: {prod(values)}')

# Part 2

count = Counter(nums).most_common()[-3:]
values = [elem[0] for elem in count]

print(f'Advent of Code Day 1 Answer Part 2: {prod(values)}')
