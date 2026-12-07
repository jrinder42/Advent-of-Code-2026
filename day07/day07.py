"""

Advent of Code 2026 - Day 7

"""

import re
from collections import deque


lines = []
with open("day07/day07.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        lines.append(line)

# Part 1

def parse_line(line: str, val_map: dict):
    if "is at" in line:
        sline = line.split()
        val = sline[0]
        r, c = sline[-1].split(',')
        r, c = int(r), int(c)

        return {val: (r, c)}
    elif "from" in line:
        sline = line.split()
        val = sline[0]
        search_val = sline[-1]
        nums = [int(num) for num in re.findall(r'-?\d+\.?\d*', line)]  # should have 2 values

        found_val = val_map[search_val]  # will error out if not found
        found_val = [int(found_val[0]), int(found_val[1])]
        return {val: (found_val[0] + nums[0], found_val[1] + nums[1])}
    else:  # "between" in line
        sline = line.split()
        val = sline[0]
        search_val1 = sline[-3]
        search_val2 = sline[-1]

        found_val1 = val_map[search_val1]  # will error out if not found
        found_val2 = val_map[search_val2]  # will error out if not found
        midr = (found_val1[0] + found_val2[0]) // 2
        midc = (found_val1[1] + found_val2[1]) // 2

        return {val: (midr, midc)}

line_map = {}
lines = deque(lines)
start = 0
while lines and "SHOVEL" not in line_map:
    line = lines.popleft()
    try:
        output = parse_line(line, line_map)
        line_map.update(output)
    except Exception:
        lines.append(line)

shovel = line_map["SHOVEL"]
ans = f"{shovel[0]},{shovel[1]}"

print(f'Advent of Code Day 7 Answer Part 1: {ans}')

# Part 2

# probs linear algebra, but won't attempt

print(f'Advent of Code Day 7 Answer Part 2: ')
