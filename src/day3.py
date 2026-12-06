from functools import reduce
import math
from common.import_input import lines

coordinates = set()

for row, line in enumerate(lines):
    for column, character in enumerate(line):
        if character == "#":
            coordinates.add((column, row))

i = 0
for x, y in coordinates:
    search_space = 1
    while x + search_space < len(lines) and y + search_space < len(lines):
        if (
            (x + search_space, y + search_space) in coordinates
            and (x, y + search_space) in coordinates
            and (x + search_space, y) in coordinates
        ):
            i += 1
        search_space += 1

print(i)


# ditch bruteforce

# def rotate_from_corner(x, y, size, angle):
#     cos_a, sin_a = math.cos(math.radians(angle)), math.sin(math.radians(angle))
#     corners = []
#     for dx, dy in [(0, 0), (size, 0), (size, size), (0, size)]:
#         corners.append((dx * cos_a - dy * sin_a + x, dx * sin_a + dy * cos_a + y))
#     return corners


def find_corners(x, y, dx, dy):
    length, height = dx - x, dy - y

    return [
        (dx, dy),
        (dx - height, dy + length),
        (x - height, y + length),
    ]


i = 0
for x, y in coordinates:
    candidates = [
        (x_new, y_new) for (x_new, y_new) in coordinates if x_new >= x and y_new > y
    ]
    candidate_pairs = sum(
        all([pairs in coordinates for pairs in find_corners(x, y, dx, dy)])
        for dx, dy in candidates
    )
    i += candidate_pairs

print(i)
