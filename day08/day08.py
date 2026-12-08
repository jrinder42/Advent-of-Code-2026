"""

Advent of Code 2026 - Day 8

"""

import math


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

p2_seed = seed

# Part 1

step_n = 1
while len(seed) < start + length:
    nth_letters = seed[(step_n - 1):(step_n - 1) + step_n]
    seed += nth_letters[::-1]

    step_n += 1

password = seed[(start - 1):(start - 1) + length]

print(f'Advent of Code Day 8 Answer Part 1: {password}')

# Part 2

start += 100_000_000_000_000

"""
pattern after printing some steps

- nth_letters keeps shifting left

seed = abcde
step: 1 | a
step: 2 | bc
step: 3 | cde
step: 4 | deac
step: 5 | eacbe
step: 6 | acbedc
step: 7 | cbedcca
step: 8 | bedccaed
step: 9 | edccaedeb
step: 10 | dccaedebca
step: 11 | ccaedebcaec

step 1 adds 1 letter (created index 6) from index 1
step 2 adds 2 letters (created indices 7-8) from indices 2-3
step 3 adds 3 letters (creates indices 9-11) from indices 3-5
step 4 adds 4 letters (creates indices 12-15) from indices 4-7
step 5 adds 5 letters (creates indices 16-20) from indices [5-9]
...
step n adds n letters (creates indices ?) from n-(n * 2 - 1)

step 10 --> indices 60 (p1 start) - 5 (len of seed) = 55 = n * (n + 1) / 2, n = 10
step 11 --> indices 60 + 8 (p1 start + length) - 5 (len of seed) = 63 = n * (n + 1) / 2, n ~= 10.74 = 11

len of seed = 5, n = step number
step 11 adds 11 letters (creates indices [5 + (n - 1) * n / 2 + 1:5 + (n - 1) * n / 2 + n - 1]) from indices [n, n * 2 - 1] --> [11, 21]
    Position 60:

        60 - 5 = 55 letters after the seed --> 55 = (n + 1) * n / 2, n ~= 10, n = step 10
        Step 10 writes: 5 + (9 * 10 / 2) + 1 = 6 + 45 = 51:51+10-1 = [51, 60] indices
        Step 11 writes: 5 + (10 * 11 / 2) + 1 = 6 + 55 = 61:61+11-1 = [61, 71] indices

    We just care about index 60 for now

        Step 10 copies positions [10, 19] --> reverse --> 19, 18, ..., 10
        We need the last element of the range as that is where index 60 was, so we grab index 10

    Position 10:

        10 - 5 = 5 letters after the seed --> 5 = (n + 1) * n / 2, n ~= 2.70, n = 3
        Step 2 writes: 5 + (1 * 2 / 2) + 1 = 6 + 1 = [7, 7 + 2 - 1] = [7, 8]
        Step 3 writes: 5 + (2 * 3 / 2) + 1 = 6 + 3 = [9, 9 + 3 - 1] = [9, 11]

        So index 10 is in the middle of step 3 aka offset 1 from the start of the range

        Step 3 copies positions [3, 5] --> reverse --> 5, 4, 3
        We need 1 element in, so we grab index 4

    If position <= 5:
        index from the seed


sum(1 + 2 + ... + n) = n * (n + 1) / 2
need: n * (n + 1) / 2 = (start + length) - len(p2_seed)

step x --> indices (p2 start + length) - 5 (len of seed) = 200_000_000_000_126 = n * (n + 1), n ~= 14,142,135.12 = 14,142,136 = x
step 14,142,136 add 14,142,136 letters from indices [14,142,135-28,284,270]
    (14,142,135 + 8 - 5) * 2 = n**2 + n
"""


def square(a, b, c):
    pos_output = (-b + math.sqrt(b**2 - 4 * a * c)) / (2 * a)
    neg_output = (-b - math.sqrt(b**2 - 4 * a * c)) / (2 * a)

    return max(pos_output, neg_output)

def parse_index(seed_str: str, idx: int) -> int:
    n = len(seed_str)
    letters = idx - n

    output = square(1, 1, -(letters * 2))  # 1, 1 is n^2 + n
    output = int(math.ceil(output))

    left = int(n + (output - 1) * output / 2 + 1)
    writes_positions = range(left, (left + output - 1) + 1)
    point_idx = writes_positions.index(idx)

    steps_pull_from = range(output, (output * 2 - 1) + 1)
    next_step = steps_pull_from[::-1][point_idx]

    return next_step

def get_letter(seed_str: str, idx: int) -> str:
    # idx is start
    next_step = idx
    while next_step > len(p2_seed):
        next_step = parse_index(p2_seed, next_step)

    return seed_str[next_step - 1]  # indexing at +1

password = ""
for i in range(length):
    password += get_letter(p2_seed, start + i)

print(f'Advent of Code Day 8 Answer Part 2: {password}')
