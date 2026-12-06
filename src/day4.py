from common.import_input import test_lines, lines

lines = test_lines

total = 0
for line in lines:
    pattern = [line[0]]

    for i, c in enumerate(line):
        print(i, i % len(pattern), pattern, len(pattern), pattern, c)
        if pattern[i % len(pattern)] == "?":
            pattern[i % len(pattern)] = c
        if pattern[i % len(pattern)] is not c:
            pattern = list(line[: len(pattern) + 1])

    total += len(pattern)
    continue
