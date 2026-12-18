from fractions import Fraction
from typing import ClassVar
import re

from common.import_input import lines, test_lines

# lines = test_lines


Coefficients = dict[str, int]
Equation = tuple[Coefficients, tuple[int, int]]


class PointType:
    name: str

    def equation(self) -> Equation: ...


class Point(PointType):
    x: int
    y: int

    def __init__(self, name, x, y):
        self.name = name
        self.x, self.y = x, y

    @classmethod
    def from_line(cls, line: str):
        parts = line.split(" ")
        x, y = [int(n) for n in parts[-1].split(",")]
        return cls(parts[0], x, y)

    def __repr__(self):
        return f"{self.name} at ({self.x},{self.y})"

    def equation(self) -> Equation:
        return {self.name: 1}, (self.x, self.y)


class RelativePoint(PointType):
    dx: int
    dy: int
    relative_to: str

    def __init__(self, name, dx, dy, relative_to):
        self.name = name
        self.dx, self.dy = dx, dy
        self.relative_to = relative_to

    @classmethod
    def from_line(cls, line: str):
        parts = line.split(" ")
        dx, dy = (int(n) for n in parts[2].split(","))
        return cls(parts[0], dx, dy, parts[-1])

    def __repr__(self):
        return f"{self.name} ({self.dx},{self.dy}) from {self.relative_to}"

    def equation(self) -> Equation:
        return combine((self.name, 1), (self.relative_to, -1)), (self.dx, self.dy)


class BetweenPoint(PointType):
    between: list[str]

    def __init__(self, name, between):
        self.name = name
        self.between = between

    @classmethod
    def from_line(cls, line: str):
        parts = line.split(" ")
        return cls(parts[0], [parts[-3], parts[-1]])

    def __repr__(self):
        return f"{self.name} between {self.between[0]} and {self.between[1]}"

    def equation(self) -> Equation:
        a, b = self.between
        return combine((self.name, 2), (a, -1), (b, -1)), (0, 0)


def combine(*terms: tuple[str, int]) -> Coefficients:
    coefficients: Coefficients = {}
    for name, coefficient in terms:
        coefficients[name] = coefficients.get(name, 0) + coefficient
    return {name: c for name, c in coefficients.items() if c != 0}


class Instruction:
    line: str

    REGEXES: ClassVar[dict[str, PointType]] = {
        r"^\w.+\d+,\d+$": Point,
        r"^\w.+[-+]\d+,[-+]\d+.+\w$": RelativePoint,
        r"\w.+between.+": BetweenPoint,
    }

    def __init__(self, line: str):
        self.line = line

    def determine(self) -> PointType:
        for regex, type in self.REGEXES.items():
            if bool(re.fullmatch(regex, self.line)):
                return type.from_line(self.line)
        return None


def solve(equations: list[Equation], axis: int) -> dict[str, Fraction]:
    pivots: dict[str, tuple[dict[str, Fraction], Fraction]] = {}

    for coefficients, constants in equations:
        row = {name: Fraction(c) for name, c in coefficients.items()}
        constant = Fraction(constants[axis])

        for name in [name for name in row if name in pivots]:
            factor = row.pop(name)
            pivot_row, pivot_constant = pivots[name]
            for other, c in pivot_row.items():
                row[other] = row.get(other, 0) - factor * c
                if row[other] == 0:
                    del row[other]
            constant -= factor * pivot_constant

        if not row:
            if constant != 0:
                raise ValueError("instructions contradict each other")
            continue

        name = next(iter(row))
        factor = row.pop(name)
        row = {other: c / factor for other, c in row.items()}
        constant /= factor

        for other_name, (other_row, other_constant) in pivots.items():
            if name in other_row:
                k = other_row.pop(name)
                for other, c in row.items():
                    other_row[other] = other_row.get(other, 0) - k * c
                    if other_row[other] == 0:
                        del other_row[other]
                pivots[other_name] = (other_row, other_constant - k * constant)

        pivots[name] = (row, constant)

    return {name: constant for name, (row, constant) in pivots.items() if not row}


def show(n: Fraction) -> int | Fraction:
    return int(n) if n.denominator == 1 else n


points: list[PointType] = [Instruction(line).determine() for line in lines]
equations = [point.equation() for point in points]

xs = solve(equations, 0)
ys = solve(equations, 1)
known = {name: (show(xs[name]), show(ys[name])) for name in xs.keys() & ys.keys()}

print("SHOVEL:", known.get("SHOVEL"))
print("X:", known.get("X"))
