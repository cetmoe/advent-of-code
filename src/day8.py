import math
from common.import_input import lines, test_lines


class PasswordGenerator:
    input: list[str]
    seed: str
    start: int
    length: int
    password: str

    def __init__(self, input: list[str]):
        self.input = input
        self.password = None
        for line in input:
            parts = line.split(" ")

            match parts[0], parts[1]:
                case ("Seed:", _):
                    self.seed = parts[-1]
                case ("Password", "start:"):
                    self.start = int(parts[-1])
                case ("Password", "length:"):
                    self.length = int(parts[-1])

    def generate_password(self, offset: int = 100000000000000):
        password = ""
        for c in range(self.length):
            p = offset + self.start + c
            while p > len(self.seed):
                s = p - len(self.seed)
                k = (math.isqrt(1 + 8 * s) - 1) // 2
                while k * (k + 1) // 2 < s:
                    k += 1
                j = p - (len(self.seed) + (k - 1) * k / 2 + 1)
                p = math.ceil(2 * k - 1 - j)
            password = password + self.seed[p - 1]

        self.password = password
        return self.password

    def __repr__(self):
        return f"seed: {self.seed}, start:{self.start}, length:{self.length}"


print(PasswordGenerator(lines).generate_password())
