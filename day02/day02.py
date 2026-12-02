"""

Advent of Code 2026 - Day 2

"""

robot = "roygbv" * 10_000
program = ''
with open("day02/day02.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        program += line.strip()

n = len(program)
position = 0
distances = []

pn = len(program)
pposition = 0
distances = 0
while pposition < pn:
    new_position = position + robot[1:].index(program[pposition])
    dist = new_position - position + 1
    position = new_position
    pposition += 1
    robot = robot[dist:]

    distances += dist

# Part 1

print(f'Advent of Code Day 2 Answer Part 1: {distances}')

# Part 2

# not dealing with dynamic programming i.e. towers of hanoi stuff

print(f'Advent of Code Day 2 Answer Part 2: ')
