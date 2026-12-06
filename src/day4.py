from common.import_input import test_lines, lines

# lines = test_lines

total = 0
for line in lines:
    pattern = [line[0]]
    cursor = 0
    while cursor < len(line):
        pos = cursor % len(pattern)
        # print(pattern[pos], line[cursor], pattern)
        if pattern[pos] is not line[cursor] and line[cursor] != "?":
            if pattern[pos] == "?":
                pattern[pos] = line[cursor]
                continue
            pattern = list(line[: len(pattern) + 1])
            cursor = 0
        #     print("inc")

        # print(line)
        # print(" " * (cursor - (cursor % len(pattern))) + "".join(pattern))
        # print(" " * (cursor) + "*" + "\n")
        cursor += 1

    # print("".join(pattern))
    # print(len("".join(pattern)))
    total += len("".join(pattern))
print(total)
# for i, c in enumerate(line):
#     while pattern[i % len(pattern)] is not c:
#         if c == "?":
#             break

#         print(i, c, pattern[i % len(pattern)], "".join(pattern))
#         if pattern[i % len(pattern)] == "?":
#             pattern[i % len(pattern)] = c
#         if pattern[i % len(pattern)] is not c:
#             pattern = list(line[: len(pattern) + 1])
#         # print(i, c, pattern[i % len(pattern)], pattern)
#     print(i, c, pattern[i % len(pattern)], "".join(pattern))
# print(pattern)
# total += len(pattern)
