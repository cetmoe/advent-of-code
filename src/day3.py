from common.import_input import lines

coordiantes = set()

for row, line in enumerate(lines):
    for column, character in enumerate(line):
        if character == "#":
            coordiantes.add((column, row))

i = 0
for x, y in coordiantes:
    search_space = 1
    while (x > 0 + search_space and y > 0 + search_space) or (
        x + search_space < len(lines) and y + search_space < len(lines)
    ):
        if (
            (x + search_space, y + search_space) in coordiantes
            and (x, y + search_space) in coordiantes
            and (x + search_space, y) in coordiantes
        ):
            i += 1
        search_space += 1

print(i)
