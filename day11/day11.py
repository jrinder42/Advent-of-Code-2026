"""

Advent of Code 2026 - Day 11

"""


lines = []
with open("day11/day11.txt", "r") as file:
    arr = []
    for line in file:
        line = line.strip('\n')
        lines.append(line)

# Part 1

acc = 2026
for line in lines:
    _, equation = line.split(" = ")
    if "if" in line:
        equation += " else acc"

    acc = eval(equation)

print(f'Advent of Code Day 11 Answer Part 1: {acc}')

# Part 2

print(f'Advent of Code Day 11 Answer Part 2: ')
