"""

Advent of Code 2026 - Day 8

"""

seed, start, length = "", None, None
with open("day08/day08.txt", "r") as file:
    for line in file:
        line = line.strip('\n')
        if "seed" in line.lower():
            seed = line.split()[-1]
        elif "start" in line:
            start = int(line.split()[-1])
        else:
            length = int(line.split()[-1])

# Part 1

step_n = 1
while len(seed) < start + length:
    nth_letters = seed[(step_n - 1):(step_n - 1) + step_n]
    seed += nth_letters[::-1]

    step_n += 1

password = seed[(start - 1):(start - 1) + length]

print(f'Advent of Code Day 8 Answer Part 1: {password}')

# Part 2

print(f'Advent of Code Day 8 Answer Part 2: ')
