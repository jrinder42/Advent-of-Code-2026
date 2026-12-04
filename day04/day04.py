"""

Advent of Code 2026 - Day 4

"""

from itertools import product

barcodes = []
with open("day04/day04.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        barcodes.append([char for char in line])

# Part 1

def to_include(barcode: list[str]) -> list[str]:
    include = []
    for char in barcode:
        if char not in include and char != '?':
            include.append(char)

    return include

def matches(barcode, instructions) -> bool:
    repeated = (instructions * (len(barcode) // len(instructions) + 1))[:len(barcode)]
    for bar_char, repeat_char in zip(barcode, repeated):
        if bar_char != '?' and bar_char != repeat_char:
            return False

    return True

def min_instructions_brute(barcode):
    colors = to_include(barcode)
    if not colors:
        return 1  # all '?', can do any color

    for size in range(1, len(barcode) + 1):
        for combo in product(colors, repeat=size):
            if matches(barcode, list(combo)):
                return size

total = sum(min_instructions_brute(barcode) for barcode in barcodes)

print(f'Advent of Code Day 4 Answer Part 1: {total}')

# Part 2

new_barcode = []
for barcode in barcodes:
    new_barcode += barcode

def can_print(barcode: list[str], size: int) -> bool:
    pattern = ['?'] * size

    # step through the barcode one chunk at a time
    for start in range(0, len(barcode), size):
        chunk = barcode[start:start + size]
        for i, char in enumerate(chunk):
            if char == '?':
                continue
            if pattern[i] == '?':
                pattern[i] = char
            elif pattern[i] != char:
                return False

    return True

def min_instructions(barcode: list[str]):
    for size in range(1, len(barcode) + 1):
        if can_print(barcode, size):
            return size

total = min_instructions(new_barcode)

print(f'Advent of Code Day 4 Answer Part 2: {total}')
