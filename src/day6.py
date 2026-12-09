import itertools
from collections import defaultdict
from functools import reduce
from pprint import pprint

from common.import_input import lines, test_lines

lines = test_lines


lights = defaultdict(set)

for line in lines:
    instruction = line.split("-")
    light, connected_lights = instruction[0], instruction[1].split(",")
    lights[light] |= set(connected_lights)
    for connected_light in connected_lights:
        lights[connected_light].add(light)

# part 1
# while len(lights) > 1:
#     to_be_removed = []
#     for light, connected_lights in lights.items():
#         if len(connected_lights) < 4 and len(connected_lights) > 1:
#             to_be_removed.append(light)

#     for light in to_be_removed:
#         lights.pop(light)

#     for light, connected_lights in lights.items():
#         lights[light] = lights[light] - set(to_be_removed)

#     # print(lights, to_be_removed)
# print(lights.pop())


def find_corners(lights: dict[str, set]) -> set:
    corners = set()
    for light, connected_lights in lights.items():
        if len(corners) == 4:
            break
        if len(connected_lights) == 2:
            corners.add(light)
    return corners


def find_path_from_corner_to_corner(
    start_light: str, corners: set[str], lights: dict[str, set]
):
    paths = lights[start_light]
    seen = set()

    for node in paths:
        seen = paths - {node} | {start_light}
        remaining_paths = lights[node]
        iterations = 0
        while len(remaining_paths) > 0:
            iterations += 1
            if iterations > 10:
                break
            for remaining_node in remaining_paths:
                if remaining_node in corners:
                    print(remaining_node)
                    break
                if not seen.isdisjoint(lights[remaining_node]):
                    seen |= {remaining_node}
                else:
                    seen |= {remaining_node}
                    remaining_paths = lights[remaining_node]
            print(start_light, remaining_paths, seen, "\n")
        seen = set()


corners = find_corners(lights)
start, end = sorted(corners)[:2]
find_path_from_corner_to_corner(start, end, lights)
