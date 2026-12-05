from common.import_input import full_line

# part 1
PATTERN = "roygbv"


def find_distance(program):
    rotation = 1
    for c in program:
        while PATTERN[rotation % 6] != c:
            rotation += 1
        rotation += 1
    return rotation - 1


print(find_distance(full_line))


# part 2
initial_weights = {
    char: 6 if index == 0 else index for index, char in enumerate(PATTERN)
}
weighted_input = sorted(full_line, key=lambda u: initial_weights[u], reverse=True)

print(find_distance(weighted_input))
