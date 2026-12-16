from collections import defaultdict

from common.import_input import lines, test_lines

# lines = test_lines


lights = defaultdict(set)

for line in lines:
    instruction = line.split("-")
    light, connected_lights = instruction[0], instruction[1].split(",")
    lights[light] |= set(connected_lights)
    for connected_light in connected_lights:
        lights[connected_light].add(light)


def find_corners(lights: dict[str, set]) -> set:
    corners = set()
    for light, connected_lights in lights.items():
        if len(corners) == 4:
            break
        if len(connected_lights) == 2:
            corners.add(light)
    return corners


def construct_matrix(
    start_light: str, corner: set[str], lights: dict[str, set], x: int
):
    placed = set()
    grid = {}
    grid[(0, 0)] = start_light
    grid[(1, 0)] = sorted(lights[start_light])[0]
    grid[(0, 1)] = sorted(lights[start_light])[1]

    placed |= {grid[(0, 0)], grid[(1, 0)], grid[(0, 1)]}

    x, y = 1, 1

    right_node = grid[(1, 0)]
    while len(lights[right_node]) > 2:
        for node in list(lights[right_node]):
            if len(lights[node]) < 4 and node not in placed:
                x += 1
                grid[(x, 0)] = node
                placed.add(node)
                right_node = node

    left_node = grid[(0, 1)]
    while len(lights[left_node]) > 2:
        for node in list(lights[left_node]):
            if len(lights[node]) < 4 and node not in placed:
                y += 1
                grid[(0, y)] = node
                placed.add(node)
                left_node = node

    size = int(len(grid) / 2) + 1
    for x in range(1, size):
        for y in range(1, size):
            (node,) = (
                set.intersection(lights[grid[(x - 1, y)]], lights[grid[(x, y - 1)]])
                - placed
            )
            grid[(x, y)] = node
            placed |= {node}

    return grid


orientations = [
    lambda x, y: (x, y),
    lambda x, y: (y, x),
    lambda x, y: (-x, y),
    lambda x, y: (-y, x),
    lambda x, y: (x, -y),
    lambda x, y: (y, -x),
    lambda x, y: (-x, -y),
    lambda x, y: (-y, -x),
]


def sub_tuple(xy, xy_two):
    return (xy[0] - xy_two[0], xy[1] - xy_two[1])


def add_tuple(xy, xy_two):
    return (xy[0] + xy_two[0], xy[1] + xy_two[1])


def find_orientation(matrix, one, two, three, find):

    inverted_matrix = {value: key for key, value in matrix.items()}

    relative = {"2": sub_tuple(one, two), "3": sub_tuple(one, three)}
    permutations = [
        all(
            sub_tuple(
                ori(*inverted_matrix["1"]),
                ori(x, y),
            )
            == relative[item]
            for item, (x, y) in inverted_matrix.items()
            if item in ["2", "3"]
        )
        for ori in orientations
    ]
    print(
        [
            add_tuple(
                orientations[i](*inverted_matrix[find]),
                sub_tuple(
                    one,
                    orientations[i](*inverted_matrix["1"]),
                ),
            )
            for i, perm in enumerate(permutations)
            if perm
        ]
    )


corners = find_corners(lights)
start, end = sorted(corners)[:2]
dict_matrix = construct_matrix(start, corners, lights, 0)
print(find_orientation(dict_matrix, (47, 30), (29, 59), (56, 35), "2026"))
