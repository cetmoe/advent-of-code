from pprint import pprint
from collections import defaultdict
import itertools
from functools import reduce


from common.import_input import lines, test_lines

# lines = test_lines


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


def find_corners(lights: dict[str, set]):
    corners = set()
    for light, connected_lights in lights.items():
        if len(corners) == 4:
            break
        if len(connected_lights) == 2:
            corners.add(light)
    print(corners)


find_corners(lights)
