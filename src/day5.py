import itertools
from functools import reduce

from common.import_input import _input, _input_test

instruction_set = [instruction.strip("[]") for instruction in _input_test.split(" ")]

print(instruction_set)


def is_multiplication(instruction: str) -> bool:
    return instruction[0] == "*"


def is_division(instruction: str) -> bool:
    return instruction[0] == "/"


def is_replacement(instruction: str) -> bool:
    return "->" in instruction


def four_or_less_digits(value: int, start: int) -> int:
    return value if len(str(value)) <= 4 else start


def compute_instruction(start: int, instruction: str) -> int:
    if instruction.isnumeric():
        return four_or_less_digits(int(str(start) + instruction), start)
    if is_multiplication(instruction):
        return four_or_less_digits(start * int(instruction[1:]), start)
    if is_division(instruction):
        return four_or_less_digits(int(start / int(instruction[1:])), start)
    if is_replacement(instruction):
        numerics = instruction.split("->")
        left, right = numerics[0], numerics[1]
        return four_or_less_digits(
            int(str(start).replace(str(left), str(right))), start
        )
    if instruction == "oct":
        return four_or_less_digits(int(format(start, "o")), start)
    if instruction == "bksp":
        if len(str(start)) == 1:
            return 0
        return four_or_less_digits(int(str(start)[:-1]), start)


permutations = list(itertools.product(instruction_set, repeat=10))

values = []
for instructions in permutations:
    try:
        output = reduce(lambda x, y: compute_instruction(x, y), instructions, 0)
        values.append(output)
        # print(instructions, output)
    except Exception as e:
        print(instructions, "Illegal permutation", e)

print(sum(set(values)))
