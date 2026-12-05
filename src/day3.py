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


def find_pairs(xy, xy_new):
    length, height = xy_new[0] - xy[0], xy_new[1] - xy[1]

    return [
        (xy_new[0], xy_new[1]),
        (xy_new[0] - height, xy_new[1] + length),
        (xy[0] - height, xy[1] + length),
    ]


i = 0
for xy in coordinates:
    candidates = [
        (x_new, y_new)
        for (x_new, y_new) in coordinates
        if x_new >= xy[0] and y_new > xy[1]
    ]
    candidate_pairs = reduce(
        lambda x, y: int(x) + int(y),
        [
            all([pairs in coordinates for pairs in find_pairs(xy, xy_new)])
            for xy_new in candidates
        ],
        0,
    )
    i += candidate_pairs

print(i)
