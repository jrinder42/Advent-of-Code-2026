"""

Advent of Code 2026 - Day 5

"""

from ast import literal_eval
from itertools import product
from collections import deque

line = []
with open("day05/day05.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        line = line.split()

# Part 1

def parse_value(val: str, current: str = '0', v2: bool = False) -> str:
    start = val.index('[')
    end = val.index(']')
    inside = val[start + 1:end]

    new_value = None
    if '*' in inside:
        new_value  = str(literal_eval(current) * literal_eval(inside[1:]))  # remove *
    elif '/' in inside:
        new_value = str(literal_eval(current) // literal_eval(inside[1:]))  # remove /
    elif '->' in inside:
        left_start = inside.index('-')
        left = inside[:left_start]
        right = inside[left_start + 2:]
        new_value = str(current.replace(left, right))
    elif 'oct' in inside:
        new_value = str(oct(literal_eval(current)))[2:]
    elif 'bksp' in inside:
        if len(current) > 1:
            new_value = current[:len(current) - 1]
        else:
            new_value = '0'
    else:
        if current == '0':
            new_value = inside
        else:
            new_value = current + inside

    if v2 and len(new_value) > 4:
        return current

    return new_value

numbers = set([0])
for i in range(1, 3 + 1):
    combos = product(line, repeat=i)
    for combo in combos:
        number = '0'
        for elem in combo:
            number = parse_value(elem, number)
        numbers.add(int(number))

print(f'Advent of Code Day 5 Answer Part 1: {sum(numbers)}')

# Part 2

visited = {'0'}
queue = deque(['0'])

while queue:
    current = queue.popleft()
    for button in line:
        next_value = parse_value(button, current, v2=True)
        if next_value not in visited:
            visited.add(next_value)
            queue.append(next_value)

total = sum(int(num) for num in visited)

print(f'Advent of Code Day 5 Answer Part 2: {total}')
