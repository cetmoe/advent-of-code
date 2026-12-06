from common.import_input import test_lines, lines

# lines = test_lines
lines = ["".join(lines)]
total = 0
for line in lines:
    pattern = [line[0]]
    cursor = 0
    while cursor < len(line):
        pos = cursor % len(pattern)
        if pattern[pos] != line[cursor] and line[cursor] != "?":
            if pattern[pos] == "?":
                pattern[pos] = line[cursor]
            else:
                pattern = list(line[: len(pattern) + 1])
                cursor = 0
        cursor += 1
    total += len(pattern)
print(total)
