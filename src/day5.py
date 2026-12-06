import itertools
from functools import reduce

from common.import_input import _input, _input_test

instruction_set = [instruction.strip("[]") for instruction in _input.split(" ")]

print(instruction_set)


def is_multiplication(instruction: str) -> bool:
    return instruction[0] == "*"


def is_division(instruction: str) -> bool:
    return instruction[0] == "/"


def is_replacement(instruction: str) -> bool:
    return "->" in instruction


def four_or_less_digits(value: int, start: int) -> tuple[int, bool]:
    return (value, False) if len(str(value)) <= 4 else (start, True)


def compute_instruction(start: int, instruction: str) -> tuple[int, bool]:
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
            return 0, False
        return four_or_less_digits(int(str(start)[:-1]), start)


seen = {0}
frontier = {0}
while frontier:
    next_frontier = set()
    for value in frontier:
        for instruction in instruction_set:
            result, overflowed = compute_instruction(value, instruction)
            if not overflowed and result not in seen:
                next_frontier.add(result)
    seen |= next_frontier
    frontier = next_frontier

print(len(seen))
print(sum(seen))
